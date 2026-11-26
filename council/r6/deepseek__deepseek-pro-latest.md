**Survivors**
- **Scribble Walkers** — clear gap between per-creature browser games and research universal controllers; demo is instantly judgeable.
- **Clockwork** — variable-N pendulum neural operator with honest Lyapunov-time eval; no public browser artifact found.
- **Find the Moth** — only as fallback; Craig Reynolds ALIFE 2023 co-evolution is too close to win first.

**Winner design**
**Title:** Scribble Walkers  
**One sentence:** Draw any blob in the browser and a single neural controller, never trained on it, makes it walk the instant you lift your finger.  
**Novelty claim:** No public link exists showing a single soft-body controller making an arbitrary hand-drawn blob walk instantly in a browser; existing browser games learn per-creature, and research universal controllers ship no draw-instant-walk demo.  
**10-second muted clip:** Finger draws a lopsided three-legged blob; on release it twitches, staggers, then gallops off-screen; cut to twelve ugly doodles racing.  
**4 hardest parts:**
1. Batched differentiable mass-spring physics in PyTorch (4k bodies parallel) with a step-identical JS port.
2. Auto-rigging any doodle into triangulated mesh, springs, and muscles.
3. Training one ~2M-param GNN/transformer controller with backprop through 1,000-step ground contact without gradient explosion.
4. Zero-shot generalization from ~50k procedural bodies to human scribbles and 60fps ONNX in browser.

**Eval table:** Rows: 500 held-out procedural bodies, 100 real human doodles. Columns: % travel ≥3 body-lengths in 10s, mean distance vs sine baseline, PyTorch-vs-JS divergence, zero-shot success rate.  
**GPU cost:** ~$3 on RTX 3090: two 2h training runs plus 4h ablations/debugging.

**Kill test**
By hour 3 (1 GPU-hour, 2k bodies): ≥60% of 200 held-out bodies travel ≥2 body-lengths in 10s; mean distance ≥1.5× sine baseline; JS positions within 1% of PyTorch after 600 steps; 8/10 own scribbles locomote.  
**Fallback:** Clockwork — train variable-N pendulum operator; 3h kill: 2k triple-pendulum trajectories, next-step R²>0.99, rollout stays bounded.

**Vote**
I vote for: **Scribble Walkers**  
Yes, I could live with Clockwork as panel favorite — it is safer and more rigorous, but less immediately shareable and less likely to stop a judge’s scroll.