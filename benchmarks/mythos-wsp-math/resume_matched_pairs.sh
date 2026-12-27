#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ROOT=$(realpath ../..)
PY="$ROOT/asr-benchmark/.venv/bin/python"
SERVER="$ROOT/s2s-studio/v2/runtime/llama-b13712/llama-server"
WSP="$PWD/mythos/Mythos-WSP-Qwen3.5-0.8B-bf16.gguf"
BASE="$PWD/Qwen3.5-0.8B-matched-base-bf16.gguf"
# Wait for existing single download, not a duplicate.
for ((i=0;i<360;i++)); do [[ -f "$WSP" ]] && break; sleep 5; done
printf '%s  %s\n' c5a1fcfc7aa505b6f5726bf0765b2d423dd232900b3ca12d2e0e28673b27d3fc "$WSP" | sha256sum -c -
run_case() {
  local model=$1 file=$2 limit=$3 pid
  if "$PY" - "$model" "$limit" <<'PY'
import json,sys
m,n=sys.argv[1],int(sys.argv[2]);jobs=['publisher-demo']+[s['unique_id'] for s in json.load(open('sample.json'))]; done={(j['model'],j['mode'],j['id']) for l in open('results/wsp-math-results.jsonl') if (j:=json.loads(l)).get('status')=='ok'};sys.exit(0 if all((m,'thinking',j) in done for j in jobs[:n]) else 1)
PY
  then echo "Skip verified $model $limit"; return 0; fi
  "$SERVER" -m "$file" --host 127.0.0.1 --port 8768 -t 8 -c 34816 --reasoning-format deepseek --reasoning-budget -1 --cache-type-k bf16 --cache-type-v bf16 --parallel 1 >"$model-pair-$limit-server.log" 2>&1 & pid=$!
  trap 'kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' RETURN
  for ((i=0;i<120;i++)); do curl -fsS http://127.0.0.1:8768/health >/dev/null 2>&1 && break; kill -0 "$pid"; sleep 2; done
  WSP_LIMIT="$limit" "$PY" run_math.py "$model" thinking >"$model-pair-$limit.log" 2>&1
  kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true; trap - RETURN
  "$PY" report.py
  tail -n1 "$model-pair-$limit.log" | cut -c1-500
}
# First uninterrupted remaining WSP call, then restore matching baseline from pinned base.
run_case mythos-bf16 "$WSP" 4
if [[ ! -f "$BASE" ]]; then
  "$PY" download.py base >restore-base.log 2>&1
  git clone --depth 1 --branch b13712 https://github.com/ggml-org/llama.cpp.git /tmp/wsp-llama-src >restore-converter.log 2>&1
  test "$(git -C /tmp/wsp-llama-src rev-parse HEAD)" = 0376b39f91ade6d482b3a863771cb18114c6fa9e
  ln -s /tmp/wsp-llama-src llama-src
  "$PY" convert_base_matched.py >restore-convert.log 2>&1
  printf '%s  %s\n' 72ca38c2233daadccedaab6d43b6cce4a0d0f9fa5946e68f370203791b810991 "$BASE" | sha256sum -c -
  printf '%s  %s\n' 04b1c301231dd422b8860db31311ab2721511346a32cb1e079c4c4e5f1fe4696 base/model.safetensors-00001-of-00001.safetensors | sha256sum -c -
  rm -- base/model.safetensors-00001-of-00001.safetensors
fi
for limit in 4 5 6 7 8; do
  run_case mythos-bf16 "$WSP" "$limit"
  run_case base-bf16 "$BASE" "$limit"
done
