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