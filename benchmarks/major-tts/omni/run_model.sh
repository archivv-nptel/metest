#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
M="$1"; MODEL="$2"; case "$M" in omni) F=omnivoice;; ming) F=ming3_tts;; qwen06|qwen17) F=qwen3_tts;; *) exit 2;; esac
D="$PWD/major-tts-evidence"; mkdir -p "$D/$M"; R=/tmp/major-tts/runtime-portable; cd "$R"
./audiocpp_cli --family "$F" --task tts --model "$MODEL" --backend cpu --mode offline --threads 6 --metrics --log --load-progress 0 --request-sequence "$D/$M-requests.json" --out-dir "$D/$M" > "$D/$M/cli.log" 2>&1
