### 1. Survivors
- **Scribble Walkers**: Viable because every public draw-a-walker game optimizes per creature while waiting; zero-shot morphology-generalized soft-body locomotion running client-side is genuinely unshipped and interactive in 5 seconds.
- **Clockwork**: Viable because no interactive variable-topology neural pendulum simulator with live Lyapunov divergence tracking exists in the browser, though swinging pendulums are visually less magnetic than walking doodles.
- **Find the Moth**: Viable only if framed around feed-forward generalization to user-uploaded photos (unlike Reynolds’s offline genetic programming), though the core predator-prey loop is directly spoken for.

### 2. Winner design
- **Title:** Scribble Walkers
- **One sentence:** Draw any 2D blob in your browser and a single morphology-agnostic neural controller—trained across 50,000 procedural soft bodies on Vast—makes it walk zero-shot the instant you lift your cursor.
- **Novelty claim:** Unlike browser evolution games (Emergent Evolver, Creature Lab) that run per-creature optimization loops and offline papers (Strgar & Kriegman ICLR 2026) with no interactive drawing, this is the first public client-side demo where one frozen GNN drives arbitrary hand-drawn triangulated soft bodies zero-shot with zero per-creature training.
- **10-second muted clip:** Split screen on a clean grid. Left: user draws an asymmetrical 3-legged scribble; the millisecond the mouse lifts (`0.0s training`), springs snap in and it gallops across a finish line. Right: standard in-browser genetic evolution flails on the floor (`Gen 1/100...`). Cut to 12 chaotic user doodles racing simultaneously at 60 FPS.
- **4 hardest parts:**
  1. Differentiable batched 2D mass-spring physics in PyTorch (4,096 bodies/step) with smooth penalty ground contact that avoids exploding backprop gradients—or batched PPO if BPTT spikes.
  2. Deterministic polygon-to-truss auto-rigger (Ear-clipping/Delaunay + interior cross-bracing) that prevents degenerate zero-area triangles on messy human scribbles.
  3. Message-passing GNN policy operating strictly on local spring geometry/strain + phase clocks so parameter count stays invariant to node count and exports cleanly to ONNX WebAssembly.
  4. Step-identical TypeScript physics port so browser rollouts don't drift out-of-distribution from PyTorch training physics.
- **Eval table:**
  - *Rows:* Open-loop sine wave (floor), Random GNN, Scribble Walkers trained on 500 / 5k / 50k bodies (scaling law), Per-body 200-step optimizer (oracle ceiling).
  - *Columns:* % forward locomotion (≥3 body-lengths in 10s) on 500 unseen procedural meshes, % success on 50 real human doodles, Mean velocity (body-lengths/s), Time-to-first-step (0 ms vs. seconds).
- **GPU cost:** 1× RTX 4090 ($0.38/h) for 10 active hours (batched sim tuning, 500/5k/50k scaling runs, per-body ceiling eval) = **$3.80**.

### 3. Kill test
- **3-hour test:** Build the PyTorch batched 2D mass-spring sim + simple GNN policy and train for 1 GPU-hour on 1,000 procedural random-polygon bodies (use batched PPO if differentiable contact gradients NaN within 45 minutes). **Pass:** ≥55% of 100 held-out random polygons travel ≥2 body-lengths in 10s and beat the open-loop sine baseline by ≥1.5× mean distance, with JS physics drifting <2% from PyTorch over 300 steps. **Fail:** Switch immediately to **Clockwork** (clean symplectic RK4 ground-truth generator, zero contact-physics gradient instability, guaranteed browser visual).

### 4. Vote
I vote for: **Scribble Walkers**. Yes, it IS the panel favorite—it pairs genuine ICLR-grade zero-shot generalization with an instant, zero-GPU-hosting interactive toy that judges will play with and share on X.