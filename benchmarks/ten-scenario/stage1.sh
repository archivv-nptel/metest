#!/bin/bash
set -e
cd "$(dirname "$0")"
P=../asr-benchmark/.venv/bin/python
for m in phonon40 phonon31 phonon40hi mms-hin mms-ben mms-spa mms-fra flite; do $P -u bench.py tts "$m"; done
$P -u bench.py inputs
for m in 2b nano omni whisper; do $P -u bench.py asr "$m"; done
