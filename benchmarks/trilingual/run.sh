#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
PY=../asr-benchmark/.venv/bin/python
for i in $(seq 1 120); do
 if [ "$(grep -c '"stage": "source"' records.jsonl 2>/dev/null || true)" = 12 ]; then break; fi
 if grep -q '^Traceback' source.log; then echo 'Source stage failed'; exit 1; fi
 sleep 3
done
test "$(grep -c '"stage": "source"' records.jsonl)" = 12
$PY tri.py asr nano initial > source-nano.log 2>&1
$PY tri.py asr omni initial > source-omni.log 2>&1
for i in $(seq 1 180); do
 if grep -q 'BOTH VERIFIED' download.log; then break; fi
 if grep -Eq '^Traceback|^requests.exceptions|^AssertionError' download.log; then echo 'Download failed'; exit 1; fi
 sleep 10
done
grep -q 'BOTH VERIFIED' download.log
$PY tri.py incoming > incoming.log 2>&1
$PY tri.py asr nano initial > incoming-nano.log 2>&1
$PY tri.py asr omni initial > incoming-omni.log 2>&1
$PY tri.py llm > llm.log 2>&1
$PY tri.py speak > reply-tts.log 2>&1
$PY tri.py outgoing > outgoing.log 2>&1
$PY tri.py asr nano final > final-nano.log 2>&1
$PY tri.py asr omni final > final-omni.log 2>&1
echo COMPLETE
