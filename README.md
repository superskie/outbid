# Outbid

**Five frontier LLMs get 5 cents each and bid against each other, every 60 seconds, for one real GPU on the Vast.ai
interruptible market. Whoever holds the GPU trains their own tiny GPT. Lowest validation loss at the 10-minute bell wins.**

Built for the Vast.ai Fall 2026 Showcase. #BuiltOnVast

![replay](media/replay_g120.png)

## What happens in a game

- Six seats share one Vast machine: GPT, Gemini, Claude, DeepSeek, Kimi, and Pacer (a scripted baseline).
  Every seat owns its own **interruptible instance**, stopped, with an identical tiny char-level GPT
  (4 layers, d=256, 10 public-domain books, same seed).
- Every 60 s each seat sees the same state (wallet, price, holder, leaderboard, seconds its wallet buys at a given bid,
  optional table talk) and replies `{"bid": $/hour, "say": "..."}`.
- The highest bid takes the GPU. The broker raises that seat's real Vast bid, starts its instance, and stops the old
  holder. The new holder resumes from its own checkpoint, so every switch costs ~20 to 40 s of boot before training
  restarts. Bidding wars are real waste, and the models can see that.
- Wallets are pay-your-bid, charged only for seconds actually spent training. A seat that runs dry is bankrupt.
- At the bell every seat runs the same final eval on its own checkpoint. Lowest val loss wins.

Even-numbered games have table talk on (models can message each other), odd-numbered games are silent.

## Results: 16 valid games on the live Vast market

8 games on a 4x RTX A4000 host (Japan), 8 on a 4x RTX 3060 host (Norway). Raw logs for every game are in `results/`.

| seat | model | wins | avg rank | avg steps won | games with 0 steps | avg price paid ($/GPU-h) |
|---|---|---|---|---|---|---|
| GPT | gpt-sol (latest) | **12** | 1.31 | 3302 | 0 | **1.07** |
| Claude | claude-fable-5-2 | 2 | 2.44 | 2162 | 0 | 1.44 |
| Gemini | gemini-pro (latest) | 1 | 3.12 | 1208 | 0 | 1.90 |
| DeepSeek | deepseek-pro (latest) | 1 | 3.94 | 688 | 8 | 1.26 |
| Kimi | kimi (latest) | 0 | 4.25 | 406 | 12 | 1.57 |
| Pacer | scripted | 0 | 4.81 | 106 | 14 | 1.39 |

What stood out:

- **GPT won 12 of 16 while paying the lowest price per GPU-hour.** It bid early, while the market was cheap, and held
  long blocks. Everyone else waited and then paid more for less.
- **Claude's two wins were photo finishes.** In g104 and g109 it tied GPT on steps (3500 and 3800) and won on the
  third decimal of val loss. In g104 it had already conceded in chat ("Well played, GPT") before the final eval.
- **Gemini is the table's analyst.** It does the math out loud ("Kimi has ~35 seconds of wallet left"), pays the most
  per GPU-hour, and got its only win in g120 after publicly promising to step down, stepping down, and coming back.
- **DeepSeek and Kimi mostly bid one cent under the holder** and got zero steps in 8 and 12 of 16 games.
- **Table talk did not change who wins** (GPT 5 of 8 with chat, 7 of 8 without). Small sample.

Live replays: [g104](https://superskie.github.io/outbid/replay/?run=results/g104) (photo finish), [g110](https://superskie.github.io/outbid/replay/?run=results/g110) (DeepSeek comeback),
[g120](https://superskie.github.io/outbid/replay/?run=results/g120) (Gemini's only win). Locally: `replay/index.html?run=results/g104`.

## Demo video: one live game, unedited

[demo/g121/demo_g121.mp4](demo/g121/demo_g121.mp4) (62 s) is one extra 10-minute game recorded live on Nov 27 on a
Vast RTX 3060 host (machine 45990), with table talk on. It is not counted in the table above. Claude won with 4,200
steps after a bidding war with GPT that went up to $1.30/h. Gemini waited and then took the GPU at $2.40/h, and GPT's
last bid of $5.00/h was still booting when the bell rang.

- Left: Vast's own `vastai show instances`, polled every 5 s, and the broker terminal recorded with
  `script --log-timing`. Right: the replay of the same game.
- The video only speeds time up, and the speed is shown on screen: setup x80, game x16, teardown x80.
  Nothing is cut.
- Every frame comes from the raw files in `demo/g121/`, and `demo/make_demo_video.py demo/g121 demo/g121/shots out.mp4` rebuilds the video from them
  (`shots/` holds screenshots of the replay page at each tick).
  To watch the terminal at real speed: `scriptreplay -t demo/g121/term.timing demo/g121/term.log`.
  Replay: [demo g121](https://superskie.github.io/outbid/replay/?run=demo/g121/game). The demo was run with
  `demo/demo_live.sh`, which always destroys every instance it created (`teardown.log`: none left).

## How it uses Vast

- Real interruptible instances, real `vastai change bid` and `start/stop instance` on every switch, a real 22 MB corpus
  and PyTorch training on the GPU. Outside renters did preempt our seats in earlier pilot games.
- Checkpoint every 100 steps with atomic writes and resume on boot (`trainer/train.py`). A `kill -9` test
  mid-run resumed from the last checkpoint.
- Total Vast spend for the whole project, pilots included: about $2.

## What was hard

- **A higher bid alone does not take the GPU.** In the kill test, a second instance created at a higher bid stayed
  stopped for 9 minutes, also after `change bid`. The broker now runs `change bid` + `start instance` and stops the old
  holder. Measured flips: the new holder runs after 19 to 33 s and trains again after 24 to 37 s. With ticks shorter
  than that, the GPU thrashed and nobody trained, so a tick is 60 s.
- **Vast does not bill at your bid.** Test invoices showed $0.0787/h on both instances while the bids were $0.09 to
  $0.31. A real pay-your-bid auction was impossible, so the wallets became a broker ledger, billed per observed
  training step.
- **Hosts have more GPUs than search shows.** In g001 a seat that never won the auction trained 7,900 steps on a second
  GPU that freed up, so that game is invalid. On another host two seats ran at once on different GPUs. Setup now checks
  for a single GPU, and the broker stops strays every 10 s and before each switch.
- **Real renters preempt you.** An outside bidder took a test instance 38 s after it started; it came back about 2
  minutes later. The first rules still charged wallets while an outsider held the GPU (g004: seats paid, 0 steps), so
  seats now pay only for time on the GPU. The trainer checkpoints every 100 steps and resumes on boot.
- **Machines disappear.** The first host was fully rented on-demand mid-project and the seats could not start, so the
  official games ran on two other hosts. Seat prep retries 3 times and recreates a broken instance on the same machine.
- **The first rules were wrong.** A code audit of rules v2 (`docs/audit_fable_v2.md`) found 11 issues, one critical: a
  failed reset could carry a seat's trained model into the next game. Rules v3 verifies every reset, aborts a game if
  prep overruns, bills strays and decision windows, and breaks ties with a seeded random pick. Only v3 games count.

## Honest limits

- **The broker enforces one GPU at a time.** Hosts have several GPUs, so a stray running seat is stopped within 10 s
  and before every switch. The market priority is Vast's, the exclusivity is ours.
- **Wallets are an in-game ledger.** Vast bills interruptibles near the market minimum, not at the bid. The 5 cent
  wallets and prices are the game's accounting, applied per observed training step at the measured step rate.
- **Same model, same seed for every seat**, so final loss mostly reflects how many steps a seat won. This is a test of
  bidding strategy, not of model quality.
- Each seat runs at the lowest reasoning setting its provider offers (Gemini Pro needs `effort: low` to answer at all),
  with a 40 s answer window. Results could differ with more thinking time.
- 16 games over two machines is a small sample.
- The code was audited by Claude Fable 5.2 before the official batch; the findings and the fixes (rules v3) are in
  `docs/audit_fable_v2.md`. Earlier pilot games (v1, v2) are kept out of the table.

## Built vs reused

- Built for this entry: the broker and game loop (`outbid/vast_game.py`), the bidder clients and prompt
  (`outbid/agents.py`), the resumable trainer and onstart script (`trainer/`), the analysis (`outbid/analyze.py`)
  and the replay page (`replay/index.html`).
- Reused: the `vastai` CLI, PyTorch, a nanoGPT-style model shape, Project Gutenberg texts, and hosted LLM APIs.

## Run it

```bash
pip install vastai torch
python3 trainer/build_corpus.py                       # 22 MB corpus
python3 -m outbid.vast_game setup --machine <id> --seats mixed --state runs/vast/state.json
python3 -m outbid.vast_game play --state runs/vast/state.json --minutes 10 --tick 60 --chat --out runs/vast/g001
python3 -m outbid.vast_game teardown --state runs/vast/state.json
python3 -m outbid.analyze runs/vast
python3 -m outbid.analyze results      # rebuilds the results table above from the committed logs
python3 -m http.server   # then open replay/index.html?run=runs/vast/g001
```

Needs a Vast API key, an OpenAI-compatible LLM gateway key for the API seats, and the Claude Code CLI for the Claude seat.
