#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY=../asr-benchmark/.venv/bin/python
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false
for ((i=0;i<180;i++)); do
 if "$PY" -c 'from importlib.util import find_spec; assert find_spec("llama_cpp")' >/dev/null 2>&1 && [[ $(wc -l < evidence/onnx-telemetry-disabled.jsonl) -ge 7 ]]; then break; fi
 if grep -q '^error:' evidence/llama-install-gcc.log; then echo "LLAMA build failed";exit 1;fi
 sleep 10
done
"$PY" -c 'import llama_cpp; print("llama_cpp",llama_cpp.__version__)'
# A/B after installs end, to avoid earlier compilation contention.
"$PY" -u phase0_asr.py 2>evidence/bf16-isolated.stderr | tee evidence/bf16-isolated.jsonl
"$PY" -u phase0_onnx.py 2>evidence/onnx-isolated.stderr | tee evidence/onnx-isolated.jsonl
backend=$("$PY" - <<'PY'
import json,statistics
def read(name):return [x for x in map(json.loads,open(name)) if 'wer' in x]
a=read('evidence/bf16-isolated.jsonl');b=read('evidence/onnx-isolated.jsonl')
assert len(a)==len(b)==6
print('q4-onnx' if sum(x['wer'] for x in b)<=sum(x['wer'] for x in a) and statistics.median(x['ms'] for x in b)<statistics.median(x['ms'] for x in a) and max(x['peak_rss_mib'] for x in b)<max(x['peak_rss_mib'] for x in a) else 'bf16')
PY
)
echo "$backend" > evidence/selected-backend.txt
"$PY" -u bench_llm.py 2>evidence/llm.stderr | tee evidence/llm.jsonl
"$PY" -u bench_s2s.py --stt-backend "$backend" --profile overlap --llm-threads 4 --tts-threads 4 --no-pin --no-fast 2>evidence/overlap.stderr | tee evidence/overlap.log
"$PY" -u bench_s2s.py --stt-backend "$backend" --profile balanced --llm-threads 3 --tts-threads 2 --pin --no-fast 2>evidence/balanced.stderr | tee evidence/balanced.log
echo RUN_COMPLETE
