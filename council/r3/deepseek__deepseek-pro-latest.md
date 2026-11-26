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