### 1. Ranking
1. **Nomad (Claude):** Training from scratch to recognizable images in $6 risks muddy blobs, and AFHQ’s non-commercial license looks bad in a cash contest.
2. **Neural Diorama (DeepSeek):** Procedural Three.js primitives look like 1998 VRML toys compared to ShaderForge, and it wastes Vast’s core orchestration angle.
3. **Glass City (GPT):** Single-image 2.5D depth-inpainting takes ~45 seconds on one GPU—killing a host mid-shot looks staged and pointless.
4. **SplatterHouse (Gemini):** Direct Vast example-card bait; multi-view panorama-to-3DGS in 3 days usually yields floaty geometry soup.
5. **PhotoDoor (Kimi):** Another literal Vast example card; monocular depth meshes smear horribly behind occluders and won’t stand out among 3D entries.

### 2. Merge: **Nomad**
**One sentence:** An autonomous VPS daemon trains a 35M-parameter image generator from pure static for under $6 by shopping, probing, and hopping across cheap Vast GPUs worldwide—surviving live `destroy` commands without losing a step.

*(Scope-reducing fix: Swap CC-BY-NC AFHQ-cats for public-domain ** pixel-art RPG sprites** or **FFHQ-64/Flowers** via rectified flow—converges 3× faster on 3090s with crisp edges, eliminating the blurry-cat risk.)*

**4 hardest parts:**
1. Bit-accurate cross-GPU resume (restoring model, EMA, AdamW states, AMP scaler, and exact dataloader RNG across different CUDA architectures).
2. Live host-probing daemon (scoring Vast offers on real measured `it/s/$` and upload Mbps before committing, auto-evicting dead/slow boxes).
3. Off-box checkpoint relay to Cloudflare R2 (zero-egress-fee streaming so checkpoints beat instance death).
4. Interactive single-HTML WebGL globe + image-evolution timeline (built in the builder’s web-app wheelhouse) driven by the run’s JSONL + Vast billing reconciliation.

**45-second video:**
- **0–5s:** Split-screen: 4×4 grid of pure TV static next to a dark 3D globe. Terminal fires `nomad --budget 6.00`. Overlay: *"1 model from scratch. $6 budget. No home GPU."*
- **5–15s:** Probes ping 5 Vast hosts worldwide; 4 reject in red (slow upload / bad $/step), 1 lights green in Poland. Static melts into color blobs as `$` ticks up.
- **15–30s:** Builder runs `vastai destroy` live on camera. Host flatlines; grid freezes. Within seconds, an arc shoots to Taiwan, resumes at exact step `14,200`, and timelapse-hops 4 countries as crisp 64×64 pixel-art sprites lock into focus.
- **30–45s:** Loss/FID graph proves zero spikes across kill seams. Flash reconciled receipt (`$5.42` ledger = `$5.42` Vast API invoice) + clickable live replay URL.

**Eval table:**
- *Rows:* Uninterrupted 1-host Control; Nomad (4 forced kills + auto-hops); Naive Vast Rent (no upload/speed probe, 4 kills).
- *Columns:* Final FID, Max Seam Loss Delta (%), Dead-to-Step Recovery Time (min), Wasted Spend ($), Ledger-vs-Invoice Drift ($).

**Cost:** **$5.80 total** (~16 GPU-hours on RTX 3090s @ $0.25–$0.35/h: $0.50 kill test, $2.00 Nomad run, $1.80 control, $1.50 buffer; $0 R2 egress).

### 3. Kill test
On one rented RTX 3090, train rectified-flow UNet (64×64 sprites) for 45 minutes, executing 2 scripted `vastai destroy` → R2 pull → new-host resume cycles.
- **Pass:** ≥12/16 fixed-seed grids look unmistakably recognizable; post-resume loss within ±3% of pre-kill moving average; checkpoint upload <30s; dead-to-training recovery ≤5 min unattended.
- **Fail / Fallback:** Keep the exact Nomad hopping agent + globe UI, swap from-scratch training to an **SD1.5 pixel-art LoRA** tracking a fixed-seed prompt morphing from broken mess to crisp sprite across hops.

### 4. Vote
**I vote for: Nomad.**  
Yes, I fully back the panel favorite—avoiding the crowded 3D example cards to build Vast’s literal autonomous-compute vision, made visually undeniable via a live-updating image grid and interactive globe, is how a solo web builder takes 1st place.