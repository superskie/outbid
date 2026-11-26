"""Run one Outbid game.

Usage:
  python -m outbid.game --market mock --seats bots --minutes 20 --tick 30 --out runs/g001
  python -m outbid.game --market mock --seats llm --chat --out runs/llm_smoke

Writes <out>/events.jsonl (one line per tick) and <out>/summary.json.
"""

import argparse
import concurrent.futures as cf
import json
import os
import random
import time

from .agents import ClaudeCodeBidder, FixedBidder, LLMBidder, PacerBidder, SniperBidder
from .market import MockMarket, val_loss

# Flagship model per lab. Claude runs through the local Claude Code login (ClaudeCodeBidder),
# the others through Orbio.
LLM_SEATS = {
    "GPT": "~openai/gpt-sol-latest",
    "Gemini": "~google/gemini-pro-latest",
    "Claude": "claude-code:claude-fable-5-2",
    "DeepSeek": "~deepseek/deepseek-pro-latest",
    "Kimi": "~moonshotai/kimi-latest",
}


def llm_bidder(name, model):
    if model.startswith("claude-code:"):
        return ClaudeCodeBidder(name, model.split(":", 1)[1])
    return LLMBidder(name, model)


def make_seats(kind):
    if kind == "bots":
        return [FixedBidder("Fixed10", 0.10), PacerBidder("Pacer"),
                SniperBidder("Sniper"), FixedBidder("Fixed30", 0.30)]
    if kind == "llm":
        return [llm_bidder(n, m) for n, m in LLM_SEATS.items()]
    if kind == "mixed":
        return [llm_bidder(n, m) for n, m in LLM_SEATS.items()] + [PacerBidder("Pacer")]
    raise ValueError(kind)


def play(seats, minutes=20, tick=30, wallet=0.05, floor=0.05, max_bid=5.0,
         swap_s=45.0, chat=False, out="runs/game", seed=0, rotate=0):
    os.makedirs(out, exist_ok=True)
    rng = random.Random(seed)
    if rotate:
        seats = seats[rotate % len(seats):] + seats[:rotate % len(seats)]
    names = [s.name for s in seats]
    m = MockMarket(names, floor=floor, swap_s=swap_s)
    total = minutes * 60
    bids = {n: 0.0 for n in names}
    invalid = {n: 0 for n in names}
    calls = {n: 0 for n in names}
    bankrupt = set()
    chat_log = []
    ev = open(os.path.join(out, "events.jsonl"), "w")
    while m.now < total:
        snap = m.snapshot()
        price = m.seats[m.holder].bid if m.holder in m.seats else 0.0
        board = {n: {"steps": snap["seats"][n]["steps"], "val_loss": val_loss(snap["seats"][n]["steps"])}
                 for n in names}

        def obs_for(n):
            s = snap["seats"][n]
            return {
                "time_left_s": int(total - m.now), "tick_s": tick, "swap_s": swap_s,
                "wallet_start": wallet, "wallet_left": round(wallet - s["spent"], 6),
                "floor": floor, "max_bid": max_bid, "chat": chat,
                "your_bid": bids[n], "you_hold_gpu": m.holder == n,
                "holder": m.holder, "price": price,
                "seconds_affordable_at_your_bid": int((wallet - s["spent"]) / bids[n] * 3600) if bids[n] > 0 else None,
                "seconds_affordable_at_price_plus_1c": int((wallet - s["spent"]) / (price + 0.01) * 3600),
                "holder_still_booting": bool(m.holder in m.seats and snap["seats"][m.holder]["booting"]),
                "leaderboard": board, "recent_chat": chat_log[-8:] if chat else [],
            }

        active = [s for s in seats if s.name not in bankrupt]
        with cf.ThreadPoolExecutor(len(active) or 1) as ex:
            decisions = dict(zip([s.name for s in active],
                                 ex.map(lambda s: s.decide(obs_for(s.name)), active)))
        said = []
        for n, d in decisions.items():
            calls[n] += 1
            if not d["valid"]:
                invalid[n] += 1  # keep previous bid
            else:
                bids[n] = min(max(0.0, d["bid"]), max_bid)
            if chat and d.get("say"):
                said.append({"t": int(m.now), "from": n, "msg": d["say"]})
            m.set_bid(n, bids[n])
        chat_log += said
        # Advance in 1 s slices so wallets cannot overdraw.
        for _ in range(tick):
            for n in names:
                left = wallet - m.seats[n].spent
                if n not in bankrupt and (left <= 1e-9 or (m.holder == n and left < bids[n] / 3600.0)):
                    bankrupt.add(n)
                    bids[n] = 0.0
                    m.set_bid(n, 0.0)
            m.advance(1.0)
            if m.now >= total:
                break
        snap2 = m.snapshot()
        ev.write(json.dumps({
            "t": snap2["t"], "holder": snap2["holder"], "bids": dict(bids),
            "seats": snap2["seats"], "bankrupt": sorted(bankrupt), "chat": said,
            "raw": {n: d["raw"] for n, d in decisions.items() if d["raw"]},
        }) + "\n")
        ev.flush()
    ev.close()
    final = m.snapshot()
    rows = []
    for n in names:
        s = final["seats"][n]
        rows.append({"seat": n, "model": getattr(next(x for x in seats if x.name == n), "model", "scripted"),
                     "steps": s["steps"], "val_loss": val_loss(s["steps"]), "gpu_s": s["run_s"],
                     "spent": s["spent"], "avg_price_h": round(s["spent"] / (s["run_s"] / 3600), 4) if s["run_s"] else None,
                     "bankrupt": n in bankrupt, "invalid": invalid[n], "calls": calls[n],
                     "api_cost": round(next(x for x in seats if x.name == n).cost, 5),
                     "quota_cost": round(getattr(next(x for x in seats if x.name == n), "quota_cost", 0.0), 4)})
    rows.sort(key=lambda r: (r["val_loss"], r["spent"]))
    summary = {"winner": rows[0]["seat"], "rows": rows, "minutes": minutes, "tick": tick,
               "wallet": wallet, "floor": floor, "swap_s": swap_s, "chat": chat, "rotate": rotate,
               "market": "mock"}
    json.dump(summary, open(os.path.join(out, "summary.json"), "w"), indent=1)
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--market", default="mock", choices=["mock"])
    ap.add_argument("--seats", default="bots")
    ap.add_argument("--minutes", type=float, default=20)
    ap.add_argument("--tick", type=int, default=60)
    ap.add_argument("--wallet", type=float, default=0.05)
    ap.add_argument("--chat", action="store_true")
    ap.add_argument("--rotate", type=int, default=0)
    ap.add_argument("--out", default="runs/game")
    a = ap.parse_args()
    t0 = time.time()
    s = play(make_seats(a.seats), minutes=a.minutes, tick=a.tick, wallet=a.wallet,
             chat=a.chat, out=a.out, rotate=a.rotate)
    print(json.dumps(s, indent=1))
    print(f"wall {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
