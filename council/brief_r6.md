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

# Round 5 pitches from all 5 panelists

## Panelist GPT

## 1. **One Fix, 120 Frames**
Paint out an unwanted object in one frame, then propagate the *same repaired pixels* through camera motion and foreground occlusion without repainting every frame.

- **The 10-second muted clip:** A handheld shot tracks past a wall with a sticker on it. One brush stroke removes it. A person crosses in front of the repair, and the clean wall reappears behind them. A zoomed split-screen shows frame-by-frame inpainting flickering while the propagated repair stays put. Freeze on the repaired patch with **“1 edit → 120 frames.”**
- **Why it is hard:** Build a compositor that plants an inpainted patch in a planar surface, estimates its motion using features *outside* the edit, and uses a tracked foreground mask to decide which pixels belong in front. Handle bad tracks by flagging the frame instead of smearing the edit. Scope it to one planar patch, one occluder, and short shots. Reuse OpenCV, SAM 2, and an inpainting model.
- **Closest prior art you know of:** After Effects Content-Aware Fill supports reference frames; Mocha Pro Remove supports planar tracking and clean plates; ProPainter does video inpainting. This is **not** a new removal capability. The distinction is an inspectable, open workflow that locks a single generated repair to the surface and shows exactly where tracking or occlusion breaks. I don’t know of an open project packaging that exact workflow.
- **Search queries:** `open source planar clean plate video removal SAM2`; `single reference frame inpaint homography occlusion compositor`; `Mocha Remove open source alternative clean plate`.
- **Evidence/eval:** Release a real handheld shot plus a synthetic shot with known clean pixels and occlusion masks. Compare against per-frame inpainting and propagation without occlusion handling. Report visible-patch temporal error after alignment and the percentage of foreground pixels overwritten. Publish the worst frame.
- **GPU plan:** 4 active hours for mask inference, inpainting, and baseline runs; cap rental at 8 hours × $0.40 = **$3.20**.
- **3-hour kill test:** On a 60-frame wall shot with a hand crossing, pass only if the patch aligns within **3 px on ≥90% of visible frames** at 720p and **<5% of labeled hand pixels** are overwritten on five crossing frames. Otherwise kill it.

## 2. **Same Mold**
Turn a hand-drawn silhouette into a sheet of illustrated variants whose printed cut lines all match the original.

- **The 10-second muted clip:** Draw a lopsided dinosaur with a hole through its belly. Snap to six versions—porcelain, orange peel, embroidered denim—then stack them under a flashing cyan cut line. The hole and outline never move. Finish by lifting one printed cutout off the sheet.
- **Why it is hard:** Clipping guarantees the silhouette; it does **not** make the artwork look designed for it. Build an oversampled vector-to-mask pipeline, derive contour and interior guides, then generate candidates and reject ones whose visible object ends early or whose interior holes read as filled. Export SVG cut paths and printable sheets. Reuse SDXL and ControlNet; build the candidate scoring and print pipeline.
- **Closest prior art you know of:** ControlNet and Adobe Firefly Structure Reference guide composition; Recraft generates stickers and vector art; Cricut Design Space handles Print Then Cut. The difference is that the **user’s original path** stays authoritative across every variant, while candidates are filtered for whether their artwork actually reads as occupying that shape. Exact clipping alone is not novel; I don’t know whether a product already combines all three steps.
- **Search queries:** `AI sticker generate artwork inside custom SVG cut path`; `ControlNet exact silhouette object mask candidate ranking`; `generative print then cut same dieline design variants`.
- **Evidence/eval:** Publish six paths with holes, thin limbs, and concavities. Verify exported SVG path equality and raster alpha IoU ≥0.995. Blind-rate **artwork fit before clipping** against unranked ControlNet outputs, so the evaluation doesn’t award points for the easy part.
- **GPU plan:** 6 active hours for candidate sweeps and comparisons; cap rental at 10 hours × $0.40 = **$4.00**.
- **3-hour kill test:** Generate eight candidates each for three difficult shapes. Pass only if the automatic top two both read as filling the intended shape before clipping on **at least two of three shapes**, with no missing limb or visually filled hole. Otherwise kill it.

## Panelist Gemini

### Pitch 1:SVG-Zero
**Title:** SVG-Zero — A 3B vision-language model trained via pure visual-pixel GRPO to decompile raster images into clean, editable SVG code.
- **The 10-second muted clip:** Split screen. Left: a raster PNG logo/icon. Right: live browser canvas. Base Qwen2.5-VL-3B outputs broken, overlapping geometric garbage. Switch toggle to `SVG-Zero-3B`: shapes snap cleanly into place, Bezier curves align, and a cursor drags individual vector nodes in Figma to prove it is clean, semantic vector code, not pixel-tracing confetti.
- **Why it is hard:** VLM text-token cross-entropy fails at spatial coordinates. You build a custom visual-feedback RL pipeline (GRPO) with zero ground-truth SVG labels: the model generates SVG XML, a headless GPU/CPU rasterizer (`resvg`) renders it to PNG, and a composite reward scores pixel MSE, perceptual LPIPS, and a harsh token-length penalty (forcing compact `<path>` primitives instead of thousands of polygons). Keeping XML syntax valid while exploring coordinate space without reward-hacking (e.g., drawing giant background rectangles) is genuinely difficult engineering.
- **Closest prior art you know of:** StarVector (Rodriguez et al., SFT + RL on massive SVG datasets), VTracer / LIVE (iterative optimization/tracing, not feed-forward neural code synthesis), OmniSVG. Unsure if an open repo already does label-free pure-pixel GRPO on Qwen2.5-VL specifically for compact SVG synthesis. Precise difference: zero ground-truth SVG training data—trained purely from raw raster targets via render-in-the-loop RL.
- **Search queries:**
  1. `"GRPO" SVG generation rasterize reward VLM`
  2. `"StarVector" OR "OmniSVG" reinforcement learning pixel loss`
  3. `image to SVG VLM fine-tune "resvg" OR "cairosvg" RL`
- **Evidence/eval:** Public repo + HuggingFace weights + benchmark table on 200 held-out icons/diagrams (Emoji + SimpleIcons) comparing Base Qwen2.5-VL-3B, GPT-4o, VTracer, and SVG-Zero on: (1) Pixel SSIM/LPIPS↑, (2) SVG token count↓ (editability), and (3) valid XML compile rate%.
- **GPU plan:** 1× RTX 4090 ($0.38/h). 2h environment setup & baseline eval; 12h Unsloth/TRL vLLM-backed GRPO LoRA run on 2,500 raster icons (4 rollouts/prompt, `resvg` Rust renderer takes <2ms/image); 2h final eval & Gradio live demo hosting. Total: 16h = ~$6.10.
- **3-hour kill test:** Rent 1× 4090 ($1.15). Run 80 steps of GRPO on a tiny 50-icon subset (emojis/shapes). **Pass:** Valid XML rate stays >85% and mean pixel MSE drops ≥15% vs. step 0 without collapsing into single-color boxes. **Fail:** Model syntax collapses (<50% valid XML) or `resvg` rollouts bottleneck throughput below 1 step/45s.

---

### Pitch 2: CUDA-Kernel-Arena (Auto-Triton via Hardware-in-the-Loop RL)
*Wait—no, ShaderForge rejected RL for code/shader generation ("do not pitch close variants"). Pivoting completely away from code/XML/RL synthesis.*

### Pitch 2: Mech-Reverse (Differentiable 2D Mechanism Synthesis + Neural Warm-Start)
**Title:** LinkageLab — Draw any closed looping curve on a web canvas, and a neural-guided GPU physics optimizer invents a real, buildable 2D mechanical gear-and-rod linkage whose tip traces your exact path.
- **The 10-second muted clip:** User sketches a weird asymmetrical walking-foot curve (or cursive letter) on a dark grid. Instantly, 500 ghostly mechanical linkages swarm and mutate in parallel on GPU; within 2 seconds they converge into one crisp, brass-styled rigid bar mechanism spinning smoothly at 60 FPS, its pin tracing the exact drawn curve—followed by a 1-click "Export Laser-Cut DXF / 3D Print STL" preview.
- **Why it is hard:** Inverse kinematic synthesis of planar linkages (4-bar/6-bar Watt/Stephenson topologies) is notoriously non-convex, plagued by "branch/circuit defects" (mechanisms locking up mid-rotation) and chaotic gradients. You build: (1) a batched differentiable planar kinematics solver in PyTorch/Warp running 4,096 candidate topologies simultaneously on GPU, (2) a smooth singularity-barrier loss preventing gimbal/toggle lock, and (3) a lightweight conditional flow-matching / MLP surrogate trained on 2M GPU-simulated mechanisms on Vast to warm-start the optimizer in <150ms for live web interaction.
- **Closest prior art you know of:** *Links* (Bächer et al. / Disney Research "Computational Design of Mechanical Characters"), Lipson's *MotionGen*, and MIT's *LInK* dataset/papers ( Nobari et al., "LInK: Learning Joint Representations of Design and Performance Spaces" / GCP-Link). Precise difference: an open-source, interactive end-to-end neural warm-started GPU batch solver running live over WebSockets with instant CAD/STL export, built from scratch in <1,500 lines of PyTorch without relying on slow genetic algorithms.
- **Search queries:**
  1. `"LInK" planar linkage synthesis neural differentiable PyTorch github`
  2. `draw curve generate four-bar six-bar linkage neural GPU demo`
  3. `"MotionGen" OR "mechanical character" differentiable kinematics web app`
- **Evidence/eval:** Quantitative benchmark on 500 random target curves comparing Random-Init Adam vs. Genetic Algorithm vs. LinkageLab (Neural Warm-Start + Batched Adam) on Chamfer distance (mm error), Singularity-free lockup rate (%), and wall-clock time-to-converge (<0.5s on RTX 3090). Honest failure gallery showing sharp corners/self-intersections where 6-bar topology hits mathematical limits.
- **GPU plan:** 1× RTX 3090 ($0.28/h). 3h generating 5M forward-kinematic trajectories on GPU + training the warm-start neural network; 4h tuning the batched differentiable solver; 8h keeping the Vast instance live for recording demos + judge live testing. Total: 15h = ~$4.20.
- **3-hour kill test:** Write the pure-PyTorch batched 4-bar + 6-bar forward kinematics solver and optimize 1,024 random initializations against 5 test curves (teardrop, figure-8, kidney, D-walk, triangle). **Pass:** ≥4/5 curves converge to <2% normalized Chamfer error with zero mid-cycle lockup in <3 seconds on a 3090. **Fail:** Gradients NaN at dead-center toggle points or get trapped in broken non-rotatable branches >50% of the time.

## Panelist Kimi

# Pitch 1 — Clockwork: a learned physics engine for ANY N-link pendulum, live in your browser

**One sentence:** Train a small neural operator on Vast that simulates chaotic multi-link pendulums with arbitrary link counts/masses, then ship it as an interactive WebGPU page where anyone drags links and watches real-time chaos — with honest divergence curves vs. a real integrator.

**10-second muted clip:** Split screen, side by side. Left: ground-truth RK4 simulation of a 7-link pendulum flailing chaotically. Right: your model, running at 60fps in-browser. They track eerily for seconds, then visibly diverge (chaos!) — a small "Lyapunov time" counter shows exactly when prediction dies. User clicks "add link" → 8 links, no retraining. Motion + a hard number on screen. Scroll-stopping.

**Why it's hard:** Not a wrapper — you build the data generator (symplectic integrator), train a variable-topology model (per-link message-passing/GNN or DeepONet variant) to generalize across N=2..10 links and unseen mass ratios, then quantify long-horizon validity: energy drift, correlation time vs. estimated Lyapunov exponent, state error vs. lead time. Chaos makes naive next-frame models collapse in <1s; getting multi-second validity is the actual research-shaped problem.

**Prior art:** FNO (Li et al.), DeepONet, Hamiltonian/Lagrangian NNs (Greydanus, Cranmer), GNS (DeepMind), tons of "NN predicts double pendulum" YouTube toys. **Difference:** those are fixed-topology or offline; I know of no public artifact that is variable-N, browser-interactive, AND ships a rigorous validity-vs-Lyapunov-time eval. Unsure — needs checking.

**Search queries:** "variable topology pendulum neural operator", "learned simulator N-link pendulum generalization", "GNN chaotic pendulum long horizon prediction"

**Evidence/eval:** Repo + live demo. Table: valid-prediction-time (state err < 0.1 rad) vs. Lyapunov time across N, mass ratios, vs. naive MLP and vs. Greydanus-style HNN baseline. Held-out test trajectories published.

**GPU plan:** Generate 50k trajectories (CPU, free). Train ~4h on RTX 4090 ≈ $1.60. Sweeps/baselines +$1.50. **Total ≈ $3.**

**3-hour kill test:** Generate 2k triple-pendulum trajectories, train tiny MLP baseline 20 min on 3090. PASS if next-step R² > 0.99 and 2-second open-loop rollout stays bounded (err < 0.5 rad). FAIL → drop to fixed-N=3 with beautiful demo only.

---

# Pitch 2 — $8 Weather Model: a micro-GraphCast with a scoreboard it actually wins

**One sentence:** Train a pocket global weather forecaster (ERA5, low resolution, 5 pressure levels) on a single rented 4090, publish a spinning-earth interactive forecast viewer, and beat the persistence + climatology baselines on RMSE at 6–48h leads with a fully reproducible eval.

**10-second muted clip:** A rotating globe. Surface-temperature field animates forward 5 days in seconds. A toggle flips between YOUR MODEL / ACTUAL ERA5 / PERSISTENCE — persistence visibly smears and fails while yours tracks the real swirls. Overlay: "Trained for $7.40. RMSE −38% vs persistence @24h." Numbers + motion + globe = global appeal, zero language needed.

**Why it's hard:** You must wire the ERA5 pipeline (CDS API → Zarr → normalized tensors), implement a compact mesh/graph forecaster (~20M params, downscaled GraphCast-style or a spherical CNN/UNet), train stable multi-step rollouts (the hard part — single-step models blow up autoregressively), and build a defensible eval harness. Doing a credibly-cheap version of frontier work with honest limits is exactly what the judging rubric rewards.

**Prior art:** GraphCast, Pangu-Weather, FourCastNet, NeuralGCM; NVIDIA modulus reference training scripts exist. **Difference:** prior art is datacenter-scale; nobody has shipped the honest "floor" — the smallest $-budget global forecaster with a public RMSE-vs-lead-time scoreboard and a $ cost on the tin. If a "micro-GraphCast" repo exists, I don't know it — flag for checking; if found, pivot to a different variable/regional niche or kill.

**Search queries:** "micro GraphCast single GPU", "train weather model ERA5 single 4090", "minimal FourCastNet reproduction RMSE persistence baseline"

**Evidence/eval:** Public eval script: Z500/T2m RMSE and ACC vs. lead time (6h–5d) on held-out 2023 months, vs. persistence and climatology. Judges can rerun inference on CPU. Demo link with the globe viewer.

**GPU plan:** 1° ERA5, 2015–2022, 2 variables (~40GB download on the VPS). Train 4-step rollout curriculum: 12h on 4090 ≈ $4. Eval rollouts +$1. Buffer +$1. **Total ≈ $6.**

**3-hour kill test:** Download 2 years of 2.5° T2m, train a tiny UNet 1-step forecaster 45 min. PASS if 24h-lead RMSE beats persistence by >15%. FAIL → abandon (data pipeline was the risk, and now it's measured).

---

**Panel blurb:** Clockwork wins on originality (no known artifact); $8 Weather wins on ambition-per-dollar and meme-able headline ("$8 vs ECMWF, here's where it loses"). Both produce checkable numbers, not vibes — the rubric's core.

## Panelist DeepSeek

Vast RTX 3090/4090 training at 64x64/96x96, ~$1.80.
3-hour kill test: by hour 3, 64x64 face model must regrow a masked eye/nose with visible structure and LPIPS vs baseline lower than random; else fallback to texture NCA and reframe as "living material".

Need maybe maybe second pitch should not be too similar to "world model"? no.

Potential concern: NCA training for 3 days may not produce good semantic completion. Could say "if not, pivot" as kill test. That's acceptable.

Need maybe ensure word count max ~650. We can write around 600. Need maybe remove extra.

Let's count roughly. We can maybe include exactly two headings and fields. Need no generic lists. Could write in prose but with fields.

Need final answer only. Need maybe no "I think". Use direct.

Let's produce with bullet fields. Ensure no hedging.**Pitch 1: Ghost Patch**  
A printable/screen-displayed adversarial patch that makes a person semantically invisible or misclassified to open-vocabulary detectors.

- **10-second muted clip:** Split-screen webcam. Left: YOLO-World draws `person 0.94` on a normal person. Right: same person holds a patch on a tablet; boxes disappear or flip to `potted plant 0.87`. Text overlay: “same detector, same camera.”
- **Why it is hard:** You are not attacking a fixed COCO class. You optimize against text-conditioned YOLO-World/OWLv2, so the patch must survive changing prompts, viewpoint, webcam color, print/display artifacts, and lighting. You build the attack loop, augmentation pipeline, held-out angle/lighting eval, and live webcam harness. It is not a cosy notebook wrapper.
- **Closest prior art:** Brown et al. “Adversarial Patch”; Thys et al. “Fooling Automated Surveillance Cameras”; Xu et al. “Adversarial T-shirt”; YOLO-World/OWLv2. Difference: existing patches target fixed person detection; this targets open-vocabulary queries and shows semantic replacement, not just disappearance, with a live transfer test.
- **Search queries:**  
  1. `adversarial patch YOLO-World open-vocabulary detector`  
  2. `printable adversarial patch person detector webcam real-time github`  
  3. `targeted adversarial patch misclassification person to potted plant`
- **Evidence/eval:** Side-by-side detection video with logged confidence; average precision for “person” drops >80% with patch; target-class confidence >0.7 on held-out yaw/pitch/lighting; transfer to one detector not in the optimization ensemble; repo includes patch image and reproduce steps.
- **GPU plan:** Vast RTX 3090/4090, PyTorch container. 6–8 GPU-hours for patch optimization and evaluation. Cost ≈ $2.50.
- **3-hour kill test:** By hour 3, an on-screen patch must cut mean “person” confidence by >50% on 30 held-out webcam frames. If not, freeze to one fixed distance/angle and retune augmentation. If still failing, kill.

**Pitch 2: Living Paint**  
A neural cellular automaton that regenerates erased parts of a real portrait as a growing, living painting.

- **10-second muted clip:** A portrait on canvas. The user drags an eraser through an eye and cheek; a grid of cells flows and regrows the missing face in fast time-lapse. Text overlay: “erase. watch it heal.”
- **Why it is hard:** This is not texture synthesis. You train a growing neural cellular automaton to perform semantic image repair on real portraits. That requires a custom NCA architecture, differentiable CA simulation, VGG perceptual loss, masked reconstruction, style loss, and an interactive browser eraser. The builder builds the model, training loop, checkpoint export, and demo.
- **Closest prior art:** Mordvintsev et al. “Growing Neural Cellular Automata”; Niklasson et al. “Self-Organising Textures”; possible NCA-inpainting repos. Difference: prior NCAs grow from a seed or fill texture; this is interactive semantic repair on real images, compared directly against LaMa inpainting.
- **Search queries:**  
  1. `neural cellular automata image inpainting`  
  2. `growing neural cellular automata interactive repair`  
  3. `NCA semantic image reconstruction github`
- **Evidence/eval:** Side-by-side against LaMa on held-out face masks; report LPIPS/SSIM; show real-time eraser/regrowth in browser; release checkpoint and Colab-style reproduce notebook.
- **GPU plan:** Vast RTX 3090/4090. Train at 64×64 or 96×96 for 4–6 GPU-hours. Cost ≈ $1.80.
- **3-hour kill test:** By hour 3, 64×64 training must regrow a held-out masked eye/nose with visible structure and a lower LPIPS than random noise. If not, pivot to texture NCA and reframe as “living material,” not full semantic repair.

## Panelist Claude

# Pitch 1: Scribble Walkers
**One sentence:** Draw any blob in the browser and a single neural controller, which has never seen it, makes it walk the instant you lift your finger.

- **10-second clip:** A finger scribbles a lopsided three-legged blob. On release it twitches, staggers, then gallops off-screen. Cut to twelve ugly doodles racing.
- **Why it is hard:**
  - Own batched differentiable mass-spring physics in PyTorch (4k bodies in parallel), with a step-identical JS port.
  - Auto-rigging: doodle → triangulated mesh → springs and muscles.
  - One morphology-agnostic GNN/transformer controller (~2M params, per-spring actuation), trained by backprop through physics on ~50k procedural bodies.
  - It must generalise zero-shot to human scribbles and run at 60 fps via ONNX in the browser; the real fight is gradients exploding through ground contact over 1,000 steps.
- **Closest prior art:**
  - DiffTaichi mass-spring demo (Hu 2020): one controller per hand-built robot.
  - Keiwan's "Evolution" and Sodaconstructor: manual rigging, per-creature genetic algorithm.
  - MetaMorph (Gupta 2022): universal controller, but rigid MuJoCo bodies, no drawing, no browser.
  - Meta Animated Drawings: mocap retargeting, no physics or learning.
  - Evolution Gym: voxel benchmark.
  - I am unsure whether a draw → zero-shot learned gait demo exists; check.
- **Search queries:**
  1. `draw a creature neural network learns to walk browser demo`
  2. `universal controller zero-shot morphology soft body differentiable physics mass-spring`
  3. `doodle to walking creature AI`
- **Evidence/eval:**
  - 500 held-out procedural bodies plus 100 real human doodles: % travelling ≥3 body-lengths in 10 s.
  - Baselines: open-loop sine actuation (floor) and a per-body optimised controller (ceiling).
  - Generalisation curve at 500 / 5k / 50k training bodies.
  - PyTorch-vs-JS trajectory divergence.
  - The live demo link is the proof: judges draw their own.
- **GPU plan:** RTX 3090 at ~$0.25/h, three 2 h training runs plus 4 h of ablations and debugging, about **$3**.
- **3-hour kill test** (1 GPU-hour, 2k bodies), pass all:
  - ≥60% of 200 held-out bodies travel ≥2 body-lengths in 10 s.
  - Mean distance ≥1.5× the sine baseline.
  - JS positions within 1% of PyTorch after 600 steps.
  - 8/10 of my own scribbles locomote.
  - Fail → switch to Pitch 2.

# Pitch 2: Find the Moth
**One sentence:** A painter network and a predator network co-evolve until the painter's moths vanish on bark, stone and leaves, and anyone can play against it and get timed.

- **10-second clip:** A photo of bark with "There is a moth here. An AI painted it." A 5-second countdown, then the outline flashes. A time-lapse from generation 0 to 40 shows the moth going from obvious to invisible, ending on "humans: 1.1 s → 9.4 s".
- **Why it is hard:**
  - It is adversarial co-training from scratch: a generator paints a moth texture from a *different crop* of the environment, then the moth is pasted at a random position and rotation, so copying the background cannot work.
  - The predator localises it; you have to stop predator collapse, generator cycling and edge-artifact cheating.
  - Web game with reaction-time logging, so humans are the held-out predator.
- **Closest prior art:**
  - Craig Reynolds, "Coevolution of Camouflage" (ALIFE 2023): the same predator-prey idea, but it uses genetic-programming textures evolved per background set, with no feed-forward painter for unseen backgrounds, no public game and no human timing.
  - Bond & Kamil's digital moths (2002): real blue jays as predators.
  - Camouflaged-object-detection work (COD10K/SINet): detection only.
  - Adversarial camouflage patches: fool classifiers, not eyes.
  - I am unsure whether a playable neural version exists; check.
- **Search queries:**
  1. `coevolution of camouflage neural network generator predator game`
  2. `learned camouflage texture generator adversarial detector human search time`
  3. `find the hidden moth AI generated camouflage browser game`
- **Evidence/eval:**
  - Human median find-time per generation, from the live game.
  - Co-trained predator hit-rate.
  - Hit-rate of a *frozen, independently trained* detector, which proves it is not overfitting to one opponent.
  - Baselines: mean-colour moth and random-crop moth.
  - Unseen environments: train on CC0 ambientCG/Poly Haven textures, test on held-out materials.
- **GPU plan:** RTX 3090, two ~10M-param nets at 128 px, three 2.5 h runs plus independent-detector training, about **$3**.
- **3-hour kill test** (1 GPU-hour), pass all:
  - Co-trained predator ≥95% on generation 0 and ≤40% on the final generation.
  - Frozen independent detector drops ≥30 points.
  - My own median find-time ≥3× the mean-colour baseline over 30 trials.
  - No visible paste seams in 20/20 samples.
  - Fail → ship Pitch 1 only.

**My vote: Pitch 1.** A judge can draw something in ten seconds and watch it walk, the research claim (one controller, any body, zero-shot) is real, and it needs no GPU at demo time. Pitch 2 is the safer build, but Reynolds's paper is close prior art.

# Prior-art web check by the lead agent (real search results, Nov 26 2026)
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

# Task (round 6): reach consensus, max ~450 words, exactly these sections
1. **Survivors**: given the prior-art check, which pitches are still viable for 1st place (max 3), one line each.
2. **Winner design**: the single project the panel should build. Title; one sentence; the precise novelty claim that survives the prior-art list above (one sentence a judge could not refute with a link); the 10-second muted clip; 4 hardest parts; eval table rows and columns; GPU cost under $10.
3. **Kill test**: 3-hour test with pass/fail numbers and the fallback.
4. **Vote**: "I vote for: <title>" and whether you could live with the panel favorite (yes/no + why).
