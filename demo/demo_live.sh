#!/usr/bin/env bash
# One recorded demo game on the live Vast market (kept apart from the official 16-game table).
# Records the broker terminal with timing (scriptreplay) and a Vast instance snapshot every 5 s,
# then always destroys every instance it created and sends a Telegram note.
set -u
cd "$(dirname "$0")/.."
ENV_FILE=${ENV_FILE:-.env}  # needs ORBIO_API_KEY, TELEGRAM_BOT_TOKEN; TG_CHAT_ID from env
OUT=runs/vast/demo_g121  # published copy: demo/g121
ST=runs/vast/state_demo.json
mkdir -p "$OUT"
V=.venv/bin/vastai

ORBIO_API_KEY=$(grep -E '^ORBIO_API_KEY=' "$ENV_FILE" | head -1 | cut -d= -f2- | tr -d "\"'")
export ORBIO_API_KEY
TG=$(grep -E '^TELEGRAM_BOT_TOKEN=' "$ENV_FILE" | head -1 | cut -d= -f2- | tr -d "\"'")
notify() {
  curl -s -m 20 "https://api.telegram.org/bot${TG}/sendMessage" \
    --data-urlencode "chat_id=${TG_CHAT_ID}" --data-urlencode "text=$1" > /dev/null
}
orbio() {
  curl -s -m 15 -H "Authorization: Bearer ${ORBIO_API_KEY}" https://api.orbio.so/api/v1/key |
    python3 -c "import sys,json; print(json.load(sys.stdin)['balance']['available'])" 2>/dev/null
}
ids_now() {
  $V show instances --raw 2>/dev/null |
    python3 -c "import json,sys; print(' '.join(str(i['id']) for i in json.load(sys.stdin)))" 2>/dev/null
}
PRE=" $(ids_now) "
sweep() {
  for i in $(ids_now); do
    case "$PRE" in *" $i "*) ;; *) $V destroy instance "$i" -y > /dev/null 2>&1; echo "destroyed $i" ;; esac
  done
}
finish() {
  touch "$OUT/.done"
  if [ -f "$ST" ]; then python3 -m outbid.vast_game teardown --state "$ST" >> "$OUT/teardown.log" 2>&1; fi
  sleep 5
  sweep >> "$OUT/teardown.log" 2>&1
  left=$(ids_now)
  echo "instances left on the account: ${left:-none}" >> "$OUT/teardown.log"
}
trap 'finish; notify "Outbid demo: interrupted. Instances destroyed: $(tail -1 $OUT/teardown.log)"; exit 130' INT TERM

echo "$(date -u +%FT%TZ) start, orbio=$(orbio), pre-existing instances:${PRE}" > "$OUT/run.log"

ok=""
for m in 45990 149624; do
  echo "$(date -u +%FT%TZ) setup on machine $m" >> "$OUT/run.log"
  if timeout 1500 python3 -u -m outbid.vast_game setup --machine "$m" --seats mixed --state "$ST" >> "$OUT/setup.log" 2>&1; then
    ok=$m; break
  fi
  echo "$(date -u +%FT%TZ) setup on $m failed, cleaning up" >> "$OUT/run.log"
  if [ -f "$ST" ]; then python3 -m outbid.vast_game teardown --state "$ST" >> "$OUT/setup.log" 2>&1; rm -f "$ST"; fi
  sweep >> "$OUT/run.log" 2>&1
done
if [ -z "$ok" ]; then
  finish
  notify "Outbid demo: setup failed on machines 45990 and 149624. Nothing is running ($(tail -1 $OUT/teardown.log)). Logs: ~/projects/vast-showcase/$OUT"
  exit 1
fi

# Vast's own view of every instance, every 5 s, while the game runs.
(
  while [ ! -f "$OUT/.done" ]; do
    $V show instances --raw 2>/dev/null | python3 -c "
import json, sys, time
keys = ('id', 'label', 'actual_status', 'intended_status', 'cur_state', 'gpu_util', 'dph_total', 'machine_id', 'gpu_name')
print(json.dumps({'t': time.time(), 'instances': [{k: i.get(k) for k in keys} for i in json.load(sys.stdin)]}))
" >> "$OUT/vast_snapshots.jsonl" 2>/dev/null
    sleep 5
  done
) &
SNAP=$!

echo "$(date -u +%FT%TZ) play on machine $ok" >> "$OUT/run.log"
script -q -e --log-timing "$OUT/term.timing" \
  -c "timeout 3000 python3 -u -m outbid.vast_game play --state $ST --minutes 10 --tick 60 --chat --out $OUT/game" \
  "$OUT/term.log" > /dev/null 2>&1
rc=$?
echo "$(date -u +%FT%TZ) play exit $rc" >> "$OUT/run.log"
touch "$OUT/.done"
wait "$SNAP" 2>/dev/null
finish
echo "$(date -u +%FT%TZ) end, orbio=$(orbio)" >> "$OUT/run.log"

res=$(python3 -c "
import json
s = json.load(open('$OUT/game/summary.json'))
print('valid', s.get('valid'), '| winner', s.get('winner'), '|', ', '.join(f\"{r['seat']} {r['steps']}\" for r in s['rows']))
" 2>/dev/null)
notify "Outbid demo game finished on machine $ok (exit $rc). ${res:-no summary}. $(tail -1 $OUT/teardown.log). Recording: ~/projects/vast-showcase/$OUT. Next: cut the video with demo/make_demo_video.py."
