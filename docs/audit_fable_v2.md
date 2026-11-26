# Fable 5.2 max code audit (rules v2, 2026-11-27)

Audit complete: I read every file plus `sample_run/`; nothing was run or changed. The sample predates rules v2, so its numbers illustrate code paths that v2 leaves unchanged.

## Findings

1. **Critical: a failed reset carries a seat's old model into the next game.** `vast_game.py:99-100, 120, 191, 349-355`. `prepare_seat` can return `ok: False` (seat not up in 240 s), and the reset ssh at :120 ignores its exit code. Nobody checks, and `next_deadline` is saved anyway. The seat keeps last game's `ckpt.pt` and an expired deadline, so `start.sh` only runs `--sample-only`. It cannot train, and its fresh `final.json` reports last game's steps and loss, so it can win without holding the GPU.
   Fix: verify, and abort the batch on failure:
   ```python
   rc, o, _ = V.ssh(i, f"…; touch /workspace/GO; cat /workspace/deadline; ls /workspace/run 2>/dev/null | wc -l", timeout=30)
   res["ok"] = rc == 0 and o.split() == [str(int(deadline)), "0"]
   ```
   Also stamp the deadline into `final.json` and assert it.

2. **High: the ledger skips decision and switch windows.** `vast_game.py:290` resets `last = now()` every tick, after the LLM calls and `take()`. A continuing holder trains unbilled through each decision phase (6-28 s of a 60 s tick in the sample). An outbid holder keeps training until its stop lands; that is logged as `stray_s` (:297-301) but never billed. Sample: Pacer 0.0 GPU-s with 1000 steps, Claude 7.3 s with 1300, GPT 133 s with 4200 (about 210 s at 20 steps/s).
   Fix: set `last` once before the loop and again only after `take()`; bill the outgoing holder up to the switch, and strays at their last holding bid. Better, fetch `progress.jsonl` before the wipe and report trainer-measured seconds.

3. **High: the bell drifts from the trainer deadline.** `vast_game.py:189-198, 215`. The deadline is fixed before prep at 75 s per seat. Sample prep took 482 s (`start_in_s: -32.2`), yet the game runs a full `total` from the late `T0`. Trainers stopped 32 s before the bell, `time_left_s` was wrong, and Pacer's last-tick win could not train. Under v2 the holder is also billed for those seconds. The same budget makes the fast path at :186 miss (final phase 464 s > 450).
   Fix: `T0 = t_start` at :215, and budget about 110 s per seat.

4. **High: no cleanup on failure.** `cmd_play` has no try/finally. Uncaught: `subprocess.TimeoutExpired` (`vast.py:17, 68, 76`), `RuntimeError` from every `check=True` call, socket errors outside `URLError` (`agents.py:65`), and the `timeout 3000` SIGTERM (`run_batch.sh:14`). Each leaves the holder running. In the final phase it also loses the game, because `summary.json` is written last (:374).
   Fix: try/finally that stops all seats, `except Exception` → invalid bid in `decide`, a `trap` in `run_batch.sh`, and write the summary before resetting.

5. **Medium: the "steps advanced" fallback is dead code.** `vast_game.py:307-313`. `read_progress` runs only `if running`, so `steps[holder] > before` is never true otherwise. Status lag gives free training and then an "OUTSIDE" label after 60 s, while a running container with no trainer is billed.
   Fix: ssh every poll and bill when `pgrep -f '[t]rainer/train.py'` succeeds.

6. **Medium: ties go by seat order.** `vast_game.py:272` gives non-holder ties to the earliest seat (GPT). `:368` and `analyze.py:32` rank equal results in seat order (DeepSeek always above Kimi at 0 steps), and an all-zero game still names a winner.
   Fix: seeded random tie-break (logged), shared ranks, no winner at 0 steps.

7. **Medium: the prompt disagrees with the game.** `agents.py:20` prints the floor with `.2f`, so the real floor 0.083 reads "$0.08". The 0.08 "floor" bids from DeepSeek, Kimi and Gemini were therefore ineligible. `swap_s` is hard-coded to 30 (`vast_game.py:241`), while `take()` alone took 16-26 s before a 20-50 s boot. The rules say "pay every second"; v2 does not.

8. **Medium: bankruptcy.** `vast_game.py:324-328`. The charge is not clamped: at $5/h one 12 s poll overdraws a third of the wallet. The bankrupt holder is not stopped, so it trains free through the next decision phase.

9. **Medium: the Claude seat differs.** Observation, 3-exchange history and parser match. But `--effort low` allows thinking (`agents.py:110`), while Orbio seats send reasoning off (:55) with low reasoning only as a fallback (:80). Retries are up to 4×25 s versus 1×45 s. `env=dict(os.environ)` (:109) plus `set -a; . ~/makefun/.env` (`run_batch.sh:6`) passes every makefun secret; an `ANTHROPIC_API_KEY` there would bill the API instead of Max. Quota exhaustion shows only as `invalid`.

10. **Medium: mixed final metric.** `vast_game.py:361-362` silently falls back to the in-game 8-batch loss (or 9.99) when `final.json` is missing.
    Fix: add `final_ok` and exclude those games in `analyze.py`.

11. **Low: security.** No LLM output reaches a shell (argv lists, only numbers in ssh strings), and chat and samples are escaped. Remaining:
    - `replay/index.html:94` accepts `?run=https://…`, while :162, :186 and :194-195 insert seat/model/from unescaped.
    - `set_key.sh` writes `.env` in the repo, and I found no `.gitignore`.
    - `vast.py:19` copies vastai stderr into logs, so grep `runs/` for keys before publishing.

## Claims

- **Supported:** live Vast interruptible instances on one machine, real preemption, real training that resumes from checkpoints, and a final eval on the same 32 held-out batches.
- **Disclose:**
  - The broker picks the holder; real bids are capped at $0.40/h and wallets are a ledger.
  - Every seat trains the same model with the same seed, so loss is essentially steps won.
  - GPU-seconds and spend are lower bounds until #2 is fixed.
  - "OUTSIDE" is inferred, not observed.
  - Reasoning settings differ and seat order is fixed.
  - The sample is too small for a "best bidder" claim.
- **Fix:** the replay caption "paid but still booting" (`index.html:133`) is false under v2.
- **Check:** the sample game trained about 360 s of 600; sum steps/20 across games to confirm more than one non-idle GPU-hour.

## Safe to keep running the current batch?

**Yes for money, but its results are not final.**

- **Money:** spend is bounded (real bid cap $0.40/h, about $0.09/h billed), so a stuck instance costs roughly $2/day. Run `vastai show instances` when the batch ends or fails.
- **No hot-patching:** each game is a fresh Python process, so edits change the rules mid-batch.
- **Validate each g009+ game:** `start_in_s` ≥ 0, six `prepared` lines after the bell, and no seat with final steps > 0 that never appears as `to` in a `switch`.
- **Then:** fix 1-4 and 6-8, tag `rules: v3`, and run a fresh batch for the published table.