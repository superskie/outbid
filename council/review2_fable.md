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

# Chosen design (5/5 panel vote after a web prior-art check)
## Project idea (council round 6 consensus, 2026-11-26)
5/5 panel voted "Scribble Walkers: draw it, it walks": the user draws any blob in the browser; ONE frozen,
morphology-agnostic neural controller (GNN, ~2M params, per-spring actuation) trained once on Vast on ~50k
procedural soft bodies makes it walk zero-shot the moment the pen lifts. Demo runs in the browser, no GPU at demo time.
- Novelty claim (survived web prior-art check): first public browser demo where a single frozen controller locomotes
  user-drawn soft bodies with zero per-creature optimisation. Closest prior art: itch.io Emergent Evolver, Creature Lab,
  Draw Me a River, Terrarium (all per-creature evolution); Strgar & Kriegman ICLR 2026 morphological pretraining,
  MetaMorph (research, no drawing/browser demo). Video must show the contrast: "0 s training vs per-creature evolver".
- Hardest parts: batched differentiable mass-spring physics in PyTorch (4k bodies) with stable contact gradients
  (truncated BPTT + clipping, ES or PPO as escape hatch); doodle -> mesh/springs/muscles auto-rig; zero-shot transfer to
  human scribbles; step-identical JS port of the sim + ONNX controller at 60 fps.
- Eval rows: passive, open-loop sine (floor), ours at 500/5k/50k training bodies, per-body optimised (ceiling).
  Columns: % travelling >=3 body-lengths in 10 s on 500 held-out procedural bodies, same on 100 human doodles
  (locked before tuning), mean body-lengths/s, % unstable, JS-vs-PyTorch divergence, draw-to-first-step latency. Failure gallery.
- GPU: RTX 3090, ~10-12 h, ~$3-4, ceiling $7.
- Kill test (1 GPU-hour, 2k bodies): >=60% of 200 held-out bodies travel >=2 body-lengths in 10 s, mean distance >=1.5x sine,
  8/10 own scribbles locomote, JS within 1% of PyTorch. Gradient fail -> ES rerun (+1 h); still fail -> Clockwork
  (variable-N learned pendulum + Lyapunov-time eval, reuses sim/GNN/browser runtime).
- Rejected with prior art: Nomad (SkyPilot managed jobs, vast-ai/skypilot fork), SVG-Zero (StarVector RLRF), LinkageLab (LInK),
  tiny weather (FourCastMini), NCA repair, video clean-plate, die-cut stickers, adversarial patch, Find the Moth (Reynolds 2023).
- Transcripts council/r1-r6, r5_priorart.json. Council spend so far: Orbio ~$0.6, Claude Code ~$6.


# Prior-art web check (real search results) by the lead agent (real search results, Nov 26 2026)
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


# Lead agent notes
- Biggest risks per lead agent: differentiable contact physics instability; zero-shot transfer to human scribbles; one builder writing sim + controller + JS port in ~3 days; the "drawn creature walks" visual already exists in itch.io games, so the video must make the zero-shot contrast obvious.
- Plan: CPU prototype of the sim + procedural body generator + sine baseline on the VPS before the Vast key exists, then a 1 GPU-hour kill test.

# Your task
You are the senior reviewer. Be blunt, max ~650 words, sections:
1. **Verdict**: go / go with changes / no-go, in 2 lines. Include your honest probability that this places top 3.
2. **What the plan gets wrong or misses** (ranked, concrete; physics, learning method, eval, demo, prior art).
3. **Your changes** with numbers: sim formulation (explicit vs semi-implicit, dt, contact model), training method (BPTT vs ES vs PPO, which first and why), controller inputs/outputs, procedural body distribution, what to cut.
4. **Hour-by-hour first 8 hours** starting now (CPU only for the first part, then GPU).
5. **One thing that would make a judge pick this for 1st place** that is not in the plan yet.
