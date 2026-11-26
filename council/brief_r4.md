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

# Round 3 answers from all 5 panelists

## Panelist GPT (Glass City)

## 1. **Verdict on the current candidate**
**Change it.** Keep the budget, actual instance loss, and off-box recovery. Drop the fine-tune: it gives judges a second project to understand before they can appreciate the first. Make recovery visible in the output itself.

## 2. **New pitch**
**Pull the Plug: The Glass City** — A GPU runner builds a cinematic flythrough from one image, loses its Vast instance mid-build, and finishes on a replacement without rebuilding the city from scratch.

**Why it’s hard:** Turning a flat image into a scene that holds up under camera motion requires depth, occlusion handling, and consistent geometry. Making that pipeline portable requires saving intermediate artifacts off-host and proving the replacement actually reused them.

**45-second video**
- **0–5 s:** Open on a finished flythrough over a flooded glass city. Freeze and snap back to the single source image: **ONE IMAGE. TWO GPU HOSTS.**
- **5–15 s:** Show the image split into depth layers. Move the camera sideways: foreground towers slide past, revealing holes behind them. Show one hole getting filled and the repaired scene from the same angle.
- **15–30 s:** Destroy instance A **after its first completed repair stage**. Show its Vast ID disappear. Instance B loads the off-host artifacts; the progress display marks the completed stage **REUSED**, not rerun.
- **30–45 s:** Play the completed shot full-screen. End on a side-by-side with the raw depth warp and a receipt showing host IDs, reused stages, active GPU time, and billed cost.

**Reused vs. built:** Reuse an open monocular depth model, an open inpainting model, and Three.js. Build the layered mesh and reveal-mask pipeline, a fixed camera path, portable stage checkpoints, and the recovery runner. Inpaint into background layers once, not independently per frame. Call it a **bounded 2.5D shot**, not a walkable world. Use a scripted runner, not an LLM agent.

**Evidence:** Publish three preselected scenes and fixed camera paths, raw-warp vs. repaired clips, and the fraction of uncovered pixels before and after repair. Verify that artifacts loaded by B match the hashes committed by A. Include one failed wide-angle shot: filled pixels aren’t proof of correct geometry.

**GPU:** Budget eight rented hours across two 3090/4090 hosts at ≤$0.40/h: **$3.20 compute**, with a **$6 total ceiling** including storage and transfer. Log at least 75 minutes of actual GPU work on scene generation, repair, and evaluation—not setup or idle time.

## 3. **Feasibility**
**Day 1:** Run the kill test, then build the single-shot pipeline. **Day 2:** Add checkpoints and host replacement; run all three scenes and record a real interruption. **Day 3:** Cut the video, publish the repo and evidence, then post with `@vast_ai` and `#BuiltOnVast`.

**Biggest risk:** The reveal looks like stretched cardboard. **Three-hour kill test:** At 720p, produce a five-second shot with foreground motion of at least 5% of frame width against the background. Pass only if repair removes ≥90% of uncovered pixels, leaves <1% uncovered in every frame, and there’s no obvious foreground tearing at normal speed. Otherwise submit the existing runner with a global **photo-to-edge-map** fine-tune on synthetic shapes, shown against held-out target outlines.

## 4. **Head-to-head**

| Criterion | Glass City | Current candidate |
|---|---:|---:|
| Ambition and difficulty | 9 | 8 |
| Functionality | 8 | 9 |
| Originality | 9 | 8 |
| Craft and sharing | 9 | 7 |
| Scroll-stopping on X | 9 | 4 |

**Submit Glass City if it passes the kill test.** The original makes judges read about recovery. This one gives them a shot worth watching, then shows exactly what survived.

## Panelist Gemini (SplatterHouse)

### 1. Verdict on the current candidate
**Replace.** Terminal logs and billing JSONs die silently on X, especially from a small account. Judges scrolling 150 entries will glaze over "Lab $6" in two seconds. Even if you swapped the payload to a visual task like fine-tuning a 2D pixel-art sprite LoRA, the *novelty* (fault-tolerant CLI orchestration) remains invisible and boring to watch.

### 2. New pitch
**Title:** **SplatterHouse: Autonomous Text-to-Walkable-3D**
**One sentence:** An autonomous agent rents a Vast 4090, generates a consistent 360° multi-view rig of any text prompt, solves a 3D Gaussian Splat scene, and streams a browser-walkable world back to your 2GB VPS for $0.12 per world.
**Why it is hard:** Text-to-image models hallucinate wildly inconsistent geometry across camera angles, causing 3D reconstruction (COLMAP/Nerfstudio) to fail completely. Solving spatial consistency without human cleanup, then automating headless 3DGS training and web-viewer compression over SSH on ephemeral GPUs, is brutal pipeline engineering.
**The 45-second video:**
* **0–5s:** Split-screen: someone walking smoothly in WASD first-person through a glowing cyberpunk alley in a normal web browser. Big overlay: *"Typed 1 sentence. Cost $0.11 on Vast. Zero human 3D modeling."*
* **5–15s:** Minimal web UI. Type *"Abandoned overgrown brutalist library, sunlit."* Click Generate. Live status widget shows the VPS bidding on Vast, booting a $0.32/h RTX 4090, and streaming live VRAM/GPU metrics.
* **15–30s:** Fast-cut visual proof of the hard part: 16 camera views popping in with locked perspective grids, sparse point-cloud snapping into place, then Gaussian splats densifying in real time from blurry blobs to sharp foliage.
* **30–45s:** GPU auto-destroys (billing receipt flashes: `$0.11`). Camera dives full-screen into the newly generated library—walking past volumetric sunbeams, looking under tables, proving true 3D parallax—ending on the live demo URL + GitHub repo.
**Reused vs Built:** *Reused:* Flux.1-dev/SDXL + Equirectangular/MV-Adapter weights, gsplat/Nerfstudio, antimatter15 WebGL splat viewer. *Built:* The VPS-to-Vast orchestration daemon, equirectangular-to-perspective camera-rig slicer (bypasses COLMAP failures via known synthetic camera poses), automated splat-pruning pipeline, and live telemetry UI.
**Eval/Evidence:** Benchmark 15 diverse prompts: report COLMAP/pose-registration survival rate (naive multi-image = ~15% vs. synthetic rig slicer = 100%), PSNR/SSIM on held-out views, splat file size, and exact Vast `$` per world. Document failure modes (e.g., mirror reflections, underside occlusion holes).
**GPU plan (<$10):** Rent RTX 4090s (~$0.35/h). Dev/debugging: 10 hrs ($3.50). Final benchmark + 5 showcase worlds for the public demo: 6 hrs ($2.10). Buffer: $4.40. **Total: ~$5.60** (16 active GPU-hours).

### 3. Feasibility
* **Day 1:** Run the 3-hour kill test manually on one rented 4090. Lock the Docker image/startup script and synthetic camera pose math.
* **Day 2:** Have Claude Code build the VPS orchestrator (Vast API rent -> SSH pipeline -> pull `.splat` -> `vastai destroy`) and wrap the WebGL viewer UI.
* **Day 3:** Generate 5 pre-baked worlds hosted free on Cloudflare R2 so judges can walk around instantly without waiting, run the 15-prompt eval table, write README, cut the 45s video.
* **Biggest Risk & 3-Hour Kill Test:** Panorama-to-3DGS yields "cardboard cutout" flat depth if parallax is missing. **Kill test:** Generate 1 equirectangular pano, run Depth-Anything-V2 to project a displaced mesh, render 24 synthetic orbit cameras with slight positional jitter, and train `gsplat` for 7,000 steps. **Pass:** >24 dB PSNR, <15 mins on one 4090, walkable 2m radius without tearing. **Fail:** Geometry collapses into soup -> abort and pivot to keeping "Lab $6" with a visual SVG-generation fine-tune.

### 4. Head-to-head

| Criterion | Lab $6 (Current) | SplatterHouse (New) |
| :--- | :---: | :---: |
| **Ambition & Difficulty** | 7 | **9** |
| **Functionality** | **9** | 8 |
| **Originality** | **8** | 7 |
| **Craft & Sharing** | 8 | **9** |
| **Scroll-stopping on X** | 3 | **9** |
| **Total** | **35 / 50** | **42 / 50** |

**Submit SplatterHouse.** It keeps your secret weapon—autonomous Vast API compute procurement from a tiny VPS—while wrapping it in Vast's single flashiest dream card (walkable world model) that judges can literally play in their browser in one click.

## Panelist Kimi (PhotoDoor)

## 1. Verdict on the current candidate
**Keep, with a surgical swap.** "Lab $6" is the strongest originality/ambition play in the field and no competitor is near it. Kill the translation task. New fine-tune: **English description → valid SVG icon** on Qwen2.5-Coder-0.5B (~2h on a 3090). Judges see base model emitting garbage XML, then fine-tuned model emitting a renderable icon of "a rocket over waves" — verifiable by eye, zero language politics, renders live in the terminal-side browser pane.

## 2. New pitch: **PhotoDoor**
**One sentence:** Upload any single photo on a web page, and ~90 seconds later you're walking *inside* it — WASD + mouse-look, in the browser, with collision.

**Why it's hard:** Single-image → navigable 3D is an open research problem. The pipeline (monocular depth → layered depth mesh with inpainted disocclusions → optimized splat/mesh → real-time Three.js viewer with capsule collision) has 4 failure-compounding stages, and making it run end-to-end unattended on a rented GPU behind a $3 VPS is real engineering, not a demo script.

**45-second video:**
- **0–5s:** Split screen: my tweet "type a sentence, walk around inside it" is the example card — then: "I did it from *one photo*, for $3."
- **5–15s:** Drag a photo (e.g., the Mona Lisa, then a Kyoto alley) onto the page. Progress bar: depth → inpaint → splat build, logs streaming.
- **15–30s:** Walking inside the alley: walls hold collision, parallax looks right, edges smear where the model hallucinated behind occluders — I say that out loud.
- **30–45s:** Receipt screen: 2.7 GPU-hours, $2.91, link to repo. End card: "Your photo. Your world. BuiltOnVast."

**Reused vs built:** Reused: ZoeDepth, LaMa inpainting, Three.js, a splat renderer. Built: the full orchestration API, the disocclusion-stitching + collision-mesh generation, the web viewer, the upload-to-walkable pipeline.

**Eval/evidence:** Repo with the pipeline; a table of 10 test photos: 8/10 navigable, walk-through-time, depth-PSNR vs MiDaS baseline; honest failure gallery (mirrors, sky-heavy shots).

**GPU plan:** RTX 4090 @ ~$0.35/h. Dev/test runs ~4h, final 10-photo batch 2h, headroom 2h → **~$2.80, well under $10.**

## 3. Feasibility
- **Day 1:** GPU container with depth+inpaint pipeline; single photo → splat file. Kill test at hour 3.
- **Day 2:** Three.js viewer, WASD + collision from the depth mesh; VPS↔Vast plumbing.
- **Day 3:** 10-photo eval batch, failure gallery, video, write-up, post.

**Kill test (hour 3, pass/fail):** one unseen photo must produce a splat file where a viewer shows ≥3 parallax-correct frames. If the depth-to-mesh stitch produces <50% usable frames, fail → fallback to Lab $6, which is already 70% built.

## 4. Head-to-head

| Criterion (1–10) | PhotoDoor | Lab $6 |
|---|---|---|
| Ambition/difficulty | 7 | 9 |
| Functionality | 8 | 8 |
| Originality | 6 (it's an example card) | 9 (nobody else will build it) |
| Craft/sharing | 8 | 8 |
| Scroll-stopping on X | 9 | 4 |
| **Total** | **38** | **38** |

Tie on points — but scroll-stopping breaks it. **I'd submit PhotoDoor.** Dozens of entrants will do voice assistants and splats; almost none will make one *end-to-end, single-photo, in-browser, honestly evaluated*. Judges can't see Lab $6's brilliance in 3 seconds of scroll; they can see someone walk into the Mona Lisa. Craft criterion is covered by the failure gallery and the receipt. Ship PhotoDoor; put "Lab $6" in the repo as a stretch appendix for originality points.

## Panelist DeepSeek (Neural Diorama)

1. **Verdict on the current candidate**  
Replace. The agent/billing/resume story is technically good but visually terminal-boring and will not win on X. If forced to keep it, swap the inner task to text→16x16 sprite-sheet fine-tune: base noise vs recognizable “ghost/sword/palm tree” is instantly judgeable.

2. **New pitch**  
**Neural Diorama**  
A 0.5B model fine-tuned on Vast turns a one-line prompt into a structured 3D scene graph rendered live in the browser—no image/video model, no generated pixels.

Why it’s hard: the small model must emit valid typed JSON with object lists, coordinates, colors, lighting and camera paths; base models mostly fail or hallucinate broken scenes. You need a strict schema, synthetic data, constrained decoding and a real renderer.

**45-second video**  
- 0–5s: Vast CLI rents RTX 3090 at $0.28/h, LoRA launch, budget overlay.  
- 5–15s: split screen: base model “lighthouse under aurora” → malformed JSON/empty scene; fine-tuned model → rotating 3D lighthouse, ocean, aurora.  
- 15–30s: three rapid prompts: “desert temple at dusk,” “cyberpunk street market,” “sunken ship with jellyfish”; each generates and orbits cleanly.  
- 30–45s: eval panel: valid scene-graph rate 12%→82%, object-in-prompt hit 0.78, receipt $1.87, repo/demo link.

**Reused vs built**  
Reused: Qwen2.5-Coder-0.5B, LoRA trainer, Three.js.  
Built: scene schema, 500 synthetic prompt→scene-graph pairs, constrained JSON decoder, live renderer, eval, Vast bootstrap script.

**Eval/evidence**  
100 held-out prompts: valid renderable JSON rate, object-in-prompt hit rate, human preference vs base.

**GPU plan**  
RTX 3090, 2.5h LoRA + 0.2h inference ≈ **under $2**.

3. **Feasibility**  
Day 1: schema/dataset/renderer; generate 500 scenes via Claude Code plus procedural templates; test base model.  
Day 2: fine-tune on Vast, iterate once or twice, record video, build demo.  
Day 3: final eval, repo cleanup, X post.

Biggest risk: 0.5B cannot learn exact schema/render constraints in 2–3h.  
**3-hour kill test**: pass = ≥70% valid JSON and ≥0.4 object-hit on 20 unseen prompts; fail = <50% valid or no improvement after one retrain. Fallback: constrained few-shot 4B + renderer.

4. **Head-to-head**

| Criterion | Current candidate | Neural Diorama |
|---|---:|---:|
| Ambition/difficulty | 8 | 7 |
| Functionality | 7 | 9 |
| Originality | 7 | 8 |
| Craft/sharing | 6 | 9 |
| Scroll-stopping on X | 4 | 8 |

**Submit Neural Diorama.**

## Panelist Claude (Nomad)

## 1. Verdict on the current candidate
**Change, don't replace.** Keep the spine (budgeted agent, probe, kill, resume, reconciled receipt), because it is Vast's tagline and nobody else will build it. Swap the payload from a text fine-tune to an image model trained from scratch, and swap the terminal for a globe. The agent's work becomes something you watch.

## 2. New pitch: **Nomad, a model with no home**
An agent trains a small image generator from pure noise for $6 by hopping across the cheapest GPUs on Earth, while I kill its machine on camera and the pictures keep sharpening.

**Why it is hard**
- **Resume:** it must restore optimizer, EMA, RNG, data order and AMP scaler across different GPUs and hosts.
- **Host selection:** hosts get picked on measured it/s, $/1k steps and upload Mbps, since a checkpoint that can't leave the box is worthless.
- **Failure handling:** no-boot hosts, with no human in the loop.
- **Billing:** the ledger must match Vast billing to the cent.

**Video (45 s)**
- **0-5 s:** Left, a 4×4 grid of static; right, a dark globe. One command: `nomad --budget 6 --hours 8`. Caption: "One model. $6. No GPU of its own."
- **5-15 s:** Probes fan out to 5 hosts with measured tags; three are rejected in red with reasons and one lights up. The static turns to blobs and the $ counter ticks.
- **15-30 s:** I run `destroy` on camera. The dot goes dark, the grid freezes and a "dead 0:00" timer runs. An arc flies to another continent and the grid resumes at the same step. Timelapse through 4-5 hops as cats come into focus, with an FID curve underneath showing hop markers and no seams.
- **30-45 s:** Crisp cat grid, then the receipt: hosts, countries, kills, steps, spend, ledger minus billing. Control row, repo link, tags.

**Reused:** AFHQ-cats 64×64 (CC BY-NC; flag it in the post), diffusers UNet (~30M params), a flow-matching loss, clean-fid, the Vast CLI.
**Built:** the agent, the probe, the exact-resume trainer, the off-box checkpoint relay, the ledger reconciler, and a single-HTML globe replay driven by the real run's JSONL. That page is the demo link.

**Evidence**
- FID/KID versus dollars, Nomad against an uninterrupted single-host control at the same step count. The honest claim is "same quality, N kills survived, hop overhead X min and $Y", not "better model".
- Loss delta at every seam.
- The same checkpoint resumed on two different hosts.
- Ledger minus billing.
- Stated limits: 64 px, one dataset.

**GPU plan (my price estimates, about $6.50 total)**

| Item | Cost |
|---|---|
| Kill test | $0.50 |
| Nomad run, ~6 GPU-h on 3090s at ~$0.20/h plus hops | $2.00 |
| Control run | $1.50 |
| One re-run for video | $1.50 |
| Probes, storage, bandwidth | $1.00 |

## 3. Feasibility
- **Day 1:** lifecycle script, exact-resume trainer, kill test.
- **Day 2:** agent policy, the full Nomad and control runs, globe replay page.
- **Day 3:** re-run if needed, video, write-up, post by noon PT.

**Biggest risk:** cats aren't recognizable within budget; my training-speed figures are estimates, not measurements.

**3-hour kill test:** one 3090, 45 GPU-minutes, then 3 scripted kill-and-resume cycles. Pass means all of:
- At least 12 of 16 fixed-seed samples are recognizably cats.
- Median time from kill to first step on the new host is 6 minutes or less.
- Post-resume loss is within 5% of the pre-kill 200-step mean.
- Checkpoint upload takes 60 s or less.
- At least 2 of 3 cycles need no manual intervention.

**Fallbacks:** if quality fails, switch the payload to an SD1.5 style LoRA with a fixed-seed morph. If the lifecycle fails, do a hand-driven single-host timelapse, which is a weak entry.

## 4. Head-to-head

| Criterion | Nomad | Lab $6 |
|---|---|---|
| Ambition and difficulty | 8 | 7 |
| Functionality | 7 | 7 |
| Originality | 8 | 7 |
| Craft and sharing | 8 | 6 |
| Scroll-stopping on X | 8 | 3 |

**Submit Nomad.** It carries the same engineering risk as the candidate plus about one day for the globe page, and it is the only version where a judge understands the agent in five seconds with the sound off.

# Task (round 4): reach consensus, max ~450 words, exactly these sections
Context: "walkable world from a sentence" and "photos to 3D scene" are both on Vast's own example card list, so expect many entries there.
1. **Ranking**: rank the 5 pitches 1-5, one line each with its fatal weakness for a solo builder with 3 days and $10.
2. **Merge**: the single final design the panel should agree on (title, one sentence, the 4 hardest parts, the 45-second video in 4 beats, eval table rows and columns, cost). Merge pieces of different pitches only if it does not grow scope.
3. **Kill test**: 3-hour test, pass/fail numbers, fallback.
4. **Vote**: "I vote for: <title>" and whether you could live with the panel favorite if outvoted (yes/no + why).
