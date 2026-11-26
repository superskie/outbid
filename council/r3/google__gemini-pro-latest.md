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