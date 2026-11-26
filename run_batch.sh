#!/usr/bin/env bash
# Play N Outbid games back to back on Vast, alternating table talk on/off.
# usage: bash run_batch.sh <first_game_number> <count>
set -u
cd "$(dirname "$0")"
# Only the Orbio key is exported; nothing else from the make.fun env file reaches child processes.
ORBIO_API_KEY=$(grep -E '^ORBIO_API_KEY=' ~/makefun/.env | head -1 | cut -d= -f2- | tr -d '"'"'"'')
export ORBIO_API_KEY
cleanup() {
  python3 - <<'PY'
import json, sys
sys.path.insert(0, ".")
from outbid.vast_game import stop_all
s = json.load(open("runs/vast/state.json"))
stop_all({n: x["id"] for n, x in s["seats"].items()}, s["floor"])
print("cleanup: all seats stopped")
PY
}
trap 'cleanup; exit 130' INT TERM
first=$1; count=$2
for ((g=first; g<first+count; g++)); do
  name=$(printf "g%03d" "$g")
  bal=$(curl -s -H "Authorization: Bearer $ORBIO_API_KEY" https://api.orbio.so/api/v1/key | python3 -c "import sys,json;print(json.load(sys.stdin)['balance']['available'])")
  if ! python3 -c "import sys;sys.exit(0 if float('$bal')>1.2 else 1)"; then echo "orbio balance $bal too low, stopping"; break; fi
  chat=""; [ $((g % 2)) -eq 0 ] && chat="--chat"
  echo "$(date -u +%FT%TZ) start $name chat=${chat:-off} orbio=$bal"
  timeout 3000 python3 -u -m outbid.vast_game play --state runs/vast/state.json --minutes 10 --tick 60 $chat --out "runs/vast/$name" > "runs/vast/$name.log" 2>&1
  rc=$?
  python3 -c "import json;s=json.load(open('runs/vast/$name/summary.json'));print('$name valid',s.get('valid'),'winner',s['winner'],[(r['seat'],r['steps']) for r in s['rows']])" 2>/dev/null
  if [ $rc -ne 0 ]; then echo "$name exit $rc"; tail -3 "runs/vast/$name.log"; fails=$(( ${fails:-0} + 1 )); [ "$fails" -ge 2 ] && { echo "2 failures, stopping"; cleanup; break; }; fi
done
cleanup
