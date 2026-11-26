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