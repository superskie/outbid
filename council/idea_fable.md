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

# Ideas already explored and rejected (with reasons)
- Crypto (banned). Local-language fine-tunes (user wants global appeal).
- Nomad / self-healing training that hops Vast GPUs (prior art: SkyPilot managed jobs, Vast maintains a SkyPilot fork, Megatron bitwise determinism).
- RL code/shader generation (ShaderForge by olaph already posted #BuiltOnVast). Vast example cards (text-to-3D world, photo-to-3D, film/trailer, interruptible voice, models battling in a game, music on your own sound) are crowded.
- Prior-art check of round 5 pitches (Nov 26 2026) by the lead agent (real search results, Nov 26 2026)
- Ghost Patch: adversarial patches on detectors are a large research area (DPatch, Object Hider, PatchZero, ART toolbox), and there are papers on adversarial examples for open-vocabulary detectors. Also reads as surveillance evasion. HIGH prior art + reputational risk.
- Living Paint: many public interactive "erase it and watch it regrow" NCA demos (neuralca.org simulator, Emergent Mind, Antigma, devpost MORPHOS), plus NCA image-restoration papers (Latent NCA 2024). HIGH.
- SVG-Zero: StarVector "RLRF: Rendering-Aware RL for Vector Graphics" (NeurIPS 2025) does exactly GRPO + render reward on Qwen2.5-VL; also Reason-SVG, RULER. DEAD.
- LinkageLab: LInK (MIT, github ahnobari/LInK), GenMech (NeurIPS 2025 creative AI), a public "four-bar linkage from hand-drawn coupler curves" repo, pylinkage. HIGH.
- Clockwork: graph neural ODE / Lagrangian NN papers on multi-link pendulums (GNODE, LNN/HNN, MBDS dataset, a FiLM LNN double-pendulum repo). No public browser demo of a variable-N learned pendulum with Lyapunov-time eval found. MEDIUM (research exists, the demo + eval packaging seems open). Visual: pendulums are familiar.
- $8 Weather: FourCastMini tutorial on a 4 GB GPU, "Building My Own Tiny AI Weather Model" blog, Graphcast-Simplified repo, NVIDIA PhysicsNeMo recipes. HIGH. ERA5 download is also heavy for a 2 GB VPS.
- One Fix, 120 Frames: video-object-remover (SAM2 + ProPainter), ComfyUI clean-plate workflows, ProPainter HF demo with SAM 2.1, HomoGen CVPR 2025. HIGH.
- Same Mold: diecut-studio repo, many AI die-cut sticker products, Shape-Guided Diffusion (2022). HIGH.
- Scribble Walkers: browser games "Emergent Evolver", "Creature Lab", "Draw Me a River" (itch.io) let you draw a creature and evolve/learn a gait PER creature live; Terrarium (soft-body neuroevolution in browser); research: Strgar & Kriegman ICLR 2026 "Accelerated co-design through morphological pretraining" (universal controller, differentiable sim), MetaMorph, Universal Morphology Control. No public draw-and-it-walks-instantly ZERO-SHOT soft-body controller demo found. MEDIUM: the "draw a creature, it learns to walk" visual is already done in games; the zero-shot universal controller in the browser is the open gap.
- Find the Moth: Craig Reynolds "Coevolution of Camouflage" (ALIFE 2023, arXiv 2304.11793) already co-evolves prey textures against neural-net predators; many camouflage find-it games. MEDIUM-HIGH.


- Current fallback candidate: "Scribble Walkers" (draw a doodle, one frozen GNN controller makes the soft body walk zero-shot in the browser; trained on Quick, Draw!). A senior reviewer estimated only ~25% top-3 and ~8% 1st, because it stacks research-grade risks (differentiable contact physics, zero-shot transfer, JS port) for one builder in 3 days, and Meta Animated Drawings + itch.io draw-a-creature games make the visual feel familiar.

# Your task
You have WebSearch and WebFetch. USE THEM: before recommending anything, search for prior art and for #BuiltOnVast / Vast showcase entries already posted (X, Reddit r/vastai, GitHub). Spend effort on finding a project with a HIGHER chance of 1st place than Scribble Walkers.

Output (max ~800 words, in English):
1. **What wins this contest**: 3-4 bullets on what these judges most likely reward, based on the rules and what you find already posted.
2. **Top pick**: title; one sentence; the 10-second muted clip; why it is hard; precise novelty claim plus the prior-art searches you ran and what they returned (name links); evidence/eval a judge can verify; GPU plan under $10; 3-day plan; 3-hour kill test with pass/fail numbers; honest probability of top 3 and of 1st.
3. **Runner-up**: same fields, shorter.
4. **Head-to-head**: top pick vs runner-up vs Scribble Walkers on the 4 judging criteria + feasibility (1-10 each), and your final call.
