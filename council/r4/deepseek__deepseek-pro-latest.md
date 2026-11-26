1. **Ranking**  
1) Nomad — fatal weakness: raw image training may not reach legible cats on $10/3 days.  
2) Neural Diorama — fatal weakness: rendered JSON scenes can look toy-like; synthetic dataset eats time.  
3) Glass City — fatal weakness: single-image disocclusion tears easily; fixed camera only.  
4) SplatterHouse — fatal weakness: crowded example-card space and brittle COLMAP/3DGS for one builder.  
5) PhotoDoor — fatal weakness: direct Vast example card, compounded pipeline risk, low originality.

2. **Merge**  
**Title: Nomad: The Model with No Home**  
One sentence: A budgeted agent trains a small image model from noise on the cheapest Vast GPUs, survives a live kill, resumes from off-box checkpoints across hosts, and returns a reconciled receipt — all replayed on one globe.  
Hardest parts: exact-resume trainer across heterogeneous GPUs/hosts; probing and selecting hosts by measured it/s and upload speed; unattended kill/resume; matching single-host quality and reconciling ledger to Vast billing.  
Video beats: (0–5) command, noise grid, dark globe; (5–15) probes/rejections, one host lights up, blobs appear; (15–30) live destroy, hop arc, timelapse with FID curve and no seams; (30–45) crisp cats, receipt, control row, repo.  
Eval table: rows FID/KID, recognizable samples, kill-to-first-step, post-resume loss delta, checkpoint upload, ledger delta; columns Nomad, single-host control, pass threshold.  
Cost: $6.50 total — kill test $0.50, main run $2, control $1.50, re-run $1.50, probes/storage $1.

3. **Kill test**  
One RTX 3090, 45 GPU-min training, 3 scripted kill/resume cycles. Pass: ≥12/16 recognizable cat samples; median kill-to-first-step ≤6 min; post-resume loss within 5% of pre-kill 200-step mean; checkpoint upload ≤60 s; ≥2/3 cycles need no manual intervention.  
Fallback: quality fails → SD1.5 style LoRA fixed-seed morph; lifecycle fails → ship Lab $6 with an SVG-icon fine-tune instead of translation.

4. **Vote**  
I vote for: Nomad.  
If outvoted, yes to Neural Diorama: it is cheap, browser-visual, and avoids the photo/splat pile-up, but it likely scores lower on ambition unless the eval is razor sharp.