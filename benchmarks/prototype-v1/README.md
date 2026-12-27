# S2S Studio — local streaming voice prototype

Models are hot-loaded once at startup. Audio is in memory (16 kHz float32 input, 24 kHz output); no per-turn files or subprocesses. This is an end-of-utterance speech recognizer, not token-by-token streaming STT. VAD starts speech capture after ~256 ms of consecutive speech, retaining ~224 ms of pre-roll; ends after ~480 ms of silence. Streaming text and audio run in independent bounded queues with turn-specific cancellation. No microphone recording is persisted by the server. Benchmark files are explicitly persisted for reproducibility.

## Run locally
Python 3.12 environment; install `requirements.txt` including CPU PyTorch from its official wheel index if needed. Put the existing models in the paths set via flags, not in the source distribution. Models are not bundled:
- CohereLabs/cohere-transcribe-2.0-nano (BF16; 912,147,414 weight bytes; revision d99838e261282b5198596c33d7a106ca66230ff0)
- gradium/phonon-40m-en (Q8, verified original local files and catalog voices; CC BY-NC 4.0: respect license/permission)
- LiquidAI/LFM3-1.7B-GGUF Q4_K_M (1,099,627,808 bytes; revision cd0c74c575b5c416f3011b5b4c298077f26ca8c2; publisher license LFM1.0)
- Silero VAD ONNX packaged with silero-vad
- Optional Q4 ONNX export from onnx-community/cohere-transcribe-2.0-nano-ONNX (named repository did not publish INT8/Q8 weights; not equivalent).

```sh
python server.py --stt-model /path/to/nano-model --tts-model /path/to/phonon40-model --voices /path/to/voices --llm-model /path/to/LFM3-1.7B-Q4_K_M.gguf
```
Open http://127.0.0.1:8765 from the same computer. Allow microphone access; choose hands-free or push-to-talk. Browser microphone access requires a secure context (localhost is accepted). AudioWorklet resamples microphone audio and sends signed little-endian PCM frames. Playback uses queued Web Audio buffers, cleared on interrupts. Single session limit and loopback binding are intentional; do not expose this server publicly without authentication, TLS, CSRF/origin checks, rate limits, traffic controls, and operational testing. Hardware echo cancellation availability depends on browser/device; no physical loopback echo test has been performed.

Optional API mode is deliberately opt-in: set `OPENAI_COMPAT_BASE_URL`, `OPENAI_COMPAT_MODEL`, and if needed `OPENAI_COMPAT_API_KEY`; launch with `--llm-backend openai`. The default local backend does not contact an external API. API cancellation depends on provider, and has not been benchmarked. No credential values should be printed.

Use `--stt-threads`, `--llm-threads`, and `--tts-threads`; adjust based on measured concurrent profiles; ONNX intra-op/nonspinning config set for latency tests. `ptts.stream()` exposes no duration_delta keyword in 0.10.1; optional server-side engine chunk resampling alters playback speed and pitch, not native model prosody.

## Tests
```sh
python -m unittest -v test_units.py test_pipeline.py
python bench_llm.py
python bench_s2s.py --profile overlap --no-pin --no-fast --llm-threads 4 --tts-threads 4
python bench_s2s.py --profile balanced --stt-threads 6 --llm-threads 3 --tts-threads 2 --pin --no-fast
python bench_s2s.py --profile optimized --stt-threads 6 --llm-threads 4 --tts-threads 3 --pin --fast
```
The benchmark uses synthetic, existing-model-generated test speech, not human microphone capture. It sends frames in real time, including silence; case chronology is 1,2,3 (interrupted),5 (interrupt),4 (memory), so the interruption is during case 3 exactly as specified. First audio times are server emitted samples, not a measured physical loudspeaker. Total turn is time from VAD-estimated last voiced sample to engine finish, not speaker playback end; headless simulated playback timing is measured with an actual clock. Exact evidence is in CSV/JSON and input/output WAVs. Word errors are reported separately from number exactness. A mock concurrency test verifies orchestration only, not model latency.

Default profile: Q4 ONNX, STT 6 threads, LLM 4, TTS 3, pinned Linux affinity and native LLM abort. Use --no-pin or --no-fast when comparing baseline profiles. The measured optimized case 5 raw LLM emitted an emoji despite the prompt; final normalizer now removes emoji and punctuation-only brackets. The exact earlier normalizer is preserved under evidence/normalizer-measured.py; final patch passed a unit check. This is not a physical-device latency test.
