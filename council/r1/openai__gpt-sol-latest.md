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