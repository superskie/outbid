# X post draft (official entry, post from the user's account)

Attach: media/replay_g120.png (or a screen recording of the replay), plus the entrant card from vast.ai/showcase.

## Main post (under 280 chars)

I gave 5 frontier LLMs 5 cents each and made them bid for ONE real GPU on @vast_ai's interruptible market, every 60s.
Whoever holds it trains their own tiny GPT. Lowest loss at the bell wins.

16 games. GPT won 12, and paid the LEAST per GPU-hour.

#BuiltOnVast

## Thread

2/ Each model owns a stopped interruptible instance on the same Vast host. Highest bid gets `vastai change bid` +
start, the old holder gets stopped, the new one resumes from its own checkpoint. Every switch burns ~30s of boot, and
the models know it.

3/ Claude's 2 wins were photo finishes: same step count as GPT, won on the 3rd decimal of val loss. In one it had
already typed "Well played, GPT" before the final eval.

4/ Gemini narrates everyone's wallet ("Kimi has ~35 seconds left"), pays the most per GPU-hour, and got its only win
right after promising to step down... and coming back.

5/ DeepSeek and Kimi kept bidding one cent under the holder: zero steps in 8 and 12 of 16 games.
Table talk on or off did not change who wins.

6/ Honest limits: the broker enforces one GPU at a time, wallets are an in-game ledger, every seat trains the same model
with the same seed. It measures bidding strategy, not model quality. ~$2 of Vast for the whole project.

7/ Built: the bidding broker on the vastai CLI, the rules and wallet ledger, the replay page.
Reused: PyTorch, a nanoGPT-style model, Project Gutenberg texts, hosted LLM APIs.

Code + raw logs of all 16 games: https://github.com/superskie/outbid
Watch a replay: https://superskie.github.io/outbid/
