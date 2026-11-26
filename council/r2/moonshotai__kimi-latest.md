# Round 2: Panel Consensus

## 1. Ranking

1. **Claude ("Lab Rp100.000")** — probe-then-commit policy + baseline-policy comparison is the only version with real scientific evidence; weakest point: 30 GPU-hours is a lot of unattended-run risk in 3.5 days.
2. **Kimi (ONDEL-AGENT)** — sharpest video concept ("returns the receipt") but single-run, no policy comparison, so "agent" vs "script" is unproven.
3. **DeepSeek (GPU Sewa / pantun)** — validator is genuinely original, but pantun quality is taste-judged and harder for judges to verify than translation chrF.
4. **Gemini (Auto Lab-Rat)** — most ambitious; WebRTC duplex + scraping + training in 3.5 days solo is 3 failure modes stacked; the kill test exists precisely because this probably dies.
5. **GPT (Siaran)** — best engineering rigor and eval design, but ignores Vast's brand thesis entirely; a captioning tool could run on any GPU, giving judges no reason to crown it at *this* showcase.

## 2. Attack the frontrunner

**Strongest objection:** "Your agent is just a for-loop around the Vast CLI. Where's the intelligence? A cron job could rent a 4090." If the decision policy is shallow, ambition scores collapse and it's just another LoRA entry.

**Fix:** The agent must make at least one *visible, consequential, non-obvious* decision that a fixed script gets wrong — and prove it with the baseline-policy comparison. Concrete: the 5-minute throughput probe that rejects a cheap-but-broken host, and the cost-aware stop rule. Show one line in the video where the agent kills an instance and says why. That's the difference between "script" and "agent."

## 3. FINAL design

**Title: Lab Rp100.000 — an agent that buys its own GPU, beats the base model, and returns the receipt.**

**Pitch:** One command on a 2GB VPS → an agent shops the Vast marketplace, probes hosts, LoRA-fine-tunes a small model on Indonesian regional-language translation, evaluates against fixed baselines, survives a dead instance, and destroys everything with a rupiah ledger reconciled to Vast billing.

- **Task/data:** Indonesian↔Javanese translation, **NusaX** parallel corpus (real, public, peer-reviewed). Javanese only — not Sundanese/Minangkabau (cut).
- **Base model:** Qwen2.5-7B-Instruct + Unsloth LoRA.
- **Agent's 4 decisions:** (1) probe-then-commit host selection (5-min throughput test); (2) model/rank choice by predicted quality-per-rupiah; (3) checkpoint-off-box + re-rent on failure; (4) budget stop rule.
- **Eval table:** Rows = base model / tuned-by-agent / fixed-cheapest-4090 policy / fixed-H100 policy. Columns = chrF (held-out 300 pairs), $ spent, wall-clock, failures survived.
- **Video:**
  - **0–5s:** VPS terminal: one command typed, `budget: Rp100.000`.
  - **5–15s:** Timelapse — agent scans offers, rejects a cheap host ("0.4 GB/s disk, skip"), rents a 4090; split-screen Vast console shows instance appear.
  - **15–30s:** Loss curve beside ticking rupiah ledger; an instance dies mid-run, agent re-rents and resumes from checkpoint.
  - **30–45s:** Results table (chrF base 14→tuned 26, agent beats fixed-H100 policy on $/chrF), one Javanese sentence base-vs-tuned, "instance destroyed — spent Rp63.200" beside the billing screenshot.
- **Scope cuts:** one language pair, one base model, closed-model API brain (stated plainly), cached dashboard for the video, no live demo for judges (repo + eval JSONs instead).

## 4. Kill test (first 3 hours)

Script (no agent): search → create → 10-min LoRA on Qwen2.5-0.5B → metrics pushed off-box → destroy, **3 consecutive runs**. **Pass:** ≥2/3 complete untouched AND chrF lifts ≥5 points (task has headroom). **Fail:** drop procurement; ship Kimi's fallback — hand-driven NusaX fine-tune + eval + Gradio Space (~$8), same data and harness.

## 5. Vote

I vote for: **Lab Rp100.000**. Could I live with GPT's Siaran if outvoted? **No** — it's a fine project for a generic hackathon, but at a Vast-judged showcase the agent that runs Vast's own tagline with receipts is the homepage entry; Siaran concedes that advantage for nothing.