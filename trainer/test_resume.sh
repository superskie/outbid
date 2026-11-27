#!/usr/bin/env bash
# Kill -9 the trainer mid-run, restart it, and check it resumes from the checkpoint.
set -u
cd "$(dirname "$0")/.."
rm -rf runs/tr
A="--data data/corpus.txt --d 64 --layers 2 --bs 16 --ctx 64 --max-steps 600 --ckpt-every 50 --eval-every 50"
timeout -s KILL 12 .venv/bin/python trainer/train.py --dir runs/tr $A 2>/dev/null
echo "killed (exit $?)"
tail -1 runs/tr/progress.jsonl
.venv/bin/python trainer/train.py --dir runs/tr $A 2>/dev/null
grep start runs/tr/progress.jsonl
tail -1 runs/tr/progress.jsonl
.venv/bin/python trainer/train.py --dir runs/tr $A --sample-only 2>/dev/null
head -c 250 runs/tr/final.json; echo
