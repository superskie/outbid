You sit on a 5-member AI design panel (GPT, Gemini, Kimi, DeepSeek, Claude) helping one solo builder pick the project most likely to WIN 1st place in a contest. Be blunt and concrete. No hedging, no generic lists.

# Contest: Vast.ai Fall 2026 Showcase
- Build something NEW (started on/after Nov 4, 2026) on a rented Vast.ai GPU. Model, app, agent, game, film, tool: anything.
- Must use at least 1 GPU-hour on the builder's Vast account (idle time does not count; more usage does not help scoring).
- DISQUALIFIED categories: mining, ANYTHING CRYPTO, adult content.
- Submission = a public post on X with @vast_ai and #BuiltOnVast: screenshots or short video showing it working, what it does, what was built vs reused, demo or repo link.
- Judging (judges pick all 3 prizes): ambition and difficulty, functionality, originality, craft and sharing. "Show what was hard, how you got it working, what makes your approach interesting. Give people enough evidence to understand the result and its limits." A useful write-up or repo helps.
- Prizes: $1,000 / $500 / $200 cash + $100 credits each.
- Vast's own example cards: world model (type a sentence, walk around inside it), full-duplex interruptible voice assistant, fine-tune a narrow skill and beat the base model with an eval, a watchable multi-agent team, open models battling inside a game, photos to 3D scene, music model trained on your own sound, trailer for a movie that does not exist. Their "already built" examples: a 45-second film from open models ($44), a 31B LoRA fine-tune ($11), a Turkish TTS model (<10 h training).
- Vast brands itself as "the infrastructure layer where AI agents autonomously design, procure, and optimize their own compute".
- First showcase they have run; ~113K views on the announcement, so expect dozens to low hundreds of entries, many of them the example cards above.

# Builder constraints
- Solo builder, builds with AI coding agents (Claude Code) on a small VPS (2 GB RAM, no GPU) that drives the Vast CLI/API. Background in web apps.
- Time left: about 3 days to the deadline Sun Nov 29 23:59 PT. Includes building, GPU runs, demo video and write-up.
- HARD GPU BUDGET: about $10 total on Vast (RTX 3090/4090 ~ $0.25-0.4/h; no H100 marathons). At least 1 GPU-hour must be used anyway.
- The project must appeal GLOBALLY: no country-specific or local-language angle (no Indonesian, Javanese, etc.).
- Posts from a small X account, so the work itself must carry the post.

# Chosen design (5/5 panel vote)
## Project idea (council round 4 consensus, 2026-11-26)
User wants a GLOBAL idea (no Indonesian/local-language angle) and a ~$10 total Vast budget.
5/5 panel voted "Nomad: a model with no home" (replaces Lab Rp100.000):
one command sets a $6 budget and a deadline; a rule-based policy (no LLM) shops Vast offers, trains a small
image generator (~20-35M param UNet, flow matching, 64 px) FROM NOISE on the cheapest GPUs, survives on-camera
`vastai destroy` kills by resuming from hash-verified off-box checkpoints on a new host, and returns a receipt
reconciled to Vast billing. Demo link = single-HTML globe replay driven by the real run JSONL.
- Hardest parts: exact resume across GPUs (model, EMA, optimizer, RNG, data order, AMP); probe-then-commit on
  measured it/s, $/1k steps, upload Mbps; unattended recovery from kills and no-boot hosts; ledger vs billing.
- Eval rows: Nomad (3 kills), uninterrupted single-host control at equal steps, one row per hop.
  Columns: steps, FID, KID, spend, wall-clock, hosts rented/failed, dead time per kill, seam loss delta, ledger minus billing.
- Video 45 s: open on final grid + globe ("trained from noise, $6, killed 3 times"); probes rejected with numbers,
  static to blobs; destroy on camera, arc to new host, hash match, same step resumes; FID curve, control row, receipt.
- Dataset: OPEN. AFHQ-cats is CC BY-NC (publish code/logs, not weights) - prefer a permissive set; verify licence.
- Kill test (one 3090, 45 GPU-min + 3 scripted kill/resume cycles). Pass all: >=12/16 fixed-seed samples recognizable,
  median kill-to-first-step <=6 min, post-resume loss within 5% of pre-kill mean, ckpt upload <=60 s, >=2/3 zero-touch.
  Quality fails -> smaller dataset or SD1.5 LoRA payload. Lifecycle fails -> Neural Diorama (0.5B text -> 3D scene JSON, <$2).
- Budget ~$6.50, ceiling $8. Transcripts: council/r1-r4 + r*_fable.json. Council spend so far: Orbio ~$0.27, Claude Code ~$2.4.
- Dropped: crypto parser (rules ban crypto), Lab Rp100.000 (local angle, weak visuals), 3D world/photo-to-3D (Vast example cards, crowded).


# Lead agent's opinion (to be reviewed)
Agrees with Nomad, with 3 changes:
1. Dataset: Smithsonian butterflies (~1k images, believed CC0, unverified) instead of AFHQ-cats, to converge faster within budget.
2. Kill-to-first-step <=6 min may fail: Vast hosts can take 5-15 min to pull a Docker image. Mitigation: a standard PyTorch image likely cached on hosts, tiny code/ckpt; if still slow, report the real number honestly.
3. Build the globe last (one HTML reading JSONL); days 1-2 focus on trainer, kill, resume. Fall back to a simple map if time is short.
Biggest risk per lead agent: time (about 3 days; the Vast API key does not exist yet, so only CPU tests are possible until the user creates the account).

# Your task
You are the senior reviewer. Be blunt, max ~600 words, sections:
1. **Verdict**: go / go with changes / no-go, in 2 lines.
2. **What the lead agent got wrong or missed** (ranked, concrete).
3. **Your changes** to the plan (dataset, model size, steps, checkpoint storage location given a 2 GB RAM VPS in Singapore, image choice, kill timing) with numbers.
4. **Hour-by-hour first 6 hours** after the API key exists.
5. **One thing that would make a judge pick this for 1st place** that is not in the plan yet.
