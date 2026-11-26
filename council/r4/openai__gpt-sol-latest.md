## 1. **Ranking**
1. **Nomad** — Best contest fit; from-scratch cats can burn the schedule and still look like static.
2. **Glass City** — Strongest opening shot; three days can disappear fixing one ugly disocclusion.
3. **Neural Diorama** — Shippable, but constrained decoding can erase the headline validity gain; it also looks too close to ShaderForge.
4. **PhotoDoor** — Straight off an example card, with collision and free movement exposing every single-view geometry mistake.
5. **SplatterHouse** — Slicing a panorama gives known camera rotations, not new viewpoints; high PSNR on synthetic views proves nothing about walking around.

## 2. **Merge**
**Nomad: Pull the Plug** — A budgeted runner trains a visual LoRA on Vast, survives the deliberate destruction of its first instance, and finishes on a replacement while the same fixed-seed image grid keeps evolving.

Use **SD1.5 and a self-generated geometric poster dataset** with a distinctive palette and layout. Keep Nomad’s visual progression and Lab $6’s runner. Cut the globe, from-scratch training, and multi-hop marathon.

**Four hardest parts:** (1) select a compatible host under a price cap using a short throughput probe; (2) persist adapter, optimizer, RNG, and data position off-host, committing only after hash verification; (3) detect destruction and resume automatically from the committed step, reporting any replayed work; (4) reconcile the run ledger against available Vast billing and show any discrepancy.

**45-second video:** **0–5:** Show the finished poster grid, then hard-cut to the base model’s grid: “I killed the GPU that was training this.” **5–15:** Show the fixed seeds evolving and the checkpoint committing. **15–30:** Destroy A on camera; show B load the matching hash and advance the step counter. Label the time compression. **30–45:** Show resumed vs. uninterrupted results, recovery time, and the receipt; end on the replay and repo links.

**Eval:** Rows: base, uninterrupted LoRA, killed/resumed LoRA. Columns: optimizer steps, palette/layout pass rate on 20 fixed held-out prompt/seed pairs, committed step/hash match, steps replayed, recovery time, active GPU minutes, billed cost.

**Cost:** ≤$4 compute (10 rented hours at ≤$0.40/h), ≤$2 ancillary. Target ≥75 minutes of logged active GPU work.

## 3. **Kill test**
By hour three, get **8 fixed-seed pairs**, with **≥6 adapted outputs passing both predeclared palette/layout checks and ≥4 more passes than base**. Destroy A after a verified checkpoint. B must match its hash and complete **10 optimizer steps within 10 minutes**, with no manual action after destruction. Miss the visual gate: swap in a deterministic synthetic shape-to-edge fine-tune. Miss the recovery gate: use a preselected replacement offer and retest automatic resume; cut shopping before cutting recovery.

## 4. **Vote**
I vote for: **Nomad: Pull the Plug**. **Yes** to Glass City if outvoted and it passes its visual gate: the real host kill still distinguishes it from the example-card crowd.