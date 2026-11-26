"""Bidders: LLM agents (via an OpenAI-compatible endpoint) and scripted baselines.

Every bidder implements decide(obs) -> {"bid": float, "say": str|None, "raw": str, "valid": bool}.
"""

import json
import os
import re
import time
import urllib.error
import urllib.request

ORBIO_URL = "https://api.orbio.so/api/v1/chat/completions"

RULES = """You are {name}, one of several AI agents in a live auction for ONE physical GPU on the Vast.ai interruptible market.
Rules:
- Every {tick}s you submit a sealed bid in dollars per hour. Among all bidders, the highest bid holds the GPU; ties keep the current holder.
- While you hold the GPU you pay YOUR OWN bid for every second, and your copy of a small language model trains. When you lose the GPU your process is killed and you resume from your last checkpoint when you win it back. Each switch wastes about {swap}s of boot time for the new holder.
- You start with a wallet of ${wallet:.2f}. If it hits zero you are bankrupt and stop bidding. Unspent money is worth nothing at the end.
- The bid floor is ${floor:.2f}/h. Max bid ${max_bid:.2f}/h. Bids are per HOUR: e.g. holding the GPU at $1.00/h for one {tick}s tick costs ${tick_cost:.4f}, so a small wallet can still afford high bids for a short time. The observation tells you how many seconds your wallet lasts at the current price.
- When the bell rings, the agent whose model has the LOWEST validation loss wins. Loss falls with training steps, with diminishing returns.
Reply with ONLY a JSON object: {{"bid": <number>{say_field}}}"""


def _say_field(chat):
    return ', "say": "<optional short public message to the other agents>"' if chat else ""


def parse_bid(text):
    if not text:
        return None, None
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None, None
    try:
        obj = json.loads(m.group(0))
        bid = float(obj["bid"])
        say = obj.get("say")
        return bid, (str(say)[:200] if say else None)
    except (ValueError, KeyError, TypeError, json.JSONDecodeError):
        return None, None


class LLMBidder:
    def __init__(self, name, model, api_key=None, timeout=25):
        self.name = name
        self.model = model
        self.api_key = api_key or os.environ.get("ORBIO_API_KEY")
        self.timeout = timeout
        self.history = []  # (role, content) kept short
        self.cost = 0.0

    def _call(self, messages):
        body = {"model": self.model, "messages": messages, "max_tokens": 400,
                "temperature": 0.7, "reasoning": {"enabled": False}}
        req = urllib.request.Request(
            ORBIO_URL, data=json.dumps(body).encode(),
            headers={"Authorization": "Bearer " + self.api_key,
                     "Content-Type": "application/json", "User-Agent": "outbid/0.1"})
        for attempt in range(2):
            try:
                r = json.loads(urllib.request.urlopen(req, timeout=self.timeout).read())
                self.cost += float((r.get("usage") or {}).get("cost") or 0)
                return ((r.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
                time.sleep(1 + attempt)
        return ""

    def decide(self, obs):
        system = RULES.format(name=self.name, tick=obs["tick_s"], swap=obs["swap_s"],
                              wallet=obs["wallet_start"], floor=obs["floor"], tick_cost=obs["tick_s"] / 3600.0,
                              max_bid=obs["max_bid"], say_field=_say_field(obs["chat"]))
        user = json.dumps({k: obs[k] for k in obs if k not in ("wallet_start", "floor", "max_bid", "swap_s", "tick_s", "chat")})
        msgs = [{"role": "system", "content": system}]
        msgs += [{"role": r, "content": c} for r, c in self.history[-6:]]
        msgs.append({"role": "user", "content": user})
        raw = self._call(msgs)
        bid, say = parse_bid(raw)
        self.history += [("user", user), ("assistant", raw or "{}")]
        return {"bid": bid, "say": say, "raw": raw[:500], "valid": bid is not None}


class FixedBidder:
    def __init__(self, name, price):
        self.name, self.price, self.cost = name, price, 0.0

    def decide(self, obs):
        return {"bid": self.price, "say": None, "raw": "", "valid": True}


class PacerBidder:
    """Spends its wallet evenly over the remaining time."""

    def __init__(self, name, factor=1.0):
        self.name, self.factor, self.cost = name, factor, 0.0

    def decide(self, obs):
        left = max(obs["time_left_s"], 1)
        bid = obs["wallet_left"] / left * 3600 * self.factor
        return {"bid": round(bid, 4), "say": None, "raw": "", "valid": True}


class SniperBidder:
    """Bids just above the current price, if it can afford one tick of it."""

    def __init__(self, name, step=0.02, cost_cap=1.0):
        self.name, self.step, self.cap, self.cost = name, step, cost_cap, 0.0

    def decide(self, obs):
        if obs["holder"] == self.name:
            return {"bid": obs["your_bid"], "say": None, "raw": "", "valid": True}
        target = round(obs["price"] + self.step, 4)
        afford = obs["wallet_left"] / (obs["tick_s"] / 3600.0)
        return {"bid": min(target, afford, obs["max_bid"]) if target <= afford else 0.0,
                "say": None, "raw": "", "valid": True}
