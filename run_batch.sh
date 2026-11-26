#!/usr/bin/env bash
# Play N Outbid games back to back on Vast, alternating table talk on/off.
# usage: bash run_batch.sh <first_game_number> <count>
set -u
cd "$(dirname "$0")"
set -a; . ~/makefun/.env; set +a
first=$1; count=$2
for ((g=first; g<first+count; g++)); do
  name=$(printf "g%03d" "$g")
  bal=$(curl -s -H "Authorization: Bearer $ORBIO_API_KEY" https://api.orbio.so/api/v1/key | python3 -c "import sys,json;print(json.load(sys.stdin)['balance']['available'])")
  if python3 -c "import sys;sys.exit(0 if float('$bal')>0.6 else 1)"; then :; else echo "orbio balance $bal too low, stopping"; break; fi
  chat=""; [ $((g % 2)) -eq 0 ] && chat="--chat"
  echo "$(date -u +%FT%TZ) start $name chat=${chat:-off} orbio=$bal"
  timeout 3000 python3 -u -m outbid.vast_game play --state runs/vast/state.json --minutes 10 --tick 60 $chat --out "runs/vast/$name" > "runs/vast/$name.log" 2>&1 || { echo "$name failed"; tail -5 "runs/vast/$name.log"; break; }
  python3 -c "import json;s=json.load(open('runs/vast/$name/summary.json'));print('$name winner',s['winner'],[(r['seat'],r['steps']) for r in s['rows']])"
done
