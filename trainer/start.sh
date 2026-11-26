#!/usr/bin/env bash
# Runs on the rented instance at every container start (Vast onstart).
# - Before the game deadline: (re)start the trainer, which resumes from its checkpoint.
# - After the deadline: write run/final.json (official val loss + text sample) and exit.
cd /workspace
echo "start.sh $(date -u +%FT%TZ)" >> /workspace/starts.log
[ -f /workspace/GO ] || exit 0
pgrep -f "[t]rainer/train.py" >/dev/null && exit 0
D=$(cat /workspace/deadline 2>/dev/null || echo 0)
ARGS="--dir /workspace/run --data /workspace/data/corpus.txt --bs 64 --ctx 128 --d 256 --layers 4 --ckpt-every 100 --eval-every 100"
if [ "$(date +%s)" -ge "$D" ]; then
  python trainer/train.py $ARGS --sample-only >> /workspace/final.log 2>&1
else
  nohup python trainer/train.py $ARGS --max-steps 10000000 --deadline "$D" >> /workspace/train.log 2>&1 &
fi
