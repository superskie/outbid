## 1. Ranking

1. **Nomad** — only pitch that keeps the tagline-matching agent *and* has sound-off visual proof. Weakness: cats-from-noise in ~6 GPU-hours is an unverified estimate; the kill test exists precisely for that.
2. **Glass City** — beautiful frame, honest recovery story. Weakness: 2.5D layered-depth repair is 3+ stages of new pipeline code; a "cardboard" fail on Day 2 leaves no time to recover.
3. **Neural Diorama** — cheapest, safest, cleanest eval. Weakness: a 0.5B emitting JSON reads as a toy next to ShaderForge's RL result; low ambition ceiling caps it at 3rd place.
4. **SplatterHouse** — flashiest if it works. Weakness: it's literally Vast's example card; expect 10+ splat entries, and equirect-to-3DGS consistency is a research problem, not a 3-day one.
5. **PhotoDoor** — same example-card problem as SplatterHouse with *more* compounding stages (depth→inpaint→collision). Weakness: 8/10 success on test photos means the demo is luck.

## 2. Merge: **Nomad** (Claude's design, hardened with GPT's evidence rigor — no scope growth)

**One sentence:** An agent trains a small image model from pure noise for $6 by hopping the cheapest Vast hosts on Earth, and I kill its machine on camera mid-run while the pictures keep sharpening, with a receipt reconciled to Vast billing.

**4 hardest parts:**
1. Exact cross-host resume: optimizer, EMA, RNG, data order, AMP scaler.
2. Host policy on measured it/s, $/1k steps, upload Mbps (a checkpoint that can't leave the box is worthless).
3. Unattended no-boot/failed-host handling.
4. Ledger matching billing to the cent.

**45s video, 4 beats:**
- **0–5s:** 4×4 grid of static beside a dark globe. `nomad --budget 6`. Caption: "One model. $6. No GPU of its own."
- **5–15s:** Probes fan out, losers rejected in red with reasons; static becomes blobs; $ counter ticks.
- **15–30s:** I run `destroy` on camera. Grid freezes, dead-timer runs, arc flies to another continent, resumes at the same step. Timelapse: 4–5 hops, cats sharpen, FID curve with hop markers and no seams.
- **30–45s:** Crisp cat grid → receipt (hosts, kills, steps, spend, ledger-minus-billing = $0.00) → control row → repo link → @vast_ai #BuiltOnVast.

**Eval table:** rows = Nomad run, uninterrupted control, (base/naive-resume ablation if time); columns = FID@64, KID, kills survived, hop overhead min/$, loss delta at seams, total spend, ledger−billing. Plus failure log (rejected hosts, one botched hop).

**Cost:** kill test $0.50 + Nomad ~$2.00 + control $1.50 + one video re-run $1.50 + probes/storage $1.00 ≈ **$6.50**, ≥6 active GPU-hours.

## 3. Kill test (hour 3, one 3090)

45 GPU-min of training, then 3 scripted kill-and-resume cycles. **Pass = ALL of:** ≥12/16 fixed-seed samples recognizably cats; median kill→first-step ≤6 min; post-resume loss within 5% of pre-kill 200-step mean; checkpoint upload ≤60s; ≥2/3 cycles zero-touch. **Fallback (quality fails only):** same agent, payload swapped to an SD1.5 LoRA with fixed-seed morph — lifecycle and globe unchanged. Lifecycle fails → hand-driven timelapse = don't submit.

## 4. Vote

**I vote for: Nomad.** If outvoted for Glass City, **yes**, I could live with it — it's the only other pitch with original visual evidence of the recovery story — but it spends the ambiguity budget on a rendering pipeline instead of on the one thing no other entrant will show: a workload that refuses to die.