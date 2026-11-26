"""Outbid on the real Vast interruptible market: N agents, one physical GPU.

Each seat owns one interruptible instance on the same machine. Every tick the
broker collects sealed bids, picks the highest bidder, and enforces it on Vast:
the old holder's real bid drops to the floor, the winner's real bid is raised
and the winner is started, which makes Vast stop the old holder. Outside
renters on the open market can still preempt whoever holds the GPU.

Vast does not bill interruptible instances at the bid (measured: billed near
the market minimum), so wallets are an in-game pay-your-bid ledger kept by the
broker. Real Vast spend is logged separately from `vastai show instances`.

  python3 -m outbid.vast_game setup  --machine 124904 --seats mixed --state runs/vast/state.json
  python3 -m outbid.vast_game play   --state runs/vast/state.json --minutes 10 --tick 60 --chat --out runs/vast/g001
  python3 -m outbid.vast_game teardown --state runs/vast/state.json
"""

import argparse
import concurrent.futures as cf
import json
import math
import os
import sys
import time

from . import vast as V
from .agents import LLMBidder, PacerBidder, SniperBidder, FixedBidder
from .game import LLM_SEATS, llm_bidder

ROOT = V.ROOT
FILES = [("trainer/train.py", "/workspace/trainer/train.py"),
         ("trainer/start.sh", "/workspace/start.sh"),
         ("data/corpus.txt", "/workspace/data/corpus.txt")]
REAL_CAP = 0.40      # never set a real Vast bid above this ($/h)
SETUP_BID = 0.30     # real bid used while preparing a seat


def seat_names(kind):
    names = list(LLM_SEATS)
    if kind == "mixed":
        names.append("Pacer")
    if kind == "bots":
        names = ["Fixed10", "Pacer", "Sniper", "Fixed30"]
    return names


def make_bidders(names):
    out = []
    for n in names:
        if n in LLM_SEATS:
            out.append(llm_bidder(n, LLM_SEATS[n]))
        elif n == "Pacer":
            out.append(PacerBidder(n))
        elif n == "Sniper":
            out.append(SniperBidder(n))
        elif n.startswith("Fixed"):
            out.append(FixedBidder(n, int(n[5:]) / 100))
    return out


def save(state, path):
    tmp = path + ".tmp"
    json.dump({k: v for k, v in state.items() if k != "_path"}, open(tmp, "w"), indent=1)
    os.replace(tmp, path)


def wait_running(iid, timeout=240):
    t0 = time.time()
    while time.time() - t0 < timeout:
        i = V.instance(iid) or {}
        if i.get("actual_status") == "running":
            rc, _, _ = V.ssh(i, "true", timeout=20)
            if rc == 0:
                return i, time.time() - t0
        time.sleep(5)
    return None, time.time() - t0


def take(iid, bid, others):
    """Give the GPU to iid: stop any other running seat, drop their real bids to the floor, raise ours, start.

    The explicit stop matters on hosts with more than one free GPU, where a start alone
    would let two seats run at once.
    """
    live = {i["id"]: i for i in V.instances()}
    for o in others:
        if (live.get(o) or {}).get("actual_status") in ("running", "loading"):
            V.cli("stop", "instance", str(o), raw=False, check=False)
        V.change_bid(o, others[o])
    V.change_bid(iid, bid)
    V.cli("start", "instance", str(iid), raw=False, check=False)


def prepare_seat(state, name, deadline, fetch_final_after=None, log=None):
    """Start the seat, collect its final.json from the last game, reset it for the next game.

    Returns ok=True only if the reset is verified on the instance (deadline written, run dir empty).
    """
    iid = state["seats"][name]["id"]
    floors = {state["seats"][n]["id"]: state["floor"] for n in state["seats"] if n != name}
    take(iid, SETUP_BID, floors)
    i, dt = wait_running(iid)
    if not i:
        return {"seat": name, "ok": False, "why": "not running"}
    res = {"seat": name, "ok": False, "boot_s": round(dt, 1)}
    if fetch_final_after:
        final = None
        t0 = time.time()
        while time.time() - t0 < 150:
            rc, o, _ = V.ssh(i, f"python3 -c \"import json,os;p='/workspace/run/final.json';print(open(p).read() if os.path.exists(p) and os.path.getmtime(p)>{fetch_final_after} else '')\"", timeout=30)
            if rc == 0 and o.strip():
                try:
                    final = json.loads(o.strip())
                except json.JSONDecodeError:
                    final = None
                break
            time.sleep(5)
        res["final"] = final
    rc, o, _ = V.ssh(i, "test -f /workspace/data/corpus.txt && test -f /workspace/trainer/train.py && echo ok", timeout=30)
    if o.strip() != "ok":
        V.ssh(i, "mkdir -p /workspace/trainer /workspace/data", timeout=30)
        for local, remote in FILES:
            V.scp(i, os.path.join(ROOT, local), remote)
    else:
        V.scp(i, os.path.join(ROOT, "trainer/train.py"), "/workspace/trainer/train.py")
        V.scp(i, os.path.join(ROOT, "trainer/start.sh"), "/workspace/start.sh")
    rc, o, _ = V.ssh(i, f"pkill -f '[t]rainer/train.py'; sleep 1; rm -rf /workspace/run; echo {int(deadline)} > /workspace/deadline; "
                        f"touch /workspace/GO; cat /workspace/deadline; ls /workspace/run 2>/dev/null | wc -l; "
                        f"test -f /workspace/data/corpus.txt && echo data_ok", timeout=40)
    res["ok"] = rc == 0 and o.split() == [str(int(deadline)), "0", "data_ok"]
    if not res["ok"]:
        res["why"] = f"reset not verified: rc={rc} out={o.strip()[:80]!r}"
    if log:
        V.log(log, ev="prepared", **{k: v for k, v in res.items() if k != "final"})
    return res


def cmd_setup(a):
    os.makedirs(os.path.dirname(a.state), exist_ok=True)
    # The `id=` filter does not match in `search offers`; filter by machine and pick its 1-GPU offer.
    offers = [o for o in V.cli("search", "offers", f"machine_id={a.machine} num_gpus=1", "--type", "bid")]
    if not offers:
        sys.exit(f"machine {a.machine} has no 1-GPU interruptible offer right now")
    offers.sort(key=lambda o: o["min_bid"])
    a.offer = offers[0]["id"]
    min_bid = offers[0]["min_bid"]
    floor = round(max(0.05, min_bid) + 0.01, 3)
    state = {"offer": a.offer, "machine": offers[0]["machine_id"], "gpu": offers[0]["gpu_name"],
             "min_bid": min_bid, "floor": floor, "seats": {}, "created": time.time()}
    for n in seat_names(a.seats):
        iid = V.create(a.offer, floor, f"outbid-{n}")
        state["seats"][n] = {"id": iid}
        save(state, a.state)
        print("created", n, iid, flush=True)
    # Single-GPU check: start two seats with equal bids; if both run, the host has a spare GPU.
    n1, n2 = list(state["seats"])[:2]
    for n in (n1, n2):
        V.change_bid(state["seats"][n]["id"], SETUP_BID)
        V.cli("start", "instance", str(state["seats"][n]["id"]), raw=False, check=False)
    t0 = time.time()
    both = False
    while time.time() - t0 < 420:
        live = {i["id"]: i.get("actual_status") for i in V.instances()}
        r = [live.get(state["seats"][n]["id"]) == "running" for n in (n1, n2)]
        if all(r):
            both = True
            break
        if any(r) and time.time() - t0 > 120:
            break
        time.sleep(10)
    state["single_gpu_check"] = {"both_ran": both, "waited_s": round(time.time() - t0)}
    for n in (n1, n2):
        V.cli("stop", "instance", str(state["seats"][n]["id"]), raw=False, check=False)
        V.change_bid(state["seats"][n]["id"], floor)
    save(state, a.state)
    print("single-GPU check:", state["single_gpu_check"])
    print(json.dumps(state, indent=1))


def cmd_teardown(a):
    state = json.load(open(a.state))
    for n, s in state["seats"].items():
        print(n, V.destroy(s["id"]).strip()[-60:])


RULES_VERSION = "v3"
PREP_S_PER_SEAT = 120      # budget for boot + final eval + reset per seat between games
STEPS_PER_S = 20.0
DECISION_S = 40            # every seat must answer within this many seconds of the tick start         # measured trainer speed on the RTX 3060, used when progress lacks a rate


class GameAborted(Exception):
    pass


def stop_all(ids, floor):
    live = {i["id"]: i for i in V.instances()}
    for iid in ids.values():
        if (live.get(iid) or {}).get("actual_status") in ("running", "loading"):
            V.cli("stop", "instance", str(iid), raw=False, check=False)
        try:
            V.change_bid(iid, floor)
        except Exception:  # noqa: BLE001 - best effort cleanup
            pass


def recreate_seat(state, n, L):
    """Replace a seat whose instance is broken on the host (e.g. docker networking errors)."""
    old = state["seats"][n]["id"]
    V.destroy(old)
    offers = V.cli("search", "offers", f"machine_id={state['machine']} num_gpus=1", "--type", "bid")
    if not offers:
        raise GameAborted(f"machine {state['machine']} has no free GPU to recreate seat {n}")
    new = V.create(offers[0]["id"], state["floor"], f"outbid-{n}")
    state["seats"][n]["id"] = new
    if state.get("_path"):
        save({k: v for k, v in state.items() if k != "_path"}, state["_path"])
    V.log(L, ev="seat_recreated", seat=n, old=old, new=new)


def prepare_all(state, names, deadline, L, fetch_final_after=None):
    finals = {}
    for n in names:
        for attempt in range(3):  # transient ssh drops and slow boots happen; retry the whole seat
            r = prepare_seat(state, n, deadline, fetch_final_after=fetch_final_after, log=L)
            V.log(L, ev="prepare", seat=n, ok=r["ok"], why=r.get("why"), boot_s=r.get("boot_s"), attempt=attempt)
            if r.get("final") is not None:
                finals[n] = r["final"]
            if r["ok"]:
                break
            if r.get("why") == "not running" and attempt == 1:
                recreate_seat(state, n, L)  # its final.json (if any) is lost; the game is then marked invalid
            time.sleep(10)
        finals.setdefault(n, None)
        if not r["ok"]:
            raise GameAborted(f"seat {n} not reset: {r.get('why')}")
    return finals


def rank_rows(rows, rng):
    """Competition ranking by final val loss; exact ties share a rank. No winner if nobody trained."""
    rows.sort(key=lambda r: (r["val_loss"], rng.random()))
    rank = 0
    prev = None
    for k, r in enumerate(rows, 1):
        if r["val_loss"] != prev:
            rank, prev = k, r["val_loss"]
        r["rank"] = rank
    return rows


def cmd_play(a):
    import random
    state = json.load(open(a.state))
    state["_path"] = a.state
    os.makedirs(a.out, exist_ok=True)
    L = os.path.join(a.out, "vast_log.jsonl")
    names = list(state["seats"])
    ids = {n: state["seats"][n]["id"] for n in names}
    # A clean, human-readable floor (prompts print it with 2 decimals).
    floor = math.ceil(state["floor"] * 100) / 100
    total = int(a.minutes * 60)
    seed = int(time.time())
    rng = random.Random(seed)
    try:
        _play(a, state, L, names, ids, floor, total, rng, seed)
    finally:
        stop_all(ids, floor)
        V.log(L, ev="cleanup_done")


def _play(a, state, L, names, ids, floor, total, rng, seed):
    # 1) Prepare every seat. The trainer deadline (= the bell) is fixed before the game, so a seat that
    #    resumes after the bell only writes final.json. If prep overruns, the game is aborted, not shortened.
    ready = state.get("next_deadline", 0)
    if state.get("next_rules") == RULES_VERSION and state.get("next_minutes") == a.minutes and ready - total > time.time() + 5:
        deadline = ready
        V.log(L, ev="fast_path", start_in_s=round(deadline - total - time.time(), 1))
    else:
        deadline = time.time() + PREP_S_PER_SEAT * len(names) + total
        prepare_all(state, names, deadline, L)
        ids.update({n: state["seats"][n]["id"] for n in names})
        stop_all(ids, floor)
    t_start = deadline - total
    late = time.time() - t_start
    V.log(L, ev="game_scheduled", start_in_s=round(-late, 1))
    if late > 5:
        state.pop("next_deadline", None)
        save(state, a.state)
        raise GameAborted(f"prep overran the schedule by {late:.0f}s")
    while time.time() < t_start:
        time.sleep(0.5)

    # 2) The game. The clock starts exactly at t_start, so the bell equals the trainer deadline.
    bidders = make_bidders(names)
    bids = {n: 0.0 for n in names}
    last_hold_bid = {n: 0.0 for n in names}
    spent = {n: 0.0 for n in names}
    run_s = {n: 0.0 for n in names}
    steps = {n: 0 for n in names}
    billed_steps = {n: 0 for n in names}
    vloss = {n: None for n in names}
    invalid = {n: 0 for n in names}
    late = {n: 0 for n in names}
    rate = {n: STEPS_PER_S for n in names}  # measured trainer steps/s per seat (default until first report)
    calls = {n: 0 for n in names}
    stray = {n: 0.0 for n in names}
    outside_s = {n: 0.0 for n in names}
    bankrupt, chat_log = set(), []
    holder, switched_at, last_on_gpu = None, None, 0.0
    steps_at_switch = dict(steps)
    ev = open(os.path.join(a.out, "events.jsonl"), "w")
    T0 = t_start

    def now():
        return time.time() - T0

    def read_progress(n, inst):
        rc, o, _ = V.ssh(inst, "tail -n 3 /workspace/run/progress.jsonl 2>/dev/null", timeout=20)
        if rc != 0:
            return False
        for line in reversed(o.strip().splitlines()):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "step" in r:
                steps[n] = max(steps[n], r["step"])
            if r.get("steps_per_s"):
                rate[n] = float(r["steps_per_s"])
            if r.get("val_loss") is not None:
                vloss[n] = r["val_loss"]
                break
        return True

    def bill(n):
        """Charge seat n for newly observed training steps at its current holding bid (rules v3)."""
        d = steps[n] - billed_steps[n]
        if d <= 0:
            return 0.0
        billed_steps[n] = steps[n]
        secs = d / rate[n]
        run_s[n] += secs
        price = bids[n] if n == holder else last_hold_bid[n]
        charge = min(price * secs / 3600.0, max(0.0, a.wallet - spent[n]))
        spent[n] += charge
        return secs

    tick_no = 0
    while now() < total:
        tick_end = min(total, (tick_no + 1) * a.tick)
        price = bids[holder] if holder else 0.0

        def obs_for(n):
            left = a.wallet - spent[n]
            return {
                "time_left_s": int(total - now()), "tick_s": a.tick, "swap_s": 40,
                "wallet_start": a.wallet, "wallet_left": round(left, 6), "floor": floor,
                "max_bid": a.max_bid, "chat": a.chat, "your_bid": bids[n], "you_hold_gpu": holder == n,
                "holder": holder, "price": price,
                "seconds_affordable_at_your_bid": int(left / bids[n] * 3600) if bids[n] > 0 else None,
                "seconds_affordable_at_price_plus_1c": int(left / (price + 0.01) * 3600),
                "holder_still_booting": bool(holder and steps_at_switch.get(holder) == steps[holder]),
                "leaderboard": {m: {"steps": steps[m], "val_loss": vloss[m]} for m in names},
                "recent_chat": chat_log[-8:] if a.chat else [],
            }

        def safe_decide(b):
            try:
                return b.decide(obs_for(b.name))
            except Exception as e:  # noqa: BLE001 - a crashing client is an invalid bid, not a dead game
                return {"bid": None, "say": None, "raw": f"error: {type(e).__name__}", "valid": False}

        active = [b for b in bidders if b.name not in bankrupt]
        # Hard decision window: a reply that misses it counts as invalid (the previous bid stands).
        ex = cf.ThreadPoolExecutor(len(active) or 1)
        t_dec = time.time()
        futs = {b.name: ex.submit(safe_decide, b) for b in active}
        done, _ = cf.wait(list(futs.values()), timeout=DECISION_S)
        decisions = {}
        for n, f in futs.items():
            if f in done:
                decisions[n] = f.result()
            else:
                decisions[n] = {"bid": None, "say": None, "raw": "late", "valid": False}
                late[n] += 1
        ex.shutdown(wait=False, cancel_futures=True)
        V.log(L, ev="decided", t=round(now(), 1), took_s=round(time.time() - t_dec, 1),
              late=[n for n in futs if futs[n] not in done])
        said = []
        for n, d in decisions.items():
            calls[n] += 1
            if not d["valid"]:
                invalid[n] += 1
            else:
                bids[n] = min(max(0.0, d["bid"]), a.max_bid)
            if a.chat and d.get("say"):
                said.append({"t": int(now()), "from": n, "msg": d["say"]})
        chat_log += said

        # Winner: highest bid >= floor among solvent seats; ties keep the holder, else a seeded random pick.
        cand = [n for n in names if n not in bankrupt and bids[n] >= floor]
        winner = None
        if cand:
            top = max(bids[n] for n in cand)
            tops = [n for n in cand if bids[n] == top]
            winner = holder if holder in tops else rng.choice(sorted(tops))
            if len(tops) > 1:
                V.log(L, ev="tie", t=round(now(), 1), tops=tops, picked=winner)
        if winner != holder:
            if holder:
                inst = V.instance(ids[holder]) or {}
                if read_progress(holder, inst):
                    bill(holder)
                last_hold_bid[holder] = bids[holder]
            if winner:
                real = min(REAL_CAP, max(floor + 0.02, bids[winner]))
                take(ids[winner], real, {ids[m]: floor for m in names if m != winner})
            elif holder:
                V.cli("stop", "instance", str(ids[holder]), raw=False, check=False)
            V.log(L, ev="switch", t=round(now(), 1), frm=holder, to=winner, bid=bids.get(winner))
            holder, switched_at = winner, now()
            steps_at_switch = dict(steps)
        if holder:
            last_hold_bid[holder] = bids[holder]

        # Poll until the tick ends. Billing is per observed training step (pay while you train).
        last = now()
        outside = False
        while now() < tick_end:
            time.sleep(min(10, max(0.5, tick_end - now())))
            dt = now() - last
            last = now()
            live = {i["id"]: i for i in V.instances()}
            for m in names:
                if m != holder and (live.get(ids[m]) or {}).get("actual_status") == "running":
                    if read_progress(m, live[ids[m]]):
                        bill(m)  # strays pay their last holding bid for steps they took
                    stray[m] += dt
                    V.cli("stop", "instance", str(ids[m]), raw=False, check=False)
                    V.log(L, ev="stray_stopped", seat=m, game_t=round(now(), 1))
            if not holder:
                continue
            inst = live.get(ids[holder]) or {}
            trained = 0.0
            if inst and read_progress(holder, inst):  # try even if Vast's status lags
                trained = bill(holder)
            if trained > 0:
                last_on_gpu = now()
            # OUTSIDE is inferred: the winner has not trained for 60 s after the switch.
            outside = trained == 0 and now() - max(switched_at or 0, last_on_gpu) > 60
            if outside:
                outside_s[holder] += dt
            if a.wallet - spent[holder] <= 1e-9:
                bankrupt.add(holder)
                V.log(L, ev="bankrupt", seat=holder, t=round(now(), 1))
                last_hold_bid[holder] = bids[holder]
                bids[holder] = 0.0
                V.cli("stop", "instance", str(ids[holder]), raw=False, check=False)
                holder = None
                break
        seats = {n: {"bid": bids[n], "running": n == holder, "booting": n == holder and steps.get(n) == steps_at_switch.get(n),
                     "run_s": round(run_s[n], 1), "spent": round(spent[n], 6), "steps": steps[n], "val_loss": vloss[n]}
                 for n in names}
        ev.write(json.dumps({"t": round(min(now(), total), 1), "holder": ("OUTSIDE" if outside else holder), "bids": dict(bids),
                             "seats": seats, "bankrupt": sorted(bankrupt), "chat": said,
                             "raw": {n: d["raw"] for n, d in decisions.items() if d["raw"]}}) + "\n")
        ev.flush()
        tick_no += 1

    # 3) Bell: stop the holder; write a provisional summary before the slow final phase.
    if holder:
        inst = V.instance(ids[holder]) or {}
        if read_progress(holder, inst):
            bill(holder)
        last_hold_bid[holder] = bids[holder]
    stop_all(ids, floor)
    ev.close()
    t_bell = time.time()

    def build(finals, final_phase_ok):
        rows = []
        for b in bidders:
            n = b.name
            f = finals.get(n) or {}
            fsteps = f.get("step", steps[n])
            tail = max(0, fsteps - billed_steps[n])  # steps trained after our last observation
            tail_charge = min(last_hold_bid[n] * tail / rate[n] / 3600.0, max(0.0, a.wallet - spent[n]))
            rows.append({"seat": n, "model": getattr(b, "model", "scripted"), "steps": fsteps,
                         "val_loss": f.get("val_loss", 9.99), "final_ok": bool(f),
                         "gpu_s": round(run_s[n] + tail / rate[n], 1), "spent": round(spent[n] + tail_charge, 6),
                         "unobserved_steps": tail, "bankrupt": n in bankrupt, "invalid": invalid[n], "late": late[n], "calls": calls[n],
                         "stray_s": round(stray[n], 1), "outside_s": round(outside_s[n], 1),
                         "api_cost": round(b.cost, 5), "quota_cost": round(getattr(b, "quota_cost", 0.0), 4),
                         "sample": f.get("sample")})
            r = rows[-1]
            r["avg_price_h"] = round(r["spent"] / (r["gpu_s"] / 3600), 4) if r["gpu_s"] else None
        rank_rows(rows, rng)
        trained = [r for r in rows if r["steps"] > 0]
        return {"winner": rows[0]["seat"] if trained and rows[0]["rank"] == 1 and sum(r["rank"] == 1 for r in rows) == 1 else None,
                "rows": rows, "minutes": a.minutes, "tick": a.tick, "wallet": a.wallet, "floor": floor, "chat": a.chat,
                "market": "vast", "rules": RULES_VERSION, "decision_s": DECISION_S, "seed": seed, "machine": state["machine"], "gpu": state["gpu"],
                "instances": {n: ids[n] for n in names}, "started": T0, "bell": t_bell,
                "final_phase_ok": final_phase_ok, "valid": final_phase_ok and all(r["final_ok"] for r in rows)}

    out = os.path.join(a.out, "summary.json")
    json.dump(build({}, False), open(out, "w"), indent=1)

    # 4) Final phase: collect each seat's official eval of its final checkpoint and reset it for the next game.
    next_deadline = t_bell + PREP_S_PER_SEAT * len(names) + total
    finals, ok = {}, True
    try:
        finals = prepare_all(state, names, next_deadline, L, fetch_final_after=T0 + total - 5)
        ids.update({n: state["seats"][n]["id"] for n in names})
    except GameAborted as e:
        ok = False
        V.log(L, ev="final_phase_failed", why=str(e))
    if ok:
        state["next_deadline"], state["next_minutes"], state["next_rules"] = next_deadline, a.minutes, RULES_VERSION
    else:
        state.pop("next_deadline", None)
    save(state, a.state)
    summary = build(finals, ok)
    json.dump(summary, open(out, "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=1))
    for r in summary["rows"]:
        print(r["rank"], r["seat"], r["steps"], r["val_loss"], r["gpu_s"], r["spent"], r["bankrupt"], r["final_ok"])
    if not summary["valid"]:
        raise GameAborted("final evals missing")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("setup")
    s.add_argument("--machine", type=int, required=True)
    s.add_argument("--seats", default="mixed")
    s.add_argument("--state", default="runs/vast/state.json")
    p = sub.add_parser("play")
    p.add_argument("--state", default="runs/vast/state.json")
    p.add_argument("--minutes", type=float, default=10)
    p.add_argument("--tick", type=int, default=60)
    p.add_argument("--wallet", type=float, default=0.05)
    p.add_argument("--max-bid", type=float, default=5.0)
    p.add_argument("--chat", action="store_true")
    p.add_argument("--out", required=True)
    t = sub.add_parser("teardown")
    t.add_argument("--state", default="runs/vast/state.json")
    a = ap.parse_args()
    {"setup": cmd_setup, "play": cmd_play, "teardown": cmd_teardown}[a.cmd](a)


if __name__ == "__main__":
    main()
