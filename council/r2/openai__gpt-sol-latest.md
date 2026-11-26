## 1. **Ranking**
1. **Claude — Lab Rp100.000:** Best contest hook; weakest point is trying to prove a compute optimizer while training six translation directions.
2. **GPT — Siaran:** Best visual demo; weakest point is that extra context may not fix enough errors to justify moving captions.
3. **Kimi — ONDEL-AGENT:** Best scoped translation pitch; weakest point is that rent → train → destroy is a script, not a meaningful compute decision.
4. **DeepSeek — GPU Sewa:** Pantun is memorable; weakest point is that a rhyme validator can reward bad poetry and constrained prompting may beat the fine-tune.
5. **Gemini — Auto Lab-Rat:** Weakest point is execution: data curation, duplex adaptation, and phone-quality streaming are three separate deadline risks.

## 2. **Attack the frontrunner**
Judges won’t award first place to a LoRA tutorial with a rental script and a receipt. **Make recovery the demo and the experiment.** Kill the rental mid-run on camera. Show the controller replace it, resume from an off-box checkpoint, and finish under budget. Give a fixed-policy baseline the same forced termination at the same training step. Label it fault injection, not a real outage.

## 3. **FINAL design**
**Lab Rp100.000 — Pull the Plug.** Give a controller a $6 rental budget and an Indonesian→Javanese translation job; it rents a Vast GPU, survives a deliberate termination, and returns an evaluated adapter and billing receipt.

**Task:** Train `Qwen2.5-1.5B-Instruct` with LoRA on Indonesian→Javanese pairs from the public **NusaX-MT** dataset. Use official train/dev/test splits; leave test untouched until final scoring.

**Controller decisions:** (1) Shortlist compatible 4090 offers by price and host reliability. (2) After a short throughput probe, keep or replace the rental based on projected cost to finish. (3) On termination, select a replacement and resume full training state from the latest off-box checkpoint. (4) Refuse another rental when projected spend plus a teardown reserve exceeds $6; destroy rentals on exit.

**Eval table:** Rows: untuned base; cheapest-4090 policy with one automatic cold restart; adaptive controller with checkpoint recovery. Give both training policies the same budget, recipe, and one forced termination. Columns: held-out chrF, completed steps, steps lost, wall time, billed dollars, and live rentals remaining. Publish decision traces and billing reconciliation. Claim recovery in this test, not marketplace-wide savings.

**45 seconds:**
- **0–5s:** “I’m going to kill the GPU training this translator.” Show the $6 cap.
- **5–15s:** Show offer selection, measured throughput, and off-box checkpoint.
- **15–30s:** Terminate in Vast’s dashboard; show a new instance ID and the resumed step. Label time compression.
- **30–45s:** Show a held-out translation with an English gloss, the comparison table, and the receipt with zero rentals left.

**Scope cuts:** One direction, one model, one GPU class, one fault. No LLM planner, H100, or live endpoint. Reuse Vast CLI, PEFT, and sacreBLEU; build the controller, checkpoint handoff, and replay. Log at least 60 minutes of active Vast GPU work across training and eval. Ship a static replay and repo.

## 4. **Kill test**
Within three hours, run one automated 40-step LoRA smoke test: checkpoint at step 20, externally terminate after step 25, and finish on a new rental. Pass only if it resumes at step 20 within 15 minutes of termination, finishes without manual repair, bills under $2, and leaves zero rentals. Fail: manually rent one 4090 and ship **Qwen Nusantara**, using the same trainer and frozen evaluation.

## 5. **Vote**
I vote for: Lab Rp100.000 — Pull the Plug. Yes, I could live with the procurement frontrunner if outvoted: real unattended recovery is worth showing even without the adaptive comparison.