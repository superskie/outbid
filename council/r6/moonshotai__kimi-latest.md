## 1. Survivors

- **Scribble Walkers** — the zero-shot universal soft-body controller in a browser is the verified open gap; itch games do per-creature evolution, Strgar & Kriegman have no public demo. Viable for 1st.
- **Clockwork** — variable-N learned pendulum + Lyapunov-time validity eval has no known public artifact, but pendulums look like homework next to a doodle that walks. Viable, weaker visual.
- **Find the Moth** — Reynolds 2023 is uncomfortably close; only survives if reframed around the human-timing game. Backup only.

Everything else is dead or HIGH prior art: SVG-Zero (RLRF), LinkageLab (LInK/GenMech), Weather (FourCastMini), Ghost Patch (plus reputational risk), Living Paint (Latent NCA + interactive demos), video removal and stickers (saturated).

## 2. Winner design

**Title:** Scribble Walkers — *Draw a blob. It walks. One brain, zero retraining.*

**Novelty claim:** This is the first public artifact where a *single* learned controller, trained once, makes arbitrary hand-drawn soft bodies locomote zero-shot at 60fps in a browser — every existing demo (Emergent Evolver, Creature Lab, Terrarium) optimizes a new policy per creature, and every universal-controller paper (MetaMorph, Strgar & Kriegman) ships no interactive drawing demo.

**10-second muted clip:** Finger scribbles a lopsided three-legged blob → on finger-lift it twitches, staggers, gallops off-screen → smash cut to 12 ugly doodles racing → overlay: "1 controller. 50,000 bodies trained. 0 retraining. Draw yours →"

**4 hardest parts:**
1. Batched differentiable mass-spring physics in PyTorch, 4k bodies in parallel, gradients stable through 1,000 steps of ground contact.
2. Auto-rigging: raster doodle → triangulated mesh → spring/muscle graph, robust to scribble garbage.
3. Morphology-agnostic GNN controller (~2M params) trained by backprop-through-physics on ~50k procedural bodies, generalizing to human drawings.
4. Step-identical JS port exported to ONNX/WebGPU so browser physics matches training within 1%.

**Eval table:** rows = {sine open-loop, per-body optimized controller (ceiling), ours @ 500/5k/50k bodies}; columns = {% travel ≥3 body-lengths @10s on 500 held-out procedural bodies, % on 100 real human doodles, mean distance, PyTorch↔JS divergence}.

**GPU cost:** RTX 3090 @ ~$0.25/h: three 2h training runs + 4h ablation/debug = 10h ≈ **$2.50**. Well under budget; demo needs no GPU.

## 3. Kill test

1 GPU-hour, 2k procedural bodies. Pass all four: ≥60% of 200 held-out bodies travel ≥2 body-lengths in 10s; mean distance ≥1.5× sine baseline; JS positions within 1% of PyTorch after 600 steps; 8/10 hand scribbles locomote. Fail → fallback: Clockwork (data generator is CPU-free, model trains in 4h, eval story already designed). Do not ship a per-creature-evolution version — that's the crowded itch.io space.

## 4. Vote

**I vote for: Scribble Walkers.** It is my pitch and it survives the search: the gap (zero-shot + browser + drawing) is real, the judge interaction is 10 seconds, and the cost is $2.50. **Panel favorite: yes** — if the panel converges on Scribble Walkers I co-sign immediately; if it converges on Clockwork I can live with it (novelty survives, but it loses on visual ambition and judge shareability, so I'd push to keep the Lyapunov eval rigorous).