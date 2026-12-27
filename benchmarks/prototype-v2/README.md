# Speech-to-speech Studio v2: Mythos-WSP experimental

Separate tested upgrade; v1 remains intact. Fast voice first PCM does not establish conversation quality. See the benchmark report and CSV.

## Assets and setup

Model: keyvan-ai/Mythos-WSP-Qwen3.5-0.8B, revision 80959c590c4ace2a85732f2cf5890b986d841c35, Apache-2.0. Original BF16 publisher checksum verified and local Q4_K_M quantization made using official llama.cpp b13712. Exact sizes and hashes in model-manifest.json.

Place this archive in s2s-studio/v2/app. Install official b13712 Linux CPU runtime into s2s-studio/v2/runtime/llama-b13712. Download the exact verified BF16 GGUF into s2s-studio/v2/models/mythos-wsp/, quantize with llama-quantize input output Q4_K_M 6. Reuse previous Studio and ASR benchmark directories, dependencies and models. We do not redistribute weight files or gated/noncommercial voices.

Run: bash launch.sh mythos. Local browser URL http://127.0.0.1:8765. Experimental alternatives: bash launch.sh base or bash launch.sh lfm. This launches a local-only persistent llama-server at 127.0.0.1:8081 and a FastAPI UI. Optional checkbox enables explicit thinking turns (up to 2048 tokens, slower); default is non-thinking. Greedy decoding default; launch Python server with --sampling user to choose the user-proposed sampler. Switch language to clear completed history and load only active STT/TTS. Phonon 40M en/hi, MMS bn/es/fr, OmniASR hi/bn, Cohere Nano BF16 en/es/fr. Native PyTorch VAD. No ONNX inference, no outgoing inference calls.

Tests: ../../../asr-benchmark/.venv/bin/python -m unittest test_units test_pipeline test_server test_router. Reproduce benchmark via stt_bench.py, run_benchmark.py base mythos, sampler_bench.py, abort_bench.py. Preserve existing evidence directory before rerunning (some scripts append). Full raw logs and WAVs are included; physical microphone and speaker behavior not tested. Phonon 40M and MMS licenses are noncommercial, require appropriate rights for commercial deployment.
