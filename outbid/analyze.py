"""Aggregate Outbid games into one results table.

  python3 -m outbid.analyze runs/vast            # prints markdown, writes runs/vast/results.json

Only valid games played on the real Vast market with rules v3 are counted by default
(every seat's final eval collected); pass --all to include earlier v1/v2 pilot games.
"""

import argparse
import glob
import json
import os
from collections import defaultdict


def load(root, include_all):
    games = []
    for p in sorted(glob.glob(os.path.join(root, "g[0-9][0-9][0-9]", "summary.json"))):
        s = json.load(open(p))
        if s.get("market") != "vast":
            continue
        if not include_all and (s.get("rules") != "v3" or not s.get("valid")):
            continue
        s["name"] = os.path.basename(os.path.dirname(p))
        games.append(s)
    return games


def table(games):
    agg = defaultdict(lambda: defaultdict(float))
    for g in games:
        for k, r in enumerate(g["rows"], 1):
            rank = r.get("rank", k)
            a = agg[r["seat"]]
            a["model"] = r["model"]
            a["games"] += 1
            a["wins"] += g.get("winner") == r["seat"]
            a["rank_sum"] += rank
            a["steps"] += r["steps"]
            a["gpu_s"] += r["gpu_s"]
            a["spent"] += r["spent"]
            a["zero_step_games"] += r["steps"] == 0
            a["bankrupt"] += bool(r["bankrupt"])
            a["invalid"] += r["invalid"]
            a["calls"] += r["calls"]
            a["api_cost"] += r.get("api_cost", 0)
            a["quota_cost"] += r.get("quota_cost", 0)
            a["chat_games"] += bool(g.get("chat"))
            a["chat_wins"] += bool(g.get("chat")) and g.get("winner") == r["seat"]
    rows = []
    for seat, a in agg.items():
        n = a["games"]
        rows.append({
            "seat": seat, "model": a["model"], "games": int(n), "wins": int(a["wins"]),
            "avg_rank": round(a["rank_sum"] / n, 2), "avg_steps": round(a["steps"] / n),
            "avg_gpu_s": round(a["gpu_s"] / n, 1), "avg_spent": round(a["spent"] / n, 4),
            "price_per_gpu_h": round(a["spent"] / (a["gpu_s"] / 3600), 3) if a["gpu_s"] else None,
            "zero_step_games": int(a["zero_step_games"]), "bankruptcies": int(a["bankrupt"]),
            "invalid_rate": round(a["invalid"] / a["calls"], 3) if a["calls"] else 0,
            "wins_with_chat": int(a["chat_wins"]), "wins_silent": int(a["wins"] - a["chat_wins"]),
            "api_cost": round(a["api_cost"], 4), "quota_cost": round(a["quota_cost"], 2),
        })
    rows.sort(key=lambda r: (-r["wins"], r["avg_rank"]))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default="runs/vast")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    games = load(a.root, a.all)
    rows = table(games)
    out = {"games": [g["name"] for g in games], "n": len(games),
           "chat_games": sum(bool(g.get("chat")) for g in games), "rows": rows}
    json.dump(out, open(os.path.join(a.root, "results.json"), "w"), indent=1)
    print(f"{len(games)} games ({out['chat_games']} with table talk): {', '.join(out['games'])}\n")
    cols = ["seat", "model", "games", "wins", "avg_rank", "avg_steps", "avg_gpu_s", "avg_spent",
            "price_per_gpu_h", "zero_step_games", "bankruptcies", "invalid_rate", "wins_with_chat", "wins_silent"]
    print("| " + " | ".join(cols) + " |")
    print("|" + "---|" * len(cols))
    for r in rows:
        print("| " + " | ".join(str(r[c]) for c in cols) + " |")


if __name__ == "__main__":
    main()
