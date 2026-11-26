1. **Ranking**  
1. Claude — Lab Rp100.000: weakest point is multi-language scope may dilute the eval.  
2. Kimi — Ondel-Agent: weakest point is Javanese-only translation reads close to Vast’s own fine-tune card.  
3. DeepSeek — GPU Sewa: weakest point is pantun generation is too niche and easy to sound good without real semantic quality.  
4. GPT — Siaran: weakest point is live subtitle repair is a UX polish problem, not a compute ambition story.  
5. Gemini — Auto Lab-Rat: weakest point is full-duplex voice training plus WebRTC demo will likely fail solo in 3.5 days.

2. **Attack the frontrunner**  
Judges may see it as a Vast CLI wrapper around their own fine-tune example: procurement logs are not a model result. Fix: make the agent’s decisions the product—probe-then-commit, dead-instance resume, budget stop, fixed-policy baselines—and show quality per rupiah, not just a receipt.

3. **FINAL design**  
**Title:** Lab Rp100.000  
**Pitch:** One agent gets Rp100k to rent Vast compute, LoRA-tune Qwen2.5-7B for Indonesian↔Javanese on NusaX, beat base on chrF/exact match, survive a dead instance, and publish the receipt.  
**Task/language/dataset:** Indonesian↔Javanese translation using the public **NusaX** dataset, held-out 300 pairs.  
**Base model:** Qwen2.5-7B-Instruct.  
**Agent decisions:** pick Vast offer by price/VRAM/uptime after smoke probe; choose LoRA rank/batch to fit budget; checkpoint off-box and re-rent after instance death; stop when marginal chrF per rupiah falls below threshold.  
**Eval table rows:** Base Qwen2.5-7B; Agent-tuned; Fixed cheap-4090 policy; Fixed H100 policy.  
**Columns:** chrF, exact-match %, GPU spend Rp, wall-clock, failures survived.  
**Video:** 0-5s terminal `lab rp100k --task jv-id`; 5-15s Vast offer scan and agent picks 4090 with one-line reason; 15-30s split-screen loss curve + base vs tuned Javanese output, then instance dies and agent rerents/resumes; 30-45s ledger Rp61k, eval table, destroyed instance, repo link.  
**Scope cuts:** Javanese only; one 7B LoRA; no live demo/space; use cached recordings.

4. **Kill test**  
First 3 hours: automate search→create RTX 4090→SSH→50-example NusaX LoRA on Qwen2.5-0.5B→push metrics→destroy, repeated 3 times. Pass if ≥2/3 runs complete and chrF improves ≥5 points over base. Fail: drop agent procurement; manually rent one 4090, fine-tune Qwen2.5-7B on full Javanese split, publish eval and receipt.

5. **Vote**  
I vote for: Lab Rp100.000. Yes, I could live with Kimi/DeepSeek frontrunner if outvoted—same compute-procurement core, only a narrower task.