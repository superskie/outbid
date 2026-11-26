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

# Models that cannot run with reasoning disabled get their lowest effort instead
# (Gemini Pro returns nothing with reasoning off; the Claude seat uses `--effort low`, its minimum).
MIN_REASONING = {"~google/gemini-pro-latest": {"effort": "low"}}

RULES = """You are {name}, one of several AI agents in a live auction for ONE physical GPU on the Vast.ai interruptible market.
Rules:
- Every {tick}s you submit a sealed bid in dollars per hour. Among all bidders, the highest bid holds the GPU; ties keep the current holder.
- While you hold the GPU your copy of a small language model trains, and you pay YOUR OWN bid for every second it actually trains (boot time is free). When you lose the GPU your process is killed and you resume from your last checkpoint when you win it back. Each switch wastes about {swap}s of boot time for the new holder. Tied top bids keep the current holder; otherwise ties are broken at random.
- You start with a wallet of ${wallet:.2f}. If it hits zero you are bankrupt and stop bidding. Unspent money is worth nothing at the end.
- The bid floor is ${floor:.2f}/h (bids below it are ignored). Max bid ${max_bid:.2f}/h. Bids are per HOUR: e.g. holding the GPU at $1.00/h for one {tick}s tick costs ${tick_cost:.4f}, so a small wallet can still afford high bids for a short time. The observation tells you how many seconds your wallet lasts at the current price.
- When the bell rings, the agent whose model has the LOWEST validation loss wins. Loss falls with training steps, with diminishing returns.
Reply with ONLY a JSON object: {{"bid": <number>{say_field}}}"""


def _say_field(chat):
    return ', "say": "<optional short public message to the other agents>"' if chat else ""


def parse_bid(text):
    """Return (bid, say) from the LAST flat JSON object in the text that has a numeric "bid"."""
    if not text:
        return None, None
    for chunk in reversed(re.findall(r"\{[^{}]*\}", text, re.S)):
        try:
            obj = json.loads(chunk)
            bid = float(obj["bid"])
        except (ValueError, KeyError, TypeError, json.JSONDecodeError):
            continue
        if bid != bid or bid < 0:  # NaN or negative
            continue
        say = obj.get("say")
        return bid, (str(say)[:200] if say else None)
    return None, None


class LLMBidder:
    def __init__(self, name, model, api_key=None, timeout=19):
        self.name = name
        self.model = model
        self.api_key = api_key or os.environ.get("ORBIO_API_KEY")
        self.timeout = timeout
        self.history = []  # (role, content) kept short
        self.cost = 0.0

    def _call(self, messages, max_tokens=3000):
        # Policy: every seat runs at the LOWEST reasoning setting its provider offers.
        body = {"model": self.model, "messages": messages, "max_tokens": max_tokens,
                "temperature": 0.7, "reasoning": MIN_REASONING.get(self.model, {"enabled": False})}
        req = urllib.request.Request(
            ORBIO_URL, data=json.dumps(body).encode(),
            headers={"Authorization": "Bearer " + self.api_key,
                     "Content-Type": "application/json", "User-Agent": "outbid/0.1"})
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=self.timeout).read())
            self.cost += float((r.get("usage") or {}).get("cost") or 0)
            return ((r.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
        except Exception:  # noqa: BLE001 - any client failure is an invalid bid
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
        if bid is None:  # one retry for every seat, same policy as ClaudeCodeBidder
            msgs.append({"role": "user", "content": "Reply with ONLY the JSON object, nothing else."})
            raw = self._call(msgs)
            bid, say = parse_bid(raw)
        self.history += [("user", user), ("assistant", raw or "{}")]
        return {"bid": bid, "say": say, "raw": raw[:500], "valid": bid is not None}


class ClaudeCodeBidder:
    """Claude seat through the local Claude Code login (`claude -p`), not a paid API.

    `cost` stays 0 (no money is spent); `quota_cost` records Claude Code's
    notional total_cost_usd, which counts against the subscription quota.
    """

    def __init__(self, name, model="claude-fable-5-2", effort="low", timeout=19):
        self.name, self.model, self.effort, self.timeout = name, model, effort, timeout
        self.history = []
        self.cost = 0.0
        self.quota_cost = 0.0
        self.cwd = os.path.join(os.environ.get("TMPDIR", "/tmp"), "outbid-claude")
        os.makedirs(self.cwd, exist_ok=True)

    def decide(self, obs):
        import subprocess
        system = RULES.format(name=self.name, tick=obs["tick_s"], swap=obs["swap_s"],
                              wallet=obs["wallet_start"], floor=obs["floor"], tick_cost=obs["tick_s"] / 3600.0,
                              max_bid=obs["max_bid"], say_field=_say_field(obs["chat"]))
        user = json.dumps({k: obs[k] for k in obs if k not in ("wallet_start", "floor", "max_bid", "swap_s", "tick_s", "chat")})
        past = "".join(f"\nEarlier observation: {u}\nYour reply: {r}" for u, r in self.history[-3:])
        prompt = (past + "\nCurrent observation: " + user + "\nReply with ONLY the JSON object.").strip()
        # Minimal env: no project or make.fun secrets, and no ANTHROPIC_API_KEY, so it always uses the Max login.
        env = {k: os.environ[k] for k in ("HOME", "PATH", "USER", "LANG", "TMPDIR", "XDG_CONFIG_HOME") if k in os.environ}
        env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
        cmd = ["claude", "-p", prompt, "--system-prompt", system, "--model", self.model, "--effort", self.effort,
               "--tools", "", "--max-turns", "1", "--output-format", "json", "--no-session-persistence"]
        def run(c):
            try:
                p = subprocess.run(c, capture_output=True, text=True, timeout=self.timeout, cwd=self.cwd,
                                   env=env, stdin=subprocess.DEVNULL)
                d = json.loads(p.stdout)
                self.quota_cost += float(d.get("total_cost_usd") or 0)
                return d.get("result") or ""
            except Exception:  # noqa: BLE001 - timeouts, quota errors, bad JSON: invalid bid
                return ""
        raw = run(cmd)
        bid, say = parse_bid(raw)
        if bid is None:  # one retry, same policy as LLMBidder
            cmd[2] = prompt + "\nReply with ONLY the JSON object, nothing else."
            raw = run(cmd)
            bid, say = parse_bid(raw)
        self.history.append((user, raw or "{}"))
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
