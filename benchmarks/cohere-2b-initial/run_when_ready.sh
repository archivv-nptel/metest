#!/bin/bash
set -e
cd "$(dirname "$0")"
for i in $(seq 1 240); do
 if [ "$(stat -c %s model/model.safetensors 2>/dev/null || true)" = 4294823566 ]; then break; fi
 sleep 5
done
[ "$(stat -c %s model/model.safetensors)" = 4294823566 ]
sha256sum model/model.safetensors > model.sha256
export OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
.venv/bin/python -u benchmark.py
