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
    json.dump(state, open(tmp, "w"), indent=1)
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
    """Start the seat, collect its final.json from the last game, reset it for the next game."""
    iid = state["seats"][name]["id"]
    floors = {state["seats"][n]["id"]: state["floor"] for n in state["seats"] if n != name}
    take(iid, SETUP_BID, floors)
    i, dt = wait_running(iid)
    if not i:
        return {"seat": name, "ok": False, "why": "not running"}
    res = {"seat": name, "ok": True, "boot_s": round(dt, 1)}
    if fetch_final_after:
        final = None
        t0 = time.time()
        while time.time() - t0 < 150:
            rc, o, _ = V.ssh(i, f"python3 -c \"import json,os;p='/workspace/run/final.json';print(open(p).read() if os.path.exists(p) and os.path.getmtime(p)>{fetch_final_after} else '')\"", timeout=30)
            if rc == 0 and o.strip():
                final = json.loads(o.strip())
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
    V.ssh(i, f"pkill -f '[t]rainer/train.py'; rm -rf /workspace/run; echo {int(deadline)} > /workspace/deadline; touch /workspace/GO", timeout=30)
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


def cmd_play(a):
    state = json.load(open(a.state))
    os.makedirs(a.out, exist_ok=True)
    L = os.path.join(a.out, "vast_log.jsonl")
    names = list(state["seats"])
    ids = {n: state["seats"][n]["id"] for n in names}
    floor = state["floor"]
    total = int(a.minutes * 60)

    # 1) Prepare every seat (also collects nothing on the first game). Deadline is fixed
    #    in advance so a seat that resumes after the bell writes final.json instead of training.
    ready = state.get("next_deadline", 0)
    if ready - total > time.time() and state.get("next_minutes") == a.minutes:
        deadline = ready  # seats were already reset by the previous game's final phase
    else:
        deadline = time.time() + 75 * len(names) + total
        for n in names:
            V.log(L, ev="prepare", seat=n, res=prepare_seat(state, n, deadline, log=L))
        V.cli("stop", "instance", str(ids[names[-1]]), raw=False, check=False)
        for n in names:
            V.change_bid(ids[n], floor)
    V.log(L, ev="game_scheduled", start_in_s=round(deadline - total - time.time(), 1))
    t_start = deadline - total
    while time.time() < t_start:
        time.sleep(1)

    # 2) The game.
    bidders = make_bidders(names)
    bids = {n: 0.0 for n in names}
    spent = {n: 0.0 for n in names}
    run_s = {n: 0.0 for n in names}
    steps = {n: 0 for n in names}
    vloss = {n: None for n in names}
    invalid = {n: 0 for n in names}
    calls = {n: 0 for n in names}
    stray = {n: 0.0 for n in names}
    outside_s = {n: 0.0 for n in names}
    last_on_gpu = 0.0
    bankrupt, chat_log = set(), []
    holder, switched_at = None, None
    ev = open(os.path.join(a.out, "events.jsonl"), "w")
    T0 = time.time()

    def now():
        return time.time() - T0

    def read_progress(n, inst):
        rc, o, _ = V.ssh(inst, "tail -n 3 /workspace/run/progress.jsonl 2>/dev/null", timeout=20)
        for line in reversed(o.strip().splitlines()):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "step" in r:
                steps[n] = max(steps[n], r["step"])
            if r.get("val_loss") is not None:
                vloss[n] = r["val_loss"]
                break

    tick_no = 0
    while now() < total:
        tick_end = min(total, (tick_no + 1) * a.tick)
        price = bids[holder] if holder else 0.0

        def obs_for(n):
            left = a.wallet - spent[n]
            return {
                "time_left_s": int(total - now()), "tick_s": a.tick, "swap_s": 30,
                "wallet_start": a.wallet, "wallet_left": round(left, 6), "floor": floor,
                "max_bid": a.max_bid, "chat": a.chat, "your_bid": bids[n], "you_hold_gpu": holder == n,
                "holder": holder, "price": price,
                "seconds_affordable_at_your_bid": int(left / bids[n] * 3600) if bids[n] > 0 else None,
                "seconds_affordable_at_price_plus_1c": int(left / (price + 0.01) * 3600),
                "holder_still_booting": bool(holder and switched_at and steps_at_switch.get(holder) == steps[holder]),
                "leaderboard": {m: {"steps": steps[m], "val_loss": vloss[m]} for m in names},
                "recent_chat": chat_log[-8:] if a.chat else [],
            }

        active = [b for b in bidders if b.name not in bankrupt]
        with cf.ThreadPoolExecutor(len(active) or 1) as ex:
            decisions = dict(zip([b.name for b in active], ex.map(lambda b: b.decide(obs_for(b.name)), active)))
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

        # Winner: highest bid >= floor among solvent seats; ties keep the holder.
        cand = [n for n in names if n not in bankrupt and bids[n] >= floor]
        winner = None
        if cand:
            top = max(bids[n] for n in cand)
            tops = [n for n in cand if bids[n] == top]
            winner = holder if holder in tops else tops[0]
        if winner != holder:
            if holder:
                inst = V.instance(ids[holder]) or {}
                if inst.get("actual_status") == "running":
                    read_progress(holder, inst)
            if winner:
                real = min(REAL_CAP, max(floor + 0.02, bids[winner]))
                take(ids[winner], real, {ids[m]: floor for m in names if m != winner})
            else:
                V.cli("stop", "instance", str(ids[holder]), raw=False, check=False)
            V.log(L, ev="switch", t=round(now(), 1), frm=holder, to=winner, bid=bids.get(winner))
            holder, switched_at = winner, now()
            steps_at_switch = dict(steps)
        elif tick_no == 0:
            steps_at_switch = dict(steps)

        # Poll Vast until the tick ends; bill the holder at its own bid.
        last = now()
        outside = False
        while now() < tick_end:
            time.sleep(min(10, max(0.5, tick_end - now())))
            dt = now() - last
            last = now()
            live = {i["id"]: i for i in V.instances()}
            for m in names:
                if m != holder and (live.get(ids[m]) or {}).get("actual_status") == "running":
                    stray[m] += dt
                    V.cli("stop", "instance", str(ids[m]), raw=False, check=False)
                    V.log(L, ev="stray_stopped", seat=m, game_t=round(now(), 1))
            if not holder:
                continue
            inst = live.get(ids[holder]) or {}
            running = inst.get("actual_status") == "running"
            before = steps[holder]
            if running:
                read_progress(holder, inst)
            # Vast's status lags; count GPU time whenever the holder is running or its steps advanced.
            on_gpu = running or steps[holder] > before
            # Seconds of real GPU time this poll: the whole slice if Vast says running, else what the
            # step counter proves (Vast's status lags behind the container by up to a minute).
            gpu_dt = dt if running else min(dt, (steps[holder] - before) / 20.0)
            if on_gpu:
                run_s[holder] += gpu_dt
                last_on_gpu = now()
            # Rules v2: pay only while you actually hold the GPU (like Vast, which bills running time).
            # If the winner has not been running for 60 s since the switch, an outside renter has the GPU.
            outside = (not on_gpu) and switched_at is not None and now() - max(switched_at, last_on_gpu) > 60
            if on_gpu:
                spent[holder] += bids[holder] * gpu_dt / 3600.0
            elif outside:
                outside_s[holder] += dt
            if a.wallet - spent[holder] <= 0:
                bankrupt.add(holder)
                bids[holder] = 0.0
                V.log(L, ev="bankrupt", seat=holder, t=round(now(), 1))
                break
        seats = {n: {"bid": bids[n], "running": n == holder, "booting": n == holder and steps.get(n) == steps_at_switch.get(n),
                     "run_s": round(run_s[n], 1), "spent": round(spent[n], 6), "steps": steps[n], "val_loss": vloss[n]}
                 for n in names}
        ev.write(json.dumps({"t": round(min(now(), total), 1), "holder": ("OUTSIDE" if outside else holder), "bids": dict(bids),
                             "seats": seats, "bankrupt": sorted(bankrupt), "chat": said,
                             "raw": {n: d["raw"] for n, d in decisions.items() if d["raw"]}}) + "\n")
        ev.flush()
        tick_no += 1

    # 3) Bell: stop the holder, then collect each seat's official final eval and sample.
    if holder:
        inst = V.instance(ids[holder]) or {}
        if inst.get("actual_status") == "running":
            read_progress(holder, inst)
        V.cli("stop", "instance", str(ids[holder]), raw=False, check=False)
    ev.close()
    t_bell = time.time()
    next_deadline = t_bell + 75 * len(names) + total  # also resets seats for the next game
    finals = {}
    for n in names:
        r = prepare_seat(state, n, next_deadline, fetch_final_after=deadline - 5, log=L)
        finals[n] = r.get("final")
    V.cli("stop", "instance", str(ids[names[-1]]), raw=False, check=False)
    for n in names:
        V.change_bid(ids[n], floor)
    state["next_deadline"], state["next_minutes"] = next_deadline, a.minutes
    save(state, a.state)

    rows = []
    for b in bidders:
        n = b.name
        f = finals.get(n) or {}
        rows.append({"seat": n, "model": getattr(b, "model", "scripted"), "steps": f.get("step", steps[n]),
                     "val_loss": f.get("val_loss", vloss[n] if vloss[n] is not None else 9.99),
                     "gpu_s": round(run_s[n], 1), "spent": round(spent[n], 6),
                     "avg_price_h": round(spent[n] / (run_s[n] / 3600), 4) if run_s[n] else None,
                     "bankrupt": n in bankrupt, "invalid": invalid[n], "calls": calls[n],
                     "stray_s": round(stray[n], 1), "outside_s": round(outside_s[n], 1), "api_cost": round(b.cost, 5), "quota_cost": round(getattr(b, "quota_cost", 0.0), 4),
                     "sample": f.get("sample")})
    rows.sort(key=lambda r: (r["val_loss"], r["spent"]))
    insts = {n: V.instance(ids[n]) or {} for n in names}
    summary = {"winner": rows[0]["seat"], "rows": rows, "minutes": a.minutes, "tick": a.tick, "wallet": a.wallet,
               "floor": floor, "chat": a.chat, "market": "vast", "rules": "v2-pay-while-running", "machine": state["machine"], "gpu": state["gpu"],
               "instances": {n: {"id": ids[n], "dph_total": insts[n].get("dph_total")} for n in names},
               "started": T0, "bell": t_bell}
    json.dump(summary, open(os.path.join(a.out, "summary.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=1))
    for r in rows:
        print(r["seat"], r["steps"], r["val_loss"], r["gpu_s"], r["spent"], r["bankrupt"])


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
