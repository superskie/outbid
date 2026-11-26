**Verdict: build Outbid**, where five LLM agents bid real cents against each other for one GPU on Vast's interruptible market. I put it at ~12% for 1st and ~30% for top 3, against ~8% / ~25% for Scribble Walkers. These are judgment calls; nothing has been run.

## 1. What wins this contest
- **Evidence over promise.** The showcase page says "an ambitious promise needs evidence" and wants demos "live and unedited where it matters".
- **The bar is already posted.** [tiny-voca](https://github.com/n4ze3m/tiny-voca) is a 4.5M-parameter TTS trained from scratch for $9.56, with 908 GitHub stars and a live demo; I found no eval numbers in its README. Vast's own account promoted Graphy_3D's rendered short at 22M views. Another tiny-model demo competes head-on with tiny-voca.
- **Fit with what Vast sells.** The [About page](https://vast.ai/about) calls Vast "a market operating system for the agentic economy" where agents "autonomously procure and optimize their own compute". My read is that staff judges will favour an entry that only works on their bidding market.
- **Timing.** Finalists are named Nov 30 from the post alone, so post by midday Nov 29 PT.

X returned HTTP 402 and Reddit was blocked, so I only saw entries that search engines had indexed.

## 2. Top pick: Outbid (five AIs, one GPU, 5 cents each)
- **What it is:** GPT, Gemini, Kimi, DeepSeek and Claude (this panel) each get a 5¢ wallet and an interruptible instance on the same single-GPU machine. Only the highest bid runs, so they must outbid each other to train their copy of a small language model before a 20-minute bell.
- **10-second clip:** a "who holds the GPU" ribbon flips colour, the bid line jumps from $0.05/h past $1/h, wallets drain, one flashes BANKRUPT, and five text samples show whose model got the most compute.
- **Why it is hard:**
  - Vast kills processes on outbid, so jobs need atomic checkpoints.
  - Bids must be sealed per tick so slow models aren't penalised.
  - A broker has to hide the API key and hard-cap every wallet.
  - Outside renters can take the machine mid-game.
- **Novelty claim:** a public experiment where LLM agents bid real money against each other for the same physical GPU on a live spot market.
- **Prior art found:**
  - Simulated auctions only: [AucArena](https://arxiv.org/abs/2310.05746), [Magentic Marketplace](https://arxiv.org/abs/2510.25779), [Market-Bench](https://arxiv.org/abs/2604.05523), [Competitive Market Behavior of LLMs](https://arxiv.org/pdf/2609.02580).
  - Real money, but trading: [Alpha Arena](https://www.briefs.co/news/qwen3-max-tops-alpha-arena-season-1-most-models-lost-money/), [Prediction Arena](https://arxiv.org/pdf/2604.07355).
  - Research agents handed their compute: [Vals RSI Index](https://www.vals.ai/benchmarks/rsi_index), [Vast's autoresearch guide](https://docs.vast.ai/examples/ai-agents/autoresearch).
  - One agent renting on Vast, no competition: [vast-mcp](https://github.com/Teraflop-Inc/vast-mcp), [vastai-mcp](https://github.com/jdziat/vastai-mcp), [vastai-claude-skill](https://github.com/liorz/vastai-claude-skill).
  - No result for agents bidding on real GPU compute.
- **Evidence:** 30 games (15 silent, 15 with a shared chat channel), seats rotated, three scripted baseline bidders. Report GPU-seconds won, final validation loss, price paid versus on-demand, bankruptcies and time lost to preemption, backed by Vast invoice rows, the event log and a replay site.
- **GPU plan:** one 3060/3090-class machine with a floor bid under $0.06/h. Worst case is 5 × 5¢ × 30 = $7.50 plus about $1 of testing, for roughly 10 busy GPU-hours. LLM API calls are extra, about $3–8 on mid-tier models.
- **3-day plan:**
  - Nov 27: kill test, broker, resumable job, bot-only games.
  - Nov 28: run all games unattended and build the replay site.
  - Nov 29: record one unedited game, write up, post.
- **3-hour kill test** (the docs confirm neither same-account bidding nor pay-your-bid billing):
  - Raising one instance's bid over another on the same machine swaps them in ≤90 s median over 10 flips.
  - ≤30 s of training is lost per flip.
  - Billed cost is within 10% of bid × running seconds.
  - Two LLMs finish a 10-minute game with ≥90% valid tool calls.
  - If the first or third fails, run the auction inside one on-demand instance and label it an internal market.

## 3. Runner-up: Scribble Swimmers
- **What it is:** Scribble Walkers with the ground removed. Draw a blob and one frozen controller makes the soft body swim.
- **Clip:** a fish, a star and the word "vast" are drawn, the pen lifts, and all three swim off.
- **Why it is hard:** batched differentiable mass-spring physics with surface drag, zero-shot transfer to human doodles, and the JS port. Contact, friction and toppling disappear; that this trains more reliably is my inference, not a measurement.
- **Prior art found:** [drawafish.com](https://dev.to/luca1iu/draw-a-fish-and-watch-it-swim-crazy-idea-create-viral-website-827) admits drawings through a fish classifier (I found nothing on how they move); [FishAI](https://kordesii.itch.io/fishai) trains fixed fish at runtime; [DiffAqua](https://arxiv.org/pdf/2104.00837) optimises swimmers per design in research code. No drawn-body learned swimmer in a browser turned up.
- **Evidence:** the same locked 1,000 held-out doodles against passive and tuned travelling-wave baselines.
- **GPU and plan:** one 3090 for 6–8 h, about $2–3; the Scribble Walkers schedule minus the contact work.
- **Kill test:** after 1 GPU-hour on 2k bodies, ≥70% of 200 held-out bodies swim ≥2 body-lengths in 10 s at ≥1.3× the tuned wave.
- **Risk:** the tuned wave may land close to the learned controller, which would shrink the headline.

## 4. Head-to-head

| | Outbid | Scribble Swimmers | Scribble Walkers |
|---|---|---|---|
| Ambition and difficulty | 7 | 8 | 9 |
| Functionality (expected) | 8 | 7 | 5 |
| Originality | 9 | 7 | 7 |
| Craft and sharing | 8 | 8 | 8 |
| Feasibility in 3 days | 8 | 6 | 4 |
| Top 3 / 1st | 30% / 12% | 27% / 9% | 25% / 8% |

**Final call:** build Outbid and run its kill test first on Nov 27. If Vast's bidding mechanics fail and the internal-market fallback looks thin, switch to the doodle project by hour four, and do it underwater. Keep Outbid in plain USD with no tokens so it stays clear of the crypto ban.

Sources: [Vast showcase page](https://vast.ai/showcase), [showcase article](https://vast.ai/article/vast-fall-2026-showcase), [Vast on X](https://x.com/vast_ai), [tiny-voca post](https://x.com/n4ze3m/status/2121799813679419515), [Pyaar.ai entry draft](https://github.com/osamja/whats-the-tab/blob/main/artifacts/vast-showcase/submission-draft.txt), [Vast rental types](https://docs.vast.ai/guides/reference/faq/rental-types), [vastai change bid](https://docs.vast.ai/cli/reference/change-bid)