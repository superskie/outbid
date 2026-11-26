## 1. **Survivors**
- **Scribble Walkers** — Best shot at first: let judges draw an unseen creature and watch it walk on the first try, with no per-creature training.
- **Clockwork** — The browser demo and measured prediction limits survive the prior-art check, but pendulums make a weaker opening shot.
- **Find the Moth** — Best fallback: the post itself is playable. The contribution is measured human search time on unseen backgrounds, not inventing camouflage co-evolution.

## 2. **Winner design**
**Scribble Walkers — Draw it. It walks.**

Draw a connected, ground-facing blob and watch a single pretrained controller try to walk it as soon as you lift the pen.

**Novelty claim:** This entry combines browser-drawn soft bodies, automatic rigging, and one frozen controller that starts locomotion locally on previously unseen drawings without per-drawing optimization; the checked drawing games optimize each creature, while the cited universal-controller research establishes the learning precedent.

**10-second muted clip:** 0–2s: draw a crooked three-legged blob. 2–5s: lift the pen and watch it stagger forward. 5–8s: race three visibly different doodles. 8–10s: replay one shape with the sine baseline beside it: **“Same body. One frozen controller. No training after drawing.”**

**Four hardest parts:** (1) Turn irregular silhouettes into bounded-size spring rigs without manual joints. (2) Keep batched soft-body contact stable during training. (3) Train a shared controller that beats a sine gait on unseen shapes rather than exploiting sliding or bouncing. (4) Port inference and physics to the browser; verify short-rollout parity and show a failed doodle.

**Eval table:** Rows: passive body, traveling-wave sine gait, frozen learned controller. Columns: median forward displacement in body lengths, % moving ≥2 body lengths in 10s, % unstable, and browser start latency. Report separately for 200 held-out procedural bodies and 20 human doodles locked before tuning.

**GPU:** RTX 3090; cap billed time at 18 hours × $0.40 = **$7.20**. Log at least one active GPU-hour. Serve the finished demo from the VPS without a GPU.

## 3. **Kill test**
By hour 3, run a minimal spring rig and shared controller through one active GPU-hour. Pass only if **≥60% of 100 held-out procedural rigs** and **≥6/10 locked doodles** move ≥2 body lengths in 10s, median displacement beats the sine baseline by **≥0.5 body lengths**, and **<5%** of rollouts go unstable. Defer the browser port until this passes. Miss any gate: ship **Find the Moth** with a frozen detector and a timed human comparison against random-crop moths; cut co-evolution before cutting the playable demo.

## 4. **Vote**
I vote for: **Scribble Walkers**. **Yes** — it’s the panel favorite I’d build because judges can test its central claim with their own drawing.