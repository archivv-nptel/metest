#!/usr/bin/env bash
# Reproduce the successful adapted native PyTorch CPU micro-suite ONLY.
# No ONNX Runtime is invoked. Install the verified native files and official source as described in the report first.
set -euo pipefail
cd "$(dirname "$0")/.."
QUICK_ONLY=1 LIBRA_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 asr-benchmark/.venv/bin/python -u compact-tts-evidence/benchmark.py libra
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 asr-benchmark/.venv/bin/python -u compact-tts-evidence/readback.py nano libra
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 asr-benchmark/.venv/bin/python -u compact-tts-evidence/readback.py omni libra
