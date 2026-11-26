## 1. Kill list

- **"Type a sentence, walk around a world"** — Vast's own card; 10+ people will ship worse copies of WorldGen demos. You can't beat the example the sponsor already showed.
- **45-second AI film / fake movie trailer** — zero eval, purely taste-judged, and every film-school hobbyist enters these. Craft bar is brutal.
- **Full-duplex voice assistant** — latency debugging on rented GPU + mic streaming in a 30s video reads as "demo of existing libs," not difficulty. Judges will ask "what did *you* build?"
- **Multi-agent chat teams "watching them work"** — crowded, unverifiable, and screenshots of agents talking prove nothing.
- **Generic LoRA fine-tune with vibes** ("it feels better!") — no eval = no functionality score. This is the most common losing entry.

## 2. Your pitch

**Title: ONDEL-AGENT — an AI that buys its own GPU on Vast, trains itself, proves it, and returns the receipt.**

One agent, given one command ("make a model that translates Indonesian↔Javanese better than Qwen3-8B base, under $30"), that: queries the Vast marketplace API, selects an instance by price/VRAM, provisions it, builds a Javanese training set (OSCAR/SEACrowd/ID-village data), LoRA-fine-tunes Qwen3-8B, runs a fixed 300-pair held-out eval against base, then self-destructs the instance and publishes a cost receipt + scoreboard to a repo.

- **Why it's hard:** this is literally Vast's stated mission — "agents autonomously design, procure, and optimize their own compute" — demonstrated end-to-end with real money, real failure handling (SSH retries, spot interruptions, budget guardrails), and a measurable result. Nobody else will attempt the procurement loop.
- **Wow shot (video):** terminal timelapse — agent logs "scanning 4,100 offers… renting RTX 4090 @ $0.34/h… training… base BLEU 12.4 → tuned 21.7… instance destroyed. Total spend: $8.12." Split-screen with the live Vast console showing the instance appear and die.
- **Reused vs built:** reused — Qwen3, Unsloth/Axolotl, SEACrowd data, sacreBLEU. Built — the procurement-orchestration agent (budgeting, instance selection heuristics, retry/kill logic), the eval harness, the receipt/report generator.
- **Evidence:** pinned repo with full agent logs, eval JSONs (base vs tuned, same prompts), Vast billing screenshot matching the receipt. Hard numbers, no vibes.
- **GPU plan:** 2× RTX 4090 runs (~6h + 4h buffer) ≈ $6; one H100 "does scale help?" run 2h ≈ $4. Total < $20.

## 3. Feasibility

- **Day 1:** Vast CLI/API automation: search→create→SSH→run nvidia-smi→destroy, from the VPS, fully scripted. Then Unsloth Qwen3-8B LoRA smoke run (500 steps).
- **Day 2:** Javanese dataset build + frozen eval set; agent orchestration loop with budget cap and retry logic; first full autonomous run.
- **Day 3:** Second full run end-to-end untouched (this is the video take); eval both models; write the repo/README.
- **Day 3.5:** Record 45s video, post on X, submit.
- **Kill test (first 3 hours):** can the VPS script rent an instance and get `nvidia-smi` output back via API, then destroy it? If Vast's API/SSH automation fights you past hour 3, drop the agent layer and go to fallback.

## 4. Fallback

**"Jawa-Bench"**: skip procurement, manually rent one 4090, ship the fine-tune + eval + receipts alone (~$8). It's Vast's own "beat the base model with an eval" card, executed with an underrepresented language — still a top-10 entry, and every day-1 artifact (data, harness, training script) transfers directly.

## 5. Edge

Double edge, both cheap: (1) **Indonesian/Javanese data** — originality judges can't get from English fine-tunes, and it signals "built from somewhere real"; (2) **the agent-buys-compute loop is Vast's own brand thesis** — judges at Vast will see their marketing tagline actually working in a submission. That's the entry they put on the homepage.