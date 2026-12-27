#!/bin/bash
set -e
cd "$(dirname "$0")"
P=../asr-benchmark/.venv/bin/python
for m in mythos base lfm; do $P -u llm.py "$m"; done
for m in phonon40 phonon40hi mms-ben mms-spa mms-fra; do $P -u bench.py reply-tts "$m"; done
