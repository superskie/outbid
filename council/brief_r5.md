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

# Already rejected (do not re-pitch, do not pitch close variants)
- Crypto anything (banned by rules).
- Local-language fine-tunes (user wants global appeal).
- Agent that procures Vast compute and survives killed instances / bit-exact resume ("Nomad", "Lab $6"): prior art is SkyPilot managed jobs (Vast even maintains a SkyPilot fork), Megatron bitwise determinism, Modal/SageMaker spot recovery.
- RL for code/shader generation (ShaderForge by olaph, already posted with #BuiltOnVast).
- Text-to-walkable-3D, photo-to-3D/splats, AI trailer/film, interruptible voice assistant, open models battling in a game, music model on your own sound: all on Vast's own example card list, so crowded.
- Text -> 3D scene JSON with a small model (too close to ShaderForge, looks like a toy).

# Task (round 5), max ~650 words
Pitch exactly TWO projects. They must be: globally appealing; visually obvious in a muted 10-second clip on X; genuinely hard (judges value ambition and difficulty); doable solo with AI coding tools in 3 days on <$10 of RTX 3090/4090 time; NOT already a well-known open-source project or product.
For EACH pitch use these fields:
- **Title** and one sentence.
- **The 10-second muted clip** that makes people stop scrolling.
- **Why it is hard** (what the builder actually builds, not wraps).
- **Closest prior art you know of** (name real projects/papers/products) and the precise difference. If you are unsure whether it exists, say so; the lead agent will web-check every pitch before the vote.
- **Search queries** (3) the lead agent should run to check for prior art.
- **Evidence/eval** a judge can verify.
- **GPU plan** with $ cost.
- **3-hour kill test** with pass/fail numbers.
