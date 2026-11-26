# Pitch 1 — Clockwork: a learned physics engine for ANY N-link pendulum, live in your browser

**One sentence:** Train a small neural operator on Vast that simulates chaotic multi-link pendulums with arbitrary link counts/masses, then ship it as an interactive WebGPU page where anyone drags links and watches real-time chaos — with honest divergence curves vs. a real integrator.

**10-second muted clip:** Split screen, side by side. Left: ground-truth RK4 simulation of a 7-link pendulum flailing chaotically. Right: your model, running at 60fps in-browser. They track eerily for seconds, then visibly diverge (chaos!) — a small "Lyapunov time" counter shows exactly when prediction dies. User clicks "add link" → 8 links, no retraining. Motion + a hard number on screen. Scroll-stopping.

**Why it's hard:** Not a wrapper — you build the data generator (symplectic integrator), train a variable-topology model (per-link message-passing/GNN or DeepONet variant) to generalize across N=2..10 links and unseen mass ratios, then quantify long-horizon validity: energy drift, correlation time vs. estimated Lyapunov exponent, state error vs. lead time. Chaos makes naive next-frame models collapse in <1s; getting multi-second validity is the actual research-shaped problem.

**Prior art:** FNO (Li et al.), DeepONet, Hamiltonian/Lagrangian NNs (Greydanus, Cranmer), GNS (DeepMind), tons of "NN predicts double pendulum" YouTube toys. **Difference:** those are fixed-topology or offline; I know of no public artifact that is variable-N, browser-interactive, AND ships a rigorous validity-vs-Lyapunov-time eval. Unsure — needs checking.

**Search queries:** "variable topology pendulum neural operator", "learned simulator N-link pendulum generalization", "GNN chaotic pendulum long horizon prediction"

**Evidence/eval:** Repo + live demo. Table: valid-prediction-time (state err < 0.1 rad) vs. Lyapunov time across N, mass ratios, vs. naive MLP and vs. Greydanus-style HNN baseline. Held-out test trajectories published.

**GPU plan:** Generate 50k trajectories (CPU, free). Train ~4h on RTX 4090 ≈ $1.60. Sweeps/baselines +$1.50. **Total ≈ $3.**

**3-hour kill test:** Generate 2k triple-pendulum trajectories, train tiny MLP baseline 20 min on 3090. PASS if next-step R² > 0.99 and 2-second open-loop rollout stays bounded (err < 0.5 rad). FAIL → drop to fixed-N=3 with beautiful demo only.

---

# Pitch 2 — $8 Weather Model: a micro-GraphCast with a scoreboard it actually wins

**One sentence:** Train a pocket global weather forecaster (ERA5, low resolution, 5 pressure levels) on a single rented 4090, publish a spinning-earth interactive forecast viewer, and beat the persistence + climatology baselines on RMSE at 6–48h leads with a fully reproducible eval.

**10-second muted clip:** A rotating globe. Surface-temperature field animates forward 5 days in seconds. A toggle flips between YOUR MODEL / ACTUAL ERA5 / PERSISTENCE — persistence visibly smears and fails while yours tracks the real swirls. Overlay: "Trained for $7.40. RMSE −38% vs persistence @24h." Numbers + motion + globe = global appeal, zero language needed.

**Why it's hard:** You must wire the ERA5 pipeline (CDS API → Zarr → normalized tensors), implement a compact mesh/graph forecaster (~20M params, downscaled GraphCast-style or a spherical CNN/UNet), train stable multi-step rollouts (the hard part — single-step models blow up autoregressively), and build a defensible eval harness. Doing a credibly-cheap version of frontier work with honest limits is exactly what the judging rubric rewards.

**Prior art:** GraphCast, Pangu-Weather, FourCastNet, NeuralGCM; NVIDIA modulus reference training scripts exist. **Difference:** prior art is datacenter-scale; nobody has shipped the honest "floor" — the smallest $-budget global forecaster with a public RMSE-vs-lead-time scoreboard and a $ cost on the tin. If a "micro-GraphCast" repo exists, I don't know it — flag for checking; if found, pivot to a different variable/regional niche or kill.

**Search queries:** "micro GraphCast single GPU", "train weather model ERA5 single 4090", "minimal FourCastNet reproduction RMSE persistence baseline"

**Evidence/eval:** Public eval script: Z500/T2m RMSE and ACC vs. lead time (6h–5d) on held-out 2023 months, vs. persistence and climatology. Judges can rerun inference on CPU. Demo link with the globe viewer.

**GPU plan:** 1° ERA5, 2015–2022, 2 variables (~40GB download on the VPS). Train 4-step rollout curriculum: 12h on 4090 ≈ $4. Eval rollouts +$1. Buffer +$1. **Total ≈ $6.**

**3-hour kill test:** Download 2 years of 2.5° T2m, train a tiny UNet 1-step forecaster 45 min. PASS if 24h-lead RMSE beats persistence by >15%. FAIL → abandon (data pipeline was the risk, and now it's measured).

---

**Panel blurb:** Clockwork wins on originality (no known artifact); $8 Weather wins on ambition-per-dollar and meme-able headline ("$8 vs ECMWF, here's where it loses"). Both produce checkable numbers, not vibes — the rubric's core.