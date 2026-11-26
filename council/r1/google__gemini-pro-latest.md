### 1. Kill list
* **Fake Movie Trailer / AI Short Film:** Half the entries will be stitched video-gen clips; zero technical depth and judges already showcased a $44 film.
* **Open Models Battling in Chess/ Games:** Overdone hackathon trope; visually boring on X unless you spend 3 days on 3D graphics instead of AI.
* **Photos-to-3D Scene (Gaussian Splatting):** Trivial wrapper around existing repos (`nerfstudio`); fails the "ambition and difficulty" test.
* **Generic LoRA Fine-Tune + Eval:** Vast already highlighted an $11 31B LoRA; running `axolotl` on an existing HF dataset looks like a tutorial, not a win.

### 2. Your pitch
* **Title:** **Auto Lab-Rat: The Self-Compute-Procuring Indonesian Voice Agent**
* **What it does:** An autonomous agent living on your 2GB VPS that takes a target Indonesian regional dialect (e.g., Javanese-accented Indonesian), uses the Vast API to rent its own GPUs, scrapes/cleans audio data, fine-tunes an open-source full-duplex voice model, evaluates itself, tears down the training rig, and deploys itself onto a cheap inference GPU for a live voice call.
* **Why it is hard:** Combines autonomous infrastructure orchestration (Vast’s core thesis) with low-resource speech processing and sub-500ms WebRTC streaming—all triggered with one command.
* **The "wow" shot:** Split-screen 45s video: Left side shows terminal logs + Vast dashboard dynamically spinning up an H100, training loss dropping, and spinning down to an RTX 4090. Right side shows you immediately calling the newly birthed agent on your phone, interrupting it mid-sentence in rapid colloquial Indonesian (*bahasa gaul*), and getting instant, culturally accurate banter back.
* **Reused vs. Built:** *Reused:* Open-weights TTS/speech base (e.g., Kyutai Moshi, CosyVoice, or Whisper+Llama-3-8B+Parler-TTS), `yt-dlp`, Vast CLI. *Built:* The autonomous Vast procurement state-machine (bid, mount, train, eval, migrate, destroy), automated podcast audio diarization/cleaning pipeline, and WebRTC interruption handler.
* **Eval / Evidence:** Automated benchmark chart in the repo comparing Base vs. Fine-tuned model on Word Error Rate (WER), Speaker Similarity (WavLM cosine similarity), and Vast cost-efficiency ($/WER point reduced), plus the live public phone/web link.
* **GPU plan:** 
  * Data prep (Whisper-large-v3 + Demucs): 1x RTX 4090 for 4h (~$1.60).
  * Training/Fine-tuning: 2x H100 (or 1x H100) for 8h (~$16.00).
  * Iterating/Debugging + Live Demo Hosting (48h over judging): 1x RTX 4090 (~$20.00).
  * **Total:** ~$38.

### 3. Feasibility
* **Day 1:** Build the Vast API orchestrator on your VPS (rent, SSH-exec, rsync, destroy) and test the audio scraping/ASR transcription pipeline on 2 hours of Indonesian YouTube podcasts.
* **Day 2:** Run full data pipeline (20h audio) and execute the fine-tuning script autonomously via the orchestrator on an H100; run automated WER/similarity evals.
* **Day 3:** Build the lightweight WebRTC web UI (your web/DeFi frontend skills shine here) deployed automatically to a rented 4090; test real-time interruption.
* **Day 3.5:** Record the split-screen X video, polish the GitHub repo/write-up detailing failure modes and GPU $/hr math, post by afternoon.
* **Biggest Risk & Day-1 Kill Test:** *Risk:* Fine-tuning an end-to-end duplex model (like Moshi) breaks or OOMs in undocumented ways. *3-Hour Kill Test:* Rent 1x H100 manually right now ($6 max) and run a dummy 50-step fine-tune + WebRTC inference of your chosen speech repo. If dependencies/CUDA hell block you past hour 3, switch to modular (Whisper + Qwen + XTTS/Fish-Speech).

### 4. Fallback
**Autonomous TTS Foundry:** Drop the real-time duplex voice chat. Keep the exact Day-1 Vast self-provisioning agent and audio scraper, but output a static Web UI where judges type Indonesian text and compare Base vs. Self-Trained TTS audio side-by-side, accompanied by an automated eval report.

### 5. Edge
You directly build Vast's literal brand slogan (*"where AI agents autonomously design, procure, and optimize their own compute"*), which 99% of entrants will ignore—giving Vast's marketing team an instant retweet. Pairing your systems/web background with colloquial Indonesian (*Bahasa Gaul*) makes the model genuinely novel, avoiding English benchmarks saturated by big labs, and gives you native-speaker speed in curating high-signal data and filming an undeniable live demo.