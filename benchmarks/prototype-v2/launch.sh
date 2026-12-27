#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
choice="${1:-mythos}"
case "$choice" in
 mythos) model="../models/mythos-wsp/Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf";;
 base) model="../../multilingual/models/qwen-0.8b/Qwen3.5-0.8B-Q4_K_M.gguf";;
 lfm) model="../../models/llm/LFM3-1.7B-Q4_K_M.gguf";;
 *) echo "Use mythos, base, or lfm";exit 2;;
esac
[[ -f "$model" ]] || { echo "Missing model: $model";exit 1; }
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1
../runtime/llama-b13712/llama-server --offline --no-webui --no-ui-mcp-proxy -m "$model" --host 127.0.0.1 --port 8081 -c 4096 -t 4 -tb 4 -np 1 --cache-reuse 256 --cache-ram 512 --checkpoint-min-step 64 --jinja > evidence/launch-server.log 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' EXIT
../../../asr-benchmark/.venv/bin/python - <<'PY'
import time,httpx
with httpx.Client(trust_env=False,timeout=1) as c:
 for _ in range(120):
  try:
   if c.get('http://127.0.0.1:8081/health').status_code==200:break
  except httpx.HTTPError:pass
  time.sleep(.5)
 else:raise SystemExit('Local model server did not start')
PY
../../../asr-benchmark/.venv/bin/python server.py --llm-backend server --stt-backend bf16
