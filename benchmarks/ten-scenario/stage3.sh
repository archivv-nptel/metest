#!/bin/bash
set -e
cd "$(dirname "$0")"
P=../asr-benchmark/.venv/bin/python
$P -u translate.py source
for m in mythos base lfm; do $P -u llm.py "$m"; $P -u llm.py "$m" relay-llm; done
$P -u translate.py reply
