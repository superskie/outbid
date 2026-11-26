#!/usr/bin/env bash
# Store the Vast API key in .env without echoing it to the screen or shell history.
set -eu
cd "$(dirname "$0")"
read -rsp "Paste VAST_API_KEY then press Enter: " K
echo
[ -n "$K" ] || { echo "empty, nothing saved"; exit 1; }
umask 077
grep -v '^VAST_API_KEY=' .env 2>/dev/null > .env.tmp || true
printf 'VAST_API_KEY=%s\n' "$K" >> .env.tmp
mv .env.tmp .env
chmod 600 .env
unset K
echo "saved to $(pwd)/.env"
