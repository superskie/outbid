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

# Known entries / current candidate
- Competitor already posted (ShaderForge by olaph): RL-trained Qwen2.5-Coder 1.5B to write GLSL shaders with a render-similarity reward; 0% -> 36.7% on unseen shader families, honestly reported 4.7% under a stricter compiler (reward hacking). Do not pitch RL-for-code-generation clones.
- Our current candidate (5/5 panel vote last round): "Lab $6 / Pull the Plug": an agent given a budget and a deadline shops Vast offers, probes hosts, fine-tunes a small model, survives a deliberately killed instance by resuming from an off-box checkpoint, evaluates, destroys everything, returns a receipt reconciled with Vast billing. Strength: it is literally Vast's tagline. Weakness: the visuals are terminals, logs and tables; weak scroll-stopping power; the fine-tune task inside it was a local-language translation that is now banned.

# Task (round 3), max ~600 words, use exactly these sections
1. **Verdict on the current candidate**: keep, change, or replace, in 2-3 lines. If keep, name a GLOBAL fine-tune task for the agent that judges can verify by eye in a video.
2. **New pitch**: ONE project that beats the candidate on visual wow AND still scores high on ambition, functionality, originality, craft. Title; one sentence; why it is hard; the 45-second video shot by shot (0-5, 5-15, 15-30, 30-45 s); reused vs built; the eval/evidence; GPU plan with $ cost under $10.
3. **Feasibility**: 3-day plan and the biggest risk with a 3-hour kill test (pass/fail numbers).
4. **Head-to-head**: score your pitch and the current candidate 1-10 on each of the 4 judging criteria plus "scroll-stopping on X", and say which you would submit.
