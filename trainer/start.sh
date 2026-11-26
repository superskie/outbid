#!/usr/bin/env bash
# Runs on the rented instance at every container start (Vast onstart).
# Resumes the trainer from /workspace/run/ckpt.pt if it exists.
cd /workspace
echo "start.sh $(date -u +%FT%TZ)" >> /workspace/starts.log
nvidia-smi --query-gpu=name,driver_version --format=csv,noheader >> /workspace/starts.log 2>&1
pgrep -f trainer/train.py >/dev/null && exit 0
nohup python trainer/train.py --dir /workspace/run --data /workspace/data/shakespeare.txt \
  --bs 64 --ctx 128 --d 256 --layers 4 --max-steps 1000000 --ckpt-every 100 --eval-every 100 \
  >> /workspace/train.log 2>&1 &
