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