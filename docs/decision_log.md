# Decision log (archived CLAUDE.md, 2026-11-26)

Entry for the Vast.ai Showcase Contest, Fall 2026 (https://vast.ai/article/vast-fall-2026-showcase).

## Contest facts
- Deadline: Nov 29, 2026 23:59 PT (Nov 30 14:59 WIB). Form + public post both required. Keep post public through Dec 4.
- Prizes: 1st $1,000 + $100 credits + swag, 2nd $500 + $100, 3rd $200 + $100. Judges pick all prizes; community poll only picks the 5th finalist.
- Requirements: new project started on/after Nov 4; at least 1 GPU-hour used on the entrant's Vast account between Nov 4 and Nov 29 (idle time does not count); post on X / Vast Discord #general / r/vastai with @vast_ai and #BuiltOnVast, screenshots or video, what it does, what was built vs reused, demo/repo link.
- Judging: ambition and difficulty, functionality, originality, craft and sharing.

## DECISION (2026-11-26): build "Outbid" (see Fable idea search section below). Orbio key (~/makefun/.env) pays for LLM seats.
Code: outbid/market.py (MockMarket: highest bid runs, swap boot cost, pay-your-bid assumption), outbid/agents.py
(LLMBidder via Orbio + Fixed/Pacer/Sniper baselines), outbid/game.py (python3 -m outbid.game --seats bots|llm|mixed --chat),
trainer/train.py (tiny char GPT on data/shakespeare.txt, atomic ckpt + resume, progress.jsonl), trainer/test_resume.sh.
Findings: LLM smoke game (4 min, tick 30) cost ~$0.017, 0 invalid replies; with tick < swap time the GPU thrashes and nobody trains,
so default tick is now 60 s; LLMs misread per-hour bids, obs now includes seconds affordable at current price.
Seats (flagships, from 2026-11-26 evening): GPT ~openai/gpt-sol-latest, Gemini ~google/gemini-pro-latest (needs reasoning
fallback), DeepSeek ~deepseek/deepseek-pro-latest, Kimi ~moonshotai/kimi-latest via Orbio; Claude = Fable 5.2 through the
user's Claude Code Max plan (`claude -p`, ClaudeCodeBidder), NEVER via Orbio (user rule). Fable ~$0.09 notional quota per bid.

## Project idea (council round 6 consensus, 2026-11-26)
5/5 panel voted "Scribble Walkers: draw it, it walks": the user draws any blob in the browser; ONE frozen,
morphology-agnostic neural controller (GNN, ~2M params, per-spring actuation) trained once on Vast on ~50k
procedural soft bodies makes it walk zero-shot the moment the pen lifts. Demo runs in the browser, no GPU at demo time.
- Novelty claim (survived web prior-art check): first public browser demo where a single frozen controller locomotes
  user-drawn soft bodies with zero per-creature optimisation. Closest prior art: itch.io Emergent Evolver, Creature Lab,
  Draw Me a River, Terrarium (all per-creature evolution); Strgar & Kriegman ICLR 2026 morphological pretraining,
  MetaMorph (research, no drawing/browser demo). Video must show the contrast: "0 s training vs per-creature evolver".
- Hardest parts: batched differentiable mass-spring physics in PyTorch (4k bodies) with stable contact gradients
  (truncated BPTT + clipping, ES or PPO as escape hatch); doodle -> mesh/springs/muscles auto-rig; zero-shot transfer to
  human scribbles; step-identical JS port of the sim + ONNX controller at 60 fps.
- Eval rows: passive, open-loop sine (floor), ours at 500/5k/50k training bodies, per-body optimised (ceiling).
  Columns: % travelling >=3 body-lengths in 10 s on 500 held-out procedural bodies, same on 100 human doodles
  (locked before tuning), mean body-lengths/s, % unstable, JS-vs-PyTorch divergence, draw-to-first-step latency. Failure gallery.
- GPU: RTX 3090, ~10-12 h, ~$3-4, ceiling $7.
- Kill test (1 GPU-hour, 2k bodies): >=60% of 200 held-out bodies travel >=2 body-lengths in 10 s, mean distance >=1.5x sine,
  8/10 own scribbles locomote, JS within 1% of PyTorch. Gradient fail -> ES rerun (+1 h); still fail -> Clockwork
  (variable-N learned pendulum + Lyapunov-time eval, reuses sim/GNN/browser runtime).
- Rejected with prior art: Nomad (SkyPilot managed jobs, vast-ai/skypilot fork), SVG-Zero (StarVector RLRF), LinkageLab (LInK),
  tiny weather (FourCastMini), NCA repair, video clean-plate, die-cut stickers, adversarial patch, Find the Moth (Reynolds 2023).
- Transcripts council/r1-r6, r5_priorart.json. Council spend so far: Orbio ~$0.6, Claude Code ~$6.

## Fable 5.2 max review of Scribble Walkers (council/review2_fable.json, $2.38)
Go with changes. Fable's own odds: top 3 ~15% as written, ~25% with changes, 1st ~8%.
- Train on Quick, Draw! (CC BY 4.0) 35k + 15k procedural (capsule/ellipse unions, thick random walks); test = 1,000 doodles
  from 20 held-out categories, hash-locked before training. Answer Meta Animated Drawings in one line; drop "first".
- Bodies: rasterise strokes to a 16x16 lattice (brush 2 cells, fill enclosed), nodes on cell corners, 4 edge + 2 diagonal
  springs per cell, every spring a muscle; render original ink skinned to the lattice. No triangulation.
- Sim: semi-implicit Euler fp32, dt 1/480 s, sqrt(k/m)=100 rad/s, g=100 cells/s^2, damping ratio 0.2, actuation rest x (1 +- 0.2);
  contact = project to y=0, zero normal velocity, Coulomb-style tangential cut (mu=1). No penalty springs.
- Training: BPTT first, B=512, 1 s windows, detached state carried over 10 windows, clip 1.0, loss = -COM disp/body length
  + 0.01 x actuation energy, mu and k randomised +-20%. Fallback: per-body ES gaits then regress the GNN on them.
- Controller: GNN <=150k params, hidden 64, 4 MP rounds, hand-written JS forward. Open-loop first: at pen-lift output per-spring
  amplitude, phase (cos,sin), one global freq 1-4 Hz. Closed-loop residual only after the gate passes.
- Baseline = TUNED travelling wave (not a strawman sine). Score displacement from 1 s to 10 s (toppling scores 0).
  JS parity: <1e-3 cell error over 480 substeps, mean speed within 5% on the locked set (bit-identical is impossible).
- Cut: ONNX, triangulation, PPO, Clockwork. Gate fail -> ES fallback, no more council rounds. Vast key needed by hour 6.
- Win shots: handwrite "vast" and every letter walks off; 1,000 strangers' doodles stampede under one ~600 KB net (pre-rendered).

## Fable 5.2 max idea search with web access (council/idea_fable_result.md, $7.47)
Top pick "Outbid": 5 LLM agents (GPT, Gemini, Kimi, DeepSeek, Claude) each get a 5 cent wallet and an interruptible
instance on the SAME single-GPU Vast machine; highest bid runs, so they outbid each other to train their copy of a small LM
before a 20-min bell. 30 games (15 silent, 15 with chat), rotated seats, 3 scripted baseline bidders; report GPU-seconds won,
val loss, price paid vs on-demand, bankruptcies, preemption loss, backed by Vast invoice rows + replay site. Fable odds 30% top 3 / 12% 1st.
Kill test (unverified in docs): same-account bid raise swaps instances <=90 s median over 10 flips, <=30 s training lost per flip,
billed within 10% of bid x seconds, LLMs finish a 10-min game with >=90% valid tool calls. Fail -> internal market in one on-demand box.
Runner-up "Scribble Swimmers" (walkers without ground contact), 27% / 9%. Posted bar: tiny-voca (4.5M TTS from scratch, $9.56, 908 stars).
Lead agent concerns: overlaps Vast example card "make open models battle inside your game"; LLM API cost $3-8 extra (Orbio balance ~$4.9).

## User-only steps
- Create a Vast account, add a small balance, fill the entry form on vast.ai/showcase with that account email.
- Put the Vast API key in ~/projects/vast-showcase/.env as VAST_API_KEY (never paste it in chat).
- Post the final submission from his own X account.

## Kill test results on real Vast (2026-11-26, RTX 3060 Oregon machine 124904, offer 62459764, ~$0.05 spent)
- Image pytorch/pytorch:2.5.1-cuda12.4-cudnn9-runtime is cached there: create -> running in 26 s. Trainer 20 steps/s.
- An OUTSIDE bidder preempted instance A 38 s after start; it auto-resumed ~2 min later. Real preemption happens.
- Same-account outbid does NOT happen by bid alone: B created at a higher bid stayed intended=stopped for 9 min, also after
  change bid. It works with `change bid` + `vastai start instance <id>`: the higher bidder starts and the other is stopped.
- 3 flips: new holder running after 19-33 s, training again after 24-37 s; onstart reruns start.sh on every resume and the
  trainer resumes from its checkpoint (<=100 steps lost, ~5 s). Gates 1 and 2 PASS.
- Billing is NOT pay-your-bid: invoices show GPU rate $0.0787/h for both instances while bids were $0.09-0.31 (near min_bid,
  looks like a clearing price; exact rule unverified). So the in-game wallet must be a broker ledger (pay-your-bid in game),
  reported separately from the real Vast invoice. Gate 3 as written FAILS; disclose this in the post.
- Overfitting: d=256 4-layer model on 1 MB Shakespeare hits train 0.27 / val 4.2 after 18k steps. Use a bigger corpus
  (several MB of public-domain text) or a smaller model + dropout so val loss keeps falling over a 20-min game.
- vastai destroy needs -y (fixed in outbid/vast.py). Logs: runs/killtest/log.jsonl.

## Multi-GPU host problem (2026-11-26 night)
- Game g001 on machine 124904 is INVALID (runs/vast/g001_multigpu_invalid): hosts list one free GPU but have more; when a
  second GPU frees up, a non-holder seat runs on it (GPT got 7900 steps without ever holding). Machine 32816 (CZ): two seats
  ran at once on different GPU UUIDs. Laptop host 40529 (NZ) failed with "docker_build() error writing dockerfile".
- Code now stops strays every poll, stops other seats explicitly before each switch, and setup runs a single-GPU check.
- Decision pending with user: (a) keep searching for a true 1-GPU host so Vast priority alone enforces the auction, or
  (b) use a fast cached host (124904) with broker enforcement and say so plainly in the post.
- Vast credit ~$9.72 after all tests. Machine 124904 has the pytorch image cached (boot ~20 s).

## Resume here
- Status: Outbid engine + mock market + LLM seats + resumable trainer built and tested on the VPS (no Vast yet).
- Waiting on user: fill entry form on vast.ai/showcase (Vast account + key done, credit ~$9.95).
- Next agent step: replay page (replay/index.html reading events.jsonl); VastMarket + kill test script
  (2 interruptible instances on one machine, flip bids 10x: swap latency, training lost per flip, billing vs bid x seconds).
