You sit on a 5-member AI design panel (GPT, Gemini, Kimi, DeepSeek, Claude) helping one solo builder pick the project most likely to WIN 1st place in a contest. Be blunt and concrete. No hedging, no generic lists.

# Contest: Vast.ai Fall 2026 Showcase
- Build something NEW (started on/after Nov 4, 2026) on a rented Vast.ai GPU. Model, app, agent, game, film, tool: anything.
- Must use at least 1 GPU-hour on the builder's Vast account (idle time does not count; more usage does not help scoring).
- DISQUALIFIED categories: mining, ANYTHING CRYPTO, adult content.
- Submission = a public post on X with @vast_ai and #BuiltOnVast: screenshots or short video showing it working, what it does, what was built vs reused, demo or repo link.
- Judging (judges pick all 3 prizes): ambition and difficulty, functionality, originality, craft and sharing. "Show what was hard, how you got it working, what makes your approach interesting. Give people enough evidence to understand the result and its limits." A useful write-up or repo helps.
- Prizes: $1,000 / $500 / $200 cash + $100 credits each.
- Vast's own example cards: world model (type a sentence, walk around inside it), full-duplex interruptible voice assistant, fine-tune a narrow skill and beat the base model with an eval, a watchable multi-agent team, open models battling inside a game, photos to 3D scene, music model trained on your own sound, trailer for a movie that does not exist. Their "already built" examples: a 45-second film from open models ($44), a 31B LoRA fine-tune ($11), a Turkish TTS model (<10 h training).
- Vast brands itself as "the infrastructure layer where AI agents autonomously design, procure, and optimize their own compute".
- First showcase they have run; ~113K views on the announcement, so expect dozens to low hundreds of entries, many of them the example cards above.

# Builder constraints
- Solo builder in Indonesia, fluent Indonesian + English, background in DeFi/web apps (crypto is off-limits for this contest). Builds with AI coding agents (Claude Code) on a small VPS (2 GB RAM, no GPU) that can drive the Vast CLI/API.
- Time left: about 3.5 days from now (Thu Nov 26) to the deadline Sun Nov 29 23:59 PT. Includes building, GPU runs, demo video and write-up.
- GPU budget: realistically $20-60 total on Vast (RTX 4090/5090, A100, H100 are available; 4090 ~ $0.3-0.5/h, H100 ~ $2/h).
- Has an X account to post from; not a big following.
- Demo hosting: can run a temporary public endpoint from the rented GPU or a Hugging Face Space.

# Round 1 answers from all 5 panelists

## Panelist GPT

1. **Kill list**:
- **Generic voice assistant:** Interruptions are impressive once; expect several demos with the same “wait, actually…” moment.
- **Prompt-to-world explorer:** You’ll spend the weekend fighting scene consistency and submit a camera fly-through instead of a world.
- **Open-model movie trailer:** You’re competing against people who edit for a living, and a polished montage hides what you built.
- **Multi-agent office:** Five bots talking in panels is not evidence that five bots did better work.

2. **Your pitch**: **Siaran — The Live Subtitle Repair Desk**

Turn messy Indonesian–English livestream audio into captions that appear immediately and visibly repair themselves as later words clarify names, numbers, and negations.

**Why it’s hard:** Fast captions and accurate captions want different amounts of context. Your engine has to decide which words are safe to lock, which to revisit, and how to fix them without making the whole line jump.

**Wow shot:** Run one uncut, original mock livestream side by side with plain streaming Whisper. The speaker says “lima belas—eh, lima puluh” amid cross-talk. Siaran shows the correction in place while the rest of the line stays still. Then replay a separate code-switching moment where Siaran recovers a name the baseline missed. Keep both outputs and their latency clocks on screen.

**Reused vs. built:** Reuse Whisper inference and voice activity detection. Build the rolling-window decoder controller, timestamp-aligned patching, a two-pass stability rule, the replay UI, and the bilingual test set. No training and no glossary containing held-out answers.

**Proof:** Record and annotate 24 original clips; reserve 16 for a frozen test. Compare against fixed-window streaming with the same model, hardware, and first-caption target. Publish the clips, outputs, and scores: first-caption latency, time to stable text, committed words rewritten, and exact-match accuracy on tagged names, numbers, and negations. Show one failure in the video.

**GPU:** One Vast RTX 4090 for 12–18 active GPU-hours of decoding sweeps, benchmark replays, and demo runs. At the quoted rate, roughly **$4–9 in GPU rental**; budget $20 including retries and extras. Log active runs.

3. **Feasibility**:
- **Day 1:** Rent the 4090, get real-time replay working, record eight dev clips, and build the baseline plus one overlapping-window repair pass.
- **Day 2:** Add timestamp-aligned patching and word locking. Record and annotate the held-out clips before the final policy is frozen.
- **Day 3:** Run the frozen benchmark. Ship a browser demo with cached, synchronized replays so judges don’t need your GPU to be online. Record the uncut comparison.
- **Day 3.5:** Publish the repo, benchmark table, and 45-second video; verify public links and post with `@vast_ai` and `#BuiltOnVast` before the PT deadline.

**Biggest risk:** Extra context doesn’t fix enough real errors to justify the moving text. **Three-hour kill test:** On the eight dev clips, compare short-window streaming with a second decode using three more seconds of audio. Switch if the second pass doesn’t recover at least three baseline-missed tagged items with no more than one regression, or if initial captions can’t appear within two seconds of speech onset on at least six clips.

4. **Fallback**: **Siaran Replay — a bilingual caption benchmark you can watch.** Reuse the recordings, annotations, and decoder. Drop live repair; build a shareable error player comparing two Whisper model sizes on names, numbers, and negations, with clickable audio and a measured speed–accuracy tradeoff on Vast.

5. **Edge**: You can write, perform, and judge natural Indonesian–English code-switching yourself. The local angle isn’t a translated UI: it’s a benchmark with speech patterns that an English-only builder would miss, delivered in a replay judges can verify without speaking Indonesian.

## Panelist Gemini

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

## Panelist Kimi

## 1. Kill list

- **"Type a sentence, walk around a world"** — Vast's own card; 10+ people will ship worse copies of WorldGen demos. You can't beat the example the sponsor already showed.
- **45-second AI film / fake movie trailer** — zero eval, purely taste-judged, and every film-school hobbyist enters these. Craft bar is brutal.
- **Full-duplex voice assistant** — latency debugging on rented GPU + mic streaming in a 30s video reads as "demo of existing libs," not difficulty. Judges will ask "what did *you* build?"
- **Multi-agent chat teams "watching them work"** — crowded, unverifiable, and screenshots of agents talking prove nothing.
- **Generic LoRA fine-tune with vibes** ("it feels better!") — no eval = no functionality score. This is the most common losing entry.

## 2. Your pitch

**Title: ONDEL-AGENT — an AI that buys its own GPU on Vast, trains itself, proves it, and returns the receipt.**

One agent, given one command ("make a model that translates Indonesian↔Javanese better than Qwen3-8B base, under $30"), that: queries the Vast marketplace API, selects an instance by price/VRAM, provisions it, builds a Javanese training set (OSCAR/SEACrowd/ID-village data), LoRA-fine-tunes Qwen3-8B, runs a fixed 300-pair held-out eval against base, then self-destructs the instance and publishes a cost receipt + scoreboard to a repo.

- **Why it's hard:** this is literally Vast's stated mission — "agents autonomously design, procure, and optimize their own compute" — demonstrated end-to-end with real money, real failure handling (SSH retries, spot interruptions, budget guardrails), and a measurable result. Nobody else will attempt the procurement loop.
- **Wow shot (video):** terminal timelapse — agent logs "scanning 4,100 offers… renting RTX 4090 @ $0.34/h… training… base BLEU 12.4 → tuned 21.7… instance destroyed. Total spend: $8.12." Split-screen with the live Vast console showing the instance appear and die.
- **Reused vs built:** reused — Qwen3, Unsloth/Axolotl, SEACrowd data, sacreBLEU. Built — the procurement-orchestration agent (budgeting, instance selection heuristics, retry/kill logic), the eval harness, the receipt/report generator.
- **Evidence:** pinned repo with full agent logs, eval JSONs (base vs tuned, same prompts), Vast billing screenshot matching the receipt. Hard numbers, no vibes.
- **GPU plan:** 2× RTX 4090 runs (~6h + 4h buffer) ≈ $6; one H100 "does scale help?" run 2h ≈ $4. Total < $20.

## 3. Feasibility

- **Day 1:** Vast CLI/API automation: search→create→SSH→run nvidia-smi→destroy, from the VPS, fully scripted. Then Unsloth Qwen3-8B LoRA smoke run (500 steps).
- **Day 2:** Javanese dataset build + frozen eval set; agent orchestration loop with budget cap and retry logic; first full autonomous run.
- **Day 3:** Second full run end-to-end untouched (this is the video take); eval both models; write the repo/README.
- **Day 3.5:** Record 45s video, post on X, submit.
- **Kill test (first 3 hours):** can the VPS script rent an instance and get `nvidia-smi` output back via API, then destroy it? If Vast's API/SSH automation fights you past hour 3, drop the agent layer and go to fallback.

## 4. Fallback

**"Jawa-Bench"**: skip procurement, manually rent one 4090, ship the fine-tune + eval + receipts alone (~$8). It's Vast's own "beat the base model with an eval" card, executed with an underrepresented language — still a top-10 entry, and every day-1 artifact (data, harness, training script) transfers directly.

## 5. Edge

Double edge, both cheap: (1) **Indonesian/Javanese data** — originality judges can't get from English fine-tunes, and it signals "built from somewhere real"; (2) **the agent-buys-compute loop is Vast's own brand thesis** — judges at Vast will see their marketing tagline actually working in a submission. That's the entry they put on the homepage.

## Panelist DeepSeek

**1. Kill list**  
- World models / text-to-3D: expensive, janky under time pressure, and heavily attempted by contestants following the example card.  
- Full-duplex voice assistant: listed example; latency, interruption polish, and demo reliability are too risky solo in 3.5 days.  
- Generic “fine-tune a narrow skill and beat base model” in English: explicitly in Vast’s examples, so it will be crowded and hard to differentiate.  
- Watchable multi-agent team: flashy but often shallow; hard to prove real difficulty beyond log streaming.  
- Movie trailer from open models: cheapest/easiest, will flood the field, low originality.

**2. Your pitch**  
**Title:** *GPU Sewa: one prompt rents a Vast 4090, fine-tunes a Bahasa Indonesia pantun model, serves it, then tears down.*  
**What:** A CLI agent on the 2 GB VPS uses the Vast API to rent a GPU, LoRA-fine-tune Qwen2.5-7B on curated Indonesian pantun (traditional four-line verse), serve a public demo, and shut the GPU down.  
**Why hard:** Not just a training script. It requires autonomous compute procurement, SSH setup, failure handling, a custom linguistic validator, and real cost control—all in 3.5 days.  
**Wow shot:** Screen-record the VPS: user types `buat model pantun < $10`. Logs show Vast rental, SSH, training, eval. Then side-by-side base vs fine-tuned model generating a pantun with perfect a-b-a-b rhyme and syllable count, with a scorecard.  
**Reused vs built:** Reuse Qwen2.5-7B-Instruct, Unsloth, Vast CLI, HF Space. Builder contributes the agent loop, Vast API error handling, dataset pipeline (~1,500 cleaned pantun), phonetic rhyme/syllable validator, eval harness, and cost tracker.  
**Eval:** Held-out 200 pantun. Fine-tuned target ≥80% strict validity vs base ≤20%. Show logs and cost.  
**GPU plan:** RTX 4090, 4–6 hours, ~$2–3. H100 fallback if 4090 unavailable.

**3. Feasibility**  
- **Day 1:** Scaffold agent on VPS; get Vast API rent/SSH working. **Day-1 kill test:** within 3 hours, programmatically rent a 4090, SSH in, run `nvidia-smi`, and copy a file. If that fails, switch to manual rental and use the agent only for training/eval.  
- **Day 2:** Build dataset and validator; generate/clean 1,500 pantun; run LoRA fine-tune on 4090.  
- **Day 3:** Evaluate, build HF Space Gradio demo, record video, write X post with logs/cost.  
- **Day 3.5:** Debug buffer, submit before deadline.  
**Biggest risk:** Vast API/SSH automation friction. Day-1 kill test directly validates it.

**4. Fallback**  
Indonesian TTS voice clone using the same day-1 Vast rental work: fine-tune XTTS-v2 on a 30-second Indonesian voice sample, serve as public demo. Lower ambition, still local and functional.

**5. Edge**  
Local angle: Indonesian pantun is culturally specific and under-represented; judges will see very few non-English entries this strong.  
Vast-specific angle: the project literally demonstrates an AI agent autonomously renting Vast compute—directly matching Vast’s brand. Include cost breakdown and CLI logs as craft evidence.

## Panelist Claude

## 1. Kill list
- **Crypto trade-intent parser (the current plan in this repo)**: disqualified outright, since anything crypto is banned. Drop it today.
- **Plain "fine-tune X, beat the base model"**: it is Vast's own example card, and they already showed a 31B LoRA for $11. Dozens of entries will look identical.
- **AI film or trailer**: judged on taste, crowded by people with real video skills, and Vast already has a $44 film.
- **Full-duplex voice assistant or world model**: too much for 3.5 days solo; you would ship a wrapper around someone else's repo with a laggy demo.
- **TTS for language X**: the Turkish TTS already exists, so an Indonesian one reads as a copy.

## 2. Your pitch
**"Lab Rp100.000": an agent that buys its own compute.**

Give it a goal and a Rp100k (~$6) budget. It shops the Vast marketplace, rents, fine-tunes, evaluates, decides whether more spend is worth it, and destroys everything, with no human touch.

- **Task it is given**: make a small Qwen translate Indonesian to and from Javanese, Sundanese and Minangkabau, using the NusaX parallel data.
- **Why it is hard**: the marketplace is hostile, with hosts that never boot, slow disks and price changes. The agent must probe throughput on a 5-minute run, pick model size, LoRA rank and GPU by predicted quality per rupiah, checkpoint off-box, survive dead instances, and stop when marginal gain falls below cost.
- **Wow shot**: one dashboard, sped up, showing:
  - the offers table and the agent's one-line reason for its pick;
  - a rupiah ledger ticking beside the loss curve;
  - one instance dying and the agent re-renting and resuming;
  - a Javanese sentence, base output versus tuned output;
  - "instance destroyed, spent Rp61.400".
- **Reused**: Qwen, PEFT, NusaX, the Vast CLI, and an API LLM as the agent's brain (say so plainly).
- **Built**: the procurement and decision policy, probe-then-commit logic, failure recovery, the ledger, the dashboard and the eval harness.
- **Evidence**:
  - agent versus two fixed policies (always the cheapest 4090, always an H100) at the same budget: chrF on the held-out test set, dollars spent, wall-clock time, failures survived;
  - the full decision log and a ledger reconciled against Vast billing, in the repo;
  - stated limits: few runs, small test set, closed-model brain.
- **GPU plan**: about 30 hours of 4090 (~$12-15), about 3 hours of H100 for the baseline (~$6), plus buffer, for roughly $30-40 total.

## 3. Feasibility
- **Day 1**: Vast account and API key in the first hour (this blocks everything). Build the rent, train, push, destroy loop and the chrF harness, then run the kill test.
- **Day 2**: the agent policy (probe, choose, budget stop, recovery) and the ledger. First full autonomous runs overnight.
- **Day 3**: baseline policies, three agent runs, the dashboard and the results table.
- **Day 3.5**: record the video, write the README and post. Submit 6 hours early.

**Biggest risk**: unattended instance lifecycle is too flaky to finish runs.

**Kill test (first 3 hours)**: a script with no agent runs search, create, a 10-minute LoRA on Qwen 0.5B, metrics pushed out, and destroy, three times in a row. Switch to the fallback if either check fails:
- fewer than 2 of the 3 runs finish untouched;
- the 10-minute LoRA lifts chrF by less than 5 points over base, meaning the task has no headroom.

## 4. Fallback
**"Qwen Nusantara"**: one hand-driven fine-tune on the same data with the same train and eval scripts, a per-language chrF table against base, and a Gradio Space. It is a crowded category, but the local languages make it distinct, and it costs under $10.

## 5. Edge
- **Vast angle**: the judges work at a company whose tagline is "agents autonomously design, procure, and optimize their own compute". This entry is that sentence running on their marketplace with receipts. Quote the tagline in the post.
- **Local angle**: the budget is in rupiah, and the languages have tens of millions of speakers but are handled poorly by small base models. The before-and-after is obvious even to judges who cannot read Javanese, and almost no other entrant can check the outputs by eye.

# Task (round 2): reach consensus, max ~550 words, use exactly these sections
4 of 5 pitches converged on "an agent that procures its own Vast compute, fine-tunes on an Indonesian low-resource language task, proves it with an eval and a cost receipt". GPT pitched live self-repairing Indonesian-English captions instead.
1. **Ranking**: rank the 5 pitches 1-5, one line each naming its weakest point.
2. **Attack the frontrunner**: the strongest reason judges might NOT give the agent-procures-compute idea 1st place, and the concrete fix.
3. **FINAL design** (the one the panel should agree on; merge ideas where it helps): title; one-sentence pitch; the exact task/language and dataset (name a real public dataset); base model; the agent's decisions that make it non-trivial (max 4); the eval table rows and columns; the 45-second video shot by shot (0-5s, 5-15s, 15-30s, 30-45s); scope cuts for a solo builder in 3.5 days.
4. **Kill test**: the one test in the first 3 hours, with pass/fail numbers, and what to switch to if it fails.
5. **Vote**: one line, "I vote for: <title>", and whether you could live with the frontrunner if outvoted (yes/no + why).
