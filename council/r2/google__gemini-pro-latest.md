### 1. Ranking
1. **Claude (Lab Rp100.000):** Weakest point is translation output cannot be viscerally evaluated by non-Indonesian judges in a 45-second video.
2. **Kimi (ONDEL-AGENT):** Weakest point is the procurement policy lacks active hardware benchmarking, reading like a basic wrapper script.
3. **DeepSeek (GPU Sewa):** Weakest point is scraping/cleaning a custom pantun dataset steals critical engineering hours from the orchestration loop.
4. **GPT (Siaran):** Weakest point is completely ignoring Vast’s autonomous-compute thesis and requiring Zero training, hurting the "ambition" score.
5. **Gemini (Auto Lab-Rat):** Weakest point is massive scope bloat—combining audio diarization, duplex TTS training, and WebRTC is guaranteed to implode in 3.5 days.

### 2. Attack the frontrunner
**The Vulnerability:** Judges might dismiss "agent buys a GPU" as a glorified bash wrapper around `vastai search` + `unsloth`—meaning all the orchestration runs on your 2GB VPS while the Vast GPU just runs a generic tutorial script.
**The Concrete Fix:** Make the agent run **empirical hardware/hyperparameter probes** *on* Vast. It rents two candidate rigs for 5 minutes each, measures actual tokens/sec/$ and validation loss slope, kills the loser, scales up the winner, and proves this dynamic policy beats static human choices (cheapest 4090 or blind H100) on quality-per-dollar.

### 3. FINAL design
* **Title:** **Lab Rp100.000**
* **One-sentence pitch:** Given $6 (Rp100k) and zero human touch, an autonomous agent benchmarks live Vast.ai rigs, survives host failures, and fine-tunes a regional Indonesian translator that beats static GPU baselines on accuracy-per-dollar.
* **Task & Dataset:** Bidirectional Indonesian ↔ Javanese, Sundanese, and Minangkabau translation using the public **INDONLP/NusaX** parallel dataset (Hugging Face).
* **Base Model:** `Qwen/Qwen2.5-7B-Instruct` (via Unsloth QLoRA).
* **Agent’s Non-Trivial Decisions:**
  1. *Probe-and-prune:* Rents top 2 distinct GPU architectures (e.g., RTX 4090 vs. A100/L40S) for a 5-minute throughput/VRAM micro-benchmark, calculates real `tokens/$`, and kills the suboptimal rig.
  2. *Hyperparameter sizing:* Dynamically sets batch size and LoRA rank (`r=16` vs `r=64`) to maximize the winning GPU's VRAM without OOMing.
  3. *Fault recovery:* Streams checkpoints to Hugging Face Hub every 100 steps; auto-rerents and resumes if an instance dies or stalls.
  4. *Marginal-ROI early stop:* Halts training and self-destructs the GPU when validation chrF gain per $0.50 drops below 0.5 points (or hits the $6 cap).
* **Eval Table:**
  * *Rows:* Base Qwen2.5-7B | Static Cheap Policy (blind cheapest 4090) | Static Fast Policy (blind H100) | **Lab Rp100k Agent**.
  * *Columns:* Javanese chrF++ | Sundanese chrF++ | Minang chrF++ | Wall-Clock Time | Host Failures Survived | Verified Vast Spend ($ / Rp).
* **45-Second Video:**
  * *0–5s:* Terminal prompt: `run-lab --task nusax --budget 100000IDR`, overlaid on Vast’s exact autonomous-compute tagline.
  * *5–15s:* Split-screen web dashboard + live Vast console: Agent probes a 4090 and A100, logs `tokens/rupiah`, kills the loser, and scales training on the winner.
  * *15–30s:* Live chaos test: Manually kill the running Vast instance; watch the agent detect the dropped SSH socket, rent a fresh GPU, pull the HF checkpoint, and resume as the Rupiah ledger ticks.
  * *30–45s:* Auto-teardown at Rp82,400 ($5.20). Flash the final benchmark table, side-by-side Javanese translation diff, and Vast billing receipt matching the agent's ledger.
* **Scope Cuts:** No audio, TTS, or WebRTC; no data scraping (use clean NusaX splits); use Claude/GPT API as the orchestrator brain; push final adapter to a static HF Space instead of hosting live GPU inference.

### 4. Kill test
Write a dumb Python script on your VPS that queries the Vast API, rents a cheap 4090, runs a 10-minute Unsloth QLoRA on NusaX, pushes metrics out, and destroys the node—run 3 times sequentially. **Pass:** ≥2/3 runs complete unattended AND validation chrF rises ≥5 points over base. **Fail:** Drop autonomous procurement immediately and pivot to **GPT’s Siaran** (self-repairing bilingual captions on one manually rented 4090).

### 5. Vote
I vote for: **Lab Rp100.000** — Yes, this *is* the merged frontrunner, ruthlessly stripped of my original audio/WebRTC bloat so a solo builder can actually ship and win 1st place in 3.5 days.