# Complete local voice AI benchmarking report

**Research archive — 24–27 December 2026.** Scope: the CPU-only speech-to-speech prototype and the STT, LLM, TTS and direct speech translation benchmarks, including actual failures. This report compares observed results, not vendor claims. No paid inference API was used. Models were downloaded when needed; the archive intentionally excludes checkpoint weights, credentials and unrelated files.

## Start here

- [Every audio recording: playable files, durations, sample rates and SHA-256](AUDIO_INDEX.md)
- [Every measured row: full input, output, audio links and exact timings](CASE_INDEX.md)
- [Complete measured source reports and CSVs](reports/)
- [All original benchmark evidence and reproducible scripts](benchmarks/)
- [Original evidence sources and checksums](SOURCE_ARCHIVES.md)
- [File manifest](index/files.csv), [audio manifest](index/audio.csv), [all archive members](index/source-members.csv), [exclusions](index/exclusions.csv)

Archive inventory: **48 verified evidence archives**, **1,343 audio paths** (1,155 unique byte streams, 6.34 hours of unique audio), **1,580 recorded rows** from 25 primary sheets, with 31 Markdown detail pages. Some suites reuse inputs; counts overlap by design. Native audio and pitch-preserving exact-duration copies are separately identified. In textual evidence, 71 path records have historical machine roots normalized; original and resulting SHA-256 are recorded. No audio was regenerated or adjusted for this publication.

## Executive decision matrix

| Use case | Recommended candidate | Why / limits |
| --- | --- | --- |
| English ASR, CPU low latency | Cohere Transcribe 2 Nano 450M BF16 (or optimized tested ONNX) | 3.63× faster than 2B across matched 24 clips; close but not equal accuracy; verify important numbers. |
| English ASR, accuracy priority | Cohere Transcribe 2 2B BF16 | Lower combined word error but significantly greater CPU time and RAM. |
| Hindi / Bengali STT | OmniASR CTC 300M | Best measured Indic recognition in this suite; accuracy still imperfect. |
| Fast small TTS | sano heart-nano 104K | 193.7× realtime on shared long English story; readback WER 2.94%; no subjective MOS. |
| Practical small English TTS | Tiny-Voca 4.5M / Phonon 31M | Tiny-Voca fast and preserved decimal in matched test; Phonon 31M quality, permissive license and practical size. |
| Larger English TTS, accuracy | Breeze TTS2 Q4_K / Qwen3-TTS 1.7B Q8 | Breeze lowest large-suite readback WER 3.38%; Qwen 1.7B 3.58% and faster. Both slower than realtime on CPU. |
| Dialog response, latency | Mythos-WSP Qwen3.5 0.8B Q4 | Optimized prototype 2.12s median first audio; English quality and memory limitations. |
| Dialog response, reliability | LFM3 1.7B Q4_K_M | Stronger measured recall; slower first answer; multilingual arithmetic failures remain. |
| Offline/direct speech translation | SeamlessM4T-v2-Large BF16 | Fastest tested on identical 120-second English/Hindi/Bengali input, not a conversational LLM. |
| True incremental speech translation | SeamlessStreaming BF16 | Early audio before full segment in 78/84 short tests; too slow overall for sustained realtime CPU. |
| French to English specialist | Hibiki 2B BF16 | Faster than Hibiki-Zero on one identical French source; date/name errors remain. |
| Math reasoning | Mythos WSP BF16 (not for live voice) | 3/7 fixed MATH-500 questions vs base 0/7; 2.31× lower total time, not reliable. |

## 1. Hardware and method

All benchmark measurements are from the tested CPU-only Debian x86-64 environment: AMD EPYC 9V74, nine visible CPU threads, approximately 9.7 GiB RAM and 20 GB workspace, no accessible GPU. Thread counts varied by explicitly recorded run (most BF16 translation/LLM 6–8 workers). We separate load time, preprocessing, generation, first audio, output duration and wall time where the original test logged them. TTS speed is output seconds divided by generation seconds; STT/translation realtime speed is source seconds divided by processing seconds. A ratio above 1 means faster than realtime. “120-second equivalent” TTS time is calculated from measured native output duration, not a separate exact 120-second inference. Full data, revisions, runtime flags and checksums appear in the suite scripts/reports. Speech readback WER/CER measures ASR agreement, not human-rated naturalness, translation adequacy or MOS. No cross-language WER/CER aggregation is presented as a single accuracy score.

Source: [prototype hardware receipt](benchmarks/prototype-v1/evidence/hardware.txt).

## 2. STT / ASR

### Cohere paired 24 clips

| Measurement | 2B BF16 | Nano 450M BF16 |
| --- | --- | --- |
| Weights | 4.29 GB | 0.91 GB |
| Peak RAM | 5.11 GiB | 2.02 GiB |
| Total processing | 2,282.20 s | 628.62 s |
| Complex English WER | 3.71% | 4.04% |
| 11 language WER | 7.87% | 9.50% |
| ZH/JA/KO CER | 17.04% | 18.41% |
| 120s complex English | 113.16 s | 28.03 s |
| Winner on 24 paired recordings | 11 strict wins; 10 ties | 3 strict wins; 10 ties (matched/beat on 13/24) |

Both models confused 0.003 mm with 0.03 mm in a precision case. Both struggled with difficult names, fast speech and repetitions; the initial 2B benchmark missed speech at 0/−5 dB and had one unexpectedly expensive empty-waveform case. The 75-call original benchmark includes normal/invalid tests, clean/male/female samples, word-time alignment, short/long, mixed language, codecs, noise and all 14 supported languages.

- [24-pair exact input, both transcripts, errors, timing and hashes](reports/cohere-nano-vs-2b-comparison.csv)
- [75-call report](reports/cohere-transcribe-2-local-report.html), [exact rows](reports/test-results.csv), [input fixtures](benchmarks/cohere-2b-initial/)

### All 14 actual 120-second Cohere 2B inputs

| Language | CPU seconds | Input speed | Error | Audio |
| --- | --- | --- | --- | --- |
| English | 101.91 | 1.18× | WER 7.14% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/en.wav) |
| Arabic | 118.89 | 1.01× | WER 7.22% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/ar.wav) |
| German | 99.15 | 1.21× | WER 8.98% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/de.wav) |
| Greek | 151.09 | 0.79× | WER 9.52% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/el.wav) |
| Spanish | 105.83 | 1.13× | WER 2.58% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/es.wav) |
| French | 127.06 | 0.94× | WER 7.53% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/fr.wav) |
| Italian | 136.03 | 0.88× | WER 0.00% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/it.wav) |
| Japanese | 121.75 | 0.99× | CER 2.68% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/ja.wav) |
| Korean | 124.60 | 0.96× | CER 23.96% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/ko.wav) |
| Dutch | 84.54 | 1.42× | WER 2.79% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/nl.wav) |
| Polish | 144.91 | 0.83× | WER 6.70% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/pl.wav) |
| Portuguese | 97.50 | 1.23× | WER 45.83% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/pt.wav) |
| Vietnamese | 76.93 | 1.56× | WER 3.11% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/vi.wav) |
| Chinese (Mandarin) | 140.72 | 0.85× | CER 24.32% | [Input](benchmarks/cohere-nano-vs-2b/two-minute/zh.wav) |

Input clips are FLEURS-derived and repeated/padded to 120s, not all unique spontaneous speech. Exact transcripts and reference texts are in [results](benchmarks/cohere-2b-two-minute/) and [paired report](reports/cohere-nano-vs-2b-report.html).

### Same ten-scenario multilingual comparison

| Model | English/Spanish/French WER | Hindi/Bengali CER | Median seconds per clip |
| --- | --- | --- | --- |
| Cohere 2B BF16 | 10.87% | 100% | 13.62 |
| Cohere Nano BF16 | 11.96% | 106.67% | 5.48 |
| OmniASR CTC 300M | 16.85% | 6.00% | 4.70 |
| Whisper Small INT8 244M | 12.50% | 52.67% | 9.14 |

CER can exceed 100% because insertions count as errors. Separate short conversation tests: OmniASR Hindi average CER 1.45% vs Whisper 18.03%; Bengali 11.31% vs Whisper 101.52%. These are small original scenario sets, not official language-wide scores. Cohere supports 14 tested languages; it did not reliably recognize Hindi/Bengali.

[All 337 scenario rows](reports/ten-scenario-comparison.csv) · [All multilingual rows](reports/multilingual-results.csv).

## 3. TTS — 14 actual full-story listening versions

The English rows use the same complete horror/science story; the MMS Bengali row uses its Bengali translation and CER. Listen to the pitch-preserving 120-second versions or the original native-duration files. Every link below was matched to the recorded SHA-256.

| Model | Language | Native speech sec | Actual synthesis sec | 120s equivalent sec | Speed × | Readback error | Native | Exact 2:00 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sano-heart-nano-104k | English | 147.77 | 0.763 | 0.619 | 193.72 | WER 2.94% | [Native](listening/sano-nano-long-story.mp3) | [2 min](listening/sano-heart-nano-104k-120s-time-adjusted.wav) |
| sano-26k | English | 131.93 | 0.701 | 0.638 | 188.09 | WER 4.71% | [Native](benchmarks/tts-two-minute-extra/previous/sano-26k-long-story.wav) | [2 min](listening/sano-26k-120s-time-adjusted.wav) |
| sano-heart-888k | English | 149.27 | 1.193 | 0.959 | 125.12 | WER 2.94% | [Native](listening/sano-heart-long-story.mp3) | [2 min](listening/sano-heart-888k-120s-time-adjusted.wav) |
| Tiny-Voca-4.5M | English | 116.09 | 1.811 | 1.872 | 64.11 | WER 3.23% | [Native](listening/tiny-voca-long-story.mp3) | [2 min](listening/Tiny-Voca-4.5M-120s-time-adjusted.wav) |
| Flite-slt | English | 126.00 | 2.032 | 1.935 | 62.01 | WER 4.71% | [Native](benchmarks/tts-two-minute-extra/previous/flite-long-story.wav) | [2 min](listening/Flite-slt-120s-time-adjusted.wav) |
| MMS-VITS-Bengali | Bengali | 185.01 | 36.223 | 23.494 | 5.11 | CER 19.87% | [Native](benchmarks/tts-two-minute-extra/previous/mms-bengali-long-story.wav) | [2 min](listening/MMS-VITS-Bengali-120s-time-adjusted.wav) |
| Phonon-31M-Q8 | English | 120.40 | 46.038 | 45.885 | 2.62 | WER 2.94% | [Native](benchmarks/cohere-complex-english/10-long-horror-explainer.wav) | [2 min](listening/Phonon-31M-Q8-120s-time-adjusted.wav) |
| Phonon-40M-Q8 | English | 119.76 | 46.698 | 46.792 | 2.56 | WER 2.94% | [Native](benchmarks/phonon-40m/40M/10-long-horror-explainer.wav) | [2 min](listening/Phonon-40M-Q8-120s-time-adjusted.wav) |
| Ming-0.5B-Q8 | English | 112.30 | 161.383 | 172.448 | 0.70 | WER 10.00% | [Native](benchmarks/major-tts/ming/ming/10-long-horror-explainer.wav) | [2 min](listening/Ming-0.5B-Q8-120s-time-adjusted.wav) |
| Qwen3-TTS-0.6B-Q8 | English | 138.88 | 221.661 | 191.527 | 0.63 | WER 62.06% | [Native](benchmarks/major-tts/qwen06/qwen06/10-long-horror-explainer.wav) | [2 min](listening/Qwen3-TTS-0.6B-Q8-120s-time-adjusted.wav) |
| Qwen3-TTS-1.7B-Q8 | English | 108.08 | 208.152 | 231.109 | 0.52 | WER 2.94% | [Native](benchmarks/major-tts/qwen17/qwen17/10-long-horror-explainer.wav) | [2 min](listening/Qwen3-TTS-1.7B-Q8-120s-time-adjusted.wav) |
| Breeze-TTS2-Q4 | English | 139.94 | 381.523 | 327.160 | 0.37 | WER 1.76% | [Native](benchmarks/major-tts/breeze/breeze/10-long-horror-explainer.wav) | [2 min](listening/Breeze-TTS2-Q4-120s-time-adjusted.wav) |
| Libra-TTS-0.3B | English | 154.16 | 443.552 | 345.259 | 0.35 | WER 1.76% | [Native](benchmarks/tts-two-minute-extra/previous/libra-long-story.wav) | [2 min](listening/Libra-TTS-0.3B-120s-time-adjusted.wav) |
| OmniVoice-Q8 | English | 139.64 | 1314.460 | 1129.585 | 0.11 | WER 3.82% | [Native](benchmarks/major-tts/omni/omni/10-long-horror-explainer.wav) | [2 min](listening/OmniVoice-Q8-120s-time-adjusted.wav) |

[Exact timings, filenames, tempo factors and SHA-256](reports/all-tts-120s-final-timings.csv).

### Compact model eight-passage matched English suite

| Model | Measured synthesis | Realtime throughput | Readback WER |
| --- | --- | --- | --- |
| Tiny-Voca 4.5M | 5.19s | 70.89× | 3.78% |
| sano heart 888K | 4.04s | 111.92× | 3.98% |
| sano heart-nano 104K | 2.56s | 175.97× | 3.78% |
| Phonon 40M | 185.59s | 2.13× | 3.48% |

Tiny-Voca and sano preserved the decimal in the matched invoice test; Phonon sometimes mispronounced 0.003 as 0.03. The 56-clip compact suite also covered sano 26K, Hindi/Bengali/Mandarin and Libra adapted local PyTorch. Long Libra generated 154.16 seconds in 443.55 seconds with 1.76% English WER. Phonon 31M and 40M were tested on ten complex English inputs; 40M gave a small accuracy improvement but was about 30% slower in the full original suite. English/Hindi Phonon checkpoints are distinct.

[All 56 readbacks, references and timings](reports/compact-tts-results.csv) · [Phonon paired report](reports/phonon31-vs-40-comparison.csv).

### Complete 120-case larger-model suite

| Model | Package GB | Cases | Audio sec | Synthesis sec | Speed | Full EN WER | Long story WER | Dialogue WER |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OmniVoice Q8 | 1.350 | 31 | 537.43 | 3797.67 | 0.142× | 3.88% (39/1006) | 3.82% (13/340) | 0.00% (0/89) |
| Ming 3.0 TTS 0.5B Q8 | 1.742 | 22 | 418.80 | 618.14 | 0.678× | 7.16% (72/1006) | 10.00% (34/340) | 0.00% (0/89) |
| Qwen3-TTS 0.6B Q8 | 1.991 | 25 | 468.88 | 760.89 | 0.616× | 24.06% (242/1006) | 62.06% (211/340) | 0.00% (0/89) |
| Qwen3-TTS 1.7B Q8 | 2.695 | 25 | 444.16 | 847.78 | 0.524× | 3.58% (36/1006) | 2.94% (10/340) | 0.00% (0/89) |
| Breeze TTS2 Q4_K | 2.539 | 17 | 479.50 | 1325.95 | 0.362× | 3.38% (34/1006) | 1.76% (6/340) | 0.00% (0/89) |

Breeze had the best full English readback among the five, Qwen 1.7B close and faster; Ming 0.5B fastest among this large suite. Qwen 0.6B long-form failure is retained, not hidden. OmniVoice had broader language support but was costly on CPU. Larger Ming Tiny MoE was not runnable within hardware capacity. **No human voice-quality rankings are claimed.**

[120 actual rows with exact input, output readback, file and hash](reports/major-tts-results%281%29.csv) · [full report](reports/major-tts-final-report.html).

### Other TTS checkpoints and engines

Phonon 31M EN Q8, Phonon 40M EN and HI Q8, Flite, MMS Bengali/Hindi/Spanish/French, sano native Hindi/Bengali/Mandarin, Tiny-Voca 4.5M, Libra 0.3B, Breeze TTS 2, OmniVoice Q8, Ming 0.5B Q8, Qwen3-TTS 0.6B and 1.7B Q8 were exercised in at least one actual test. Short and long results are separated in the detailed tables. No Bengali Phonon checkpoint was established.

## 4. Conversation LLM and pipeline performance

- Initial local streaming stack: Cohere Nano Q4 ONNX + LiquidAI LFM3-1.7B Q4_K_M + Phonon40M, 15 real turns, eight unit/transport tests, median voice-to-voice first audio 9.83s, barge-in stop about 215 ms after detection, 0 stale packets after clear.
- Optimized Mythos-WSP 0.8B prototype: 2.12s median first audio in the tested configuration, faster but multilingual regressions; this is not a physical microphone or sustained-network latency measurement.
- In ten-scenario testing, Mythos and LFM answered English arithmetic/precision correctly; original Qwen failed both. All three failed direct Hindi/Bengali arithmetic, improved by English relay. LFM showed the strongest measured memory. The 19:00 French appointment was mistranslated by Seamless into 9 o’clock; subsequent LLM answers inherited the error.
- Hindi prototype OmniASR + LFM + Phonon40 HI: median ASR 0.64s, first TTS PCM 28–209ms, sequential first audio about 6.10s. Bengali I/O worked but reliable Bengali conversation did not. Spanish/French Whisper+LFM+MMS first audio median 9.80/12.78s.
- Mythos 44 general checks: non-thinking 17 pass, 5 partial, 14 fail; thinking 1/8 pass under deliberately short 768-token cap. Not a valid test of the published math claim.

[Original app source](benchmarks/prototype-v1/) · [Optimized app source](benchmarks/prototype-v2/) · [V1 actual turns](reports/s2s-benchmark.csv) · [V2 actual turns](reports/mythos-v2-results.csv) · [44 general checks](reports/mythos-capability-benchmark.csv).

### Exact BF16 Mythos WSP math pilot

| Subject | Gold | WSP answer | WSP tokens | WSP CPU sec | Original answer | Original tokens | Original CPU sec |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Algebra | -2 | -2 | 13106 | 544.98 | No final box | 32768 | 1850.85 |
| Counting & Probability | \frac{1}{3} | No final box | 32768 | 1885.60 | No final box | 32768 | 1955.87 |
| Geometry | 8 | 48 | 14480 | 668.72 | No final box | 32768 | 2111.47 |
| Intermediate Algebra | 40 | 0 | 11277 | 485.08 | No final box | 32768 | 2000.68 |
| Number Theory | 9 | 9 | 2837 | 101.00 | No final box | 32768 | 2072.13 |
| Prealgebra | 1 | 1 | 4534 | 184.42 | No final box | 32768 | 2241.84 |
| Precalculus | \sqrt{66} | No final box | 32768 | 2433.48 | No final box | 32768 | 2315.52 |

WSP 3/7 correct (42.86%) vs original 0/7, 2/7 vs 7/7 full-cap failures, 15,967 vs 32,768 mean tokens; 6,303.28 vs 14,548.36 seconds aggregate of seven true thinking questions (2.31×). 20 real calls including publisher demonstration and four nonthinking controls took 23,141.48s. Exact publisher BF16 and matched original BF16 converter: 307 of 320 tensors identical, six substantially changed tensors, seven single-FP32-ULP differences. The publisher reported 58.7% vs 7.3% on MATH-500 (2,000 samples); this seven-subject CPU pilot does not reproduce that study. [Publisher model card](https://huggingface.co/keyvan-ai/Mythos-WSP-Qwen3.5-0.8B).

[Full report](reports/Mythos-WSP-final-report.html) · [All 20 exact final outputs and timings](reports/Mythos-WSP-final-all-20-calls.csv) · [Matched summary](reports/Mythos-WSP-final-summary.csv) · [Reproducibility / selected dataset questions](benchmarks/mythos-wsp-math/). No private reasoning trace is included; final answer, last box, reasoning length/hash and actual runtime are retained.

## 5. Speech-to-speech translation

Direct translators convert spoken content, unlike an interactive dialog LLM.

| Matched 120s source | Model | Native output sec | CPU seconds | Exact listening copy |
| --- | --- | --- | --- | --- |
| English→English | Seamless v2 | 108.94 | 67.71 | [Listen](listening/V2-English-to-English-120s.wav) |
| English→English | SeamlessStreaming | 118.78 | 550.79 | [Listen](listening/Streaming-English-to-English-120s.wav) |
| English→Hindi | Seamless v2 | 123.08 | 105.29 | [Listen](listening/V2-English-to-Hindi-120s.wav) |
| English→Hindi | SeamlessStreaming | 133.04 | 538.17 | [Listen](listening/Streaming-English-to-Hindi-120s.wav) |
| English→Bengali | Seamless v2 (first pass) | 108.16 | 100.86 | [Listen](listening/V2-English-to-Bengali-120s.wav) |
| English→Bengali | SeamlessStreaming | 128.02 | 567.45 | [Listen](listening/Streaming-English-to-Bengali-120s.wav) |
| English→Bengali | Seamless v2 resegmented | 136.00 | 109.63 selected inference | [Native evidence](benchmarks/seamless-v2-initial/) |
| French→English | Hibiki Zero BF16 | 112.00 | 535.33 | [Listen](listening/Hibiki-Zero-French-to-English-120s.wav) |
| French→English | Hibiki 2B BF16 | 116.40 | 402.97 | [Listen](listening/Hibiki-2B-French-to-English-120s.wav) |

V2 English→English 8.13× faster in aggregate, Streaming produced early audio after 1.75s median computation at 2.24s source consumed. Long Bengali resegmentation recovered omitted sentences; all Bengali attempts took 175.64s. English→English readback CER v2 6.10%, Streaming 7.31%; both misheard Fourier. Speaker ID changes do not fix translated text. Bengali speaker IDs 0,1,10,16,38,45,63,72 tested; IDs 1 and 63 lowest readback CER on chosen sample (8.8% each). [ID 1 2:00](listening/V2-Bengali-speaker-001-120s.wav) · [ID 63 2:00](listening/V2-Bengali-speaker-063-120s.wav) · [Voice evidence](reports/V2-Bengali-speaker-comparison.csv).

### All 36 spoken target languages and four cross-directions

V2 completed 84 matched short inference calls (2 English source turns × 36 outputs plus 12 Hindi/Bengali native cross-direction calls) in 241.44s for 340.38s input (1.410×), vs Streaming 628.48s (0.542×). Streaming also completed 16 long chunks. Median short call: V2 2.91s, Streaming 7.27s. Independent ASR readback CER 12.04% vs 15.89%; not semantic translation accuracy. Streaming emitted speech before full input on 78/84 short calls. Each row below links the actual combined output by matching its recorded SHA-256, where the archived file hash exists.

| Language pair | V2 success / seconds / recording | Streaming success / seconds / recording |
| --- | --- | --- |
| ben→eng | 3/3 · 6.04s · [Audio](benchmarks/seamless-v2-36/v2/ben-to-eng-dialogue.wav) | 3/3 · 18.20s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-ben-to-eng-conversation.wav) |
| ben→hin | 3/3 · 6.96s · [Audio](benchmarks/seamless-v2-36/v2/ben-to-hin-dialogue.wav) | 3/3 · 17.93s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-ben-to-hin-conversation.wav) |
| eng→arb | 2/2 · 5.51s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-arb-dialogue.wav) | 2/2 · 15.41s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-arb-conversation.wav) |
| eng→ben | 2/2 · 6.10s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-ben-dialogue.wav) | 2/2 · 16.25s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ben-conversation.wav) |
| eng→cat | 2/2 · 5.43s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-cat-dialogue.wav) | 2/2 · 14.48s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-cat-conversation.wav) |
| eng→ces | 2/2 · 5.68s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-ces-dialogue.wav) | 2/2 · 14.47s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ces-conversation.wav) |
| eng→cmn | 2/2 · 5.18s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-cmn-dialogue.wav) | 2/2 · 14.16s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-cmn-conversation.wav) |
| eng→cym | 2/2 · 6.00s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-cym-dialogue.wav) | 2/2 · 14.48s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-cym-conversation.wav) |
| eng→dan | 2/2 · 5.18s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-dan-dialogue.wav) | 2/2 · 14.31s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-dan-conversation.wav) |
| eng→deu | 2/2 · 5.15s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-deu-dialogue.wav) | 2/2 · 15.13s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-deu-conversation.wav) |
| eng→eng | 2/2 · 6.55s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-eng-dialogue.wav) | 2/2 · 14.32s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-eng-conversation.wav) |
| eng→est | 2/2 · 6.22s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-est-dialogue.wav) | 2/2 · 16.92s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-est-conversation.wav) |
| eng→fin | 2/2 · 6.03s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-fin-dialogue.wav) | 2/2 · 16.44s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-fin-conversation.wav) |
| eng→fra | 2/2 · 6.29s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-fra-dialogue.wav) | 2/2 · 15.07s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-fra-conversation.wav) |
| eng→hin | 2/2 · 5.89s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-hin-dialogue.wav) | 2/2 · 15.25s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-hin-conversation.wav) |
| eng→ind | 2/2 · 6.39s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-ind-dialogue.wav) | 2/2 · 14.71s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ind-conversation.wav) |
| eng→ita | 2/2 · 6.17s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-ita-dialogue.wav) | 2/2 · 15.16s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ita-conversation.wav) |
| eng→jpn | 2/2 · 5.95s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-jpn-dialogue.wav) | 2/2 · 14.99s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-jpn-conversation.wav) |
| eng→kor | 2/2 · 5.46s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-kor-dialogue.wav) | 2/2 · 14.86s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-kor-conversation.wav) |
| eng→mlt | 2/2 · 5.91s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-mlt-dialogue.wav) | 2/2 · 14.97s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-mlt-conversation.wav) |
| eng→nld | 2/2 · 5.61s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-nld-dialogue.wav) | 2/2 · 17.05s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-nld-conversation.wav) |
| eng→pes | 2/2 · 6.66s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-pes-dialogue.wav) | 2/2 · 18.36s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-pes-conversation.wav) |
| eng→pol | 2/2 · 5.97s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-pol-dialogue.wav) | 2/2 · 16.29s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-pol-conversation.wav) |
| eng→por | 2/2 · 5.68s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-por-dialogue.wav) | 2/2 · 16.94s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-por-conversation.wav) |
| eng→ron | 2/2 · 5.77s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-ron-dialogue.wav) | 2/2 · 17.51s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ron-conversation.wav) |
| eng→rus | 2/2 · 6.16s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-rus-dialogue.wav) | 2/2 · 17.19s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-rus-conversation.wav) |
| eng→slk | 2/2 · 6.02s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-slk-dialogue.wav) | 2/2 · 16.40s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-slk-conversation.wav) |
| eng→spa | 2/2 · 5.51s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-spa-dialogue.wav) | 2/2 · 15.46s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-spa-conversation.wav) |
| eng→swe | 2/2 · 5.97s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-swe-dialogue.wav) | 2/2 · 16.94s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-swe-conversation.wav) |
| eng→swh | 2/2 · 5.92s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-swh-dialogue.wav) | 2/2 · 16.38s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-swh-conversation.wav) |
| eng→tel | 2/2 · 5.84s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-tel-dialogue.wav) | 2/2 · 15.85s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tel-conversation.wav) |
| eng→tgl | 2/2 · 6.81s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-tgl-dialogue.wav) | 2/2 · 16.74s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tgl-conversation.wav) |
| eng→tha | 2/2 · 6.80s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-tha-dialogue.wav) | 2/2 · 16.39s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tha-conversation.wav) |
| eng→tur | 2/2 · 5.96s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-tur-dialogue.wav) | 2/2 · 15.39s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-tur-conversation.wav) |
| eng→ukr | 2/2 · 7.28s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-ukr-dialogue.wav) | 2/2 · 16.99s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-ukr-conversation.wav) |
| eng→urd | 2/2 · 6.60s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-urd-dialogue.wav) | 2/2 · 17.17s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-urd-conversation.wav) |
| eng→uzn | 2/2 · 6.82s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-uzn-dialogue.wav) | 2/2 · 16.17s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-uzn-conversation.wav) |
| eng→vie | 2/2 · 5.82s · [Audio](benchmarks/seamless-v2-36/v2/eng-to-vie-dialogue.wav) | 2/2 · 15.43s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-eng-to-vie-conversation.wav) |
| hin→ben | 3/3 · 6.12s · [Audio](benchmarks/seamless-v2-36/v2/hin-to-ben-dialogue.wav) | 3/3 · 11.36s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-hin-to-ben-conversation.wav) |
| hin→eng | 3/3 · 6.05s · [Audio](benchmarks/seamless-v2-36/v2/hin-to-eng-dialogue.wav) | 3/3 · 10.95s · [Audio](benchmarks/seamless-streaming-100/streaming/streaming-hin-to-eng-conversation.wav) |

[Full paired exact translation, source text, readback and timing](reports/seamless-final-exact-output-and-readback.csv) · [All language timings](reports/seamless-final-per-language-timing.csv) · [36 languages report](reports/seamless-v2-36-language-report.html) · [Streaming evidence](benchmarks/seamless-streaming-100/). The short suite is not a full two-minute test in every language.

### Hibiki and LIVoice follow-up

| Model | Source→English | Actual CPU seconds | Native output seconds | Readback CER | Original source / two-minute output |
| --- | --- | --- | --- | --- | --- |
| hibiki-zero-3b-pytorch-bf16 | fr→en | 535.33 | 112.00 | 25.89% | [Source](benchmarks/cohere-2b-two-minute/two-minute/fr.wav) / [Native output](benchmarks/hibiki-zero/fr-120s-to-en.wav) |
| hibiki-zero-3b-pytorch-bf16 | es→en | 541.25 | 115.28 | 13.79% | [Source](benchmarks/cohere-2b-two-minute/two-minute/es.wav) / [Native output](benchmarks/hibiki-zero/es-120s-to-en.wav) |
| hibiki-zero-3b-pytorch-bf16 | pt→en | 551.44 | 118.40 | 15.65% | [Source](benchmarks/cohere-2b-two-minute/two-minute/pt.wav) / [Native output](benchmarks/hibiki-zero/pt-120s-to-en.wav) |
| hibiki-zero-3b-pytorch-bf16 | de→en | 530.33 | 116.88 | 3.85% | [Source](benchmarks/cohere-2b-two-minute/two-minute/de.wav) / [Native output](benchmarks/hibiki-zero/de-120s-to-en.wav) |
| hibiki-2b-pytorch-bf16 | fr→en | 402.97 | 116.40 | 24.17% | [Source](benchmarks/cohere-2b-two-minute/two-minute/fr.wav) / [Native output](benchmarks/hibiki-2b/fr-120s-to-en.wav) |

Hibiki CPU adaptations use verified BF16 official checkpoints and lower-level Moshi runtime; source is actual repeated FLEURS speech. Not a live streaming latency claim (first token ≠ audible PCM). 2B 1.33× faster than Zero on identical French input; neither preserves all dates/names. Zero supports four tested French/Spanish/Portuguese/German→English source languages; 2B tested French only. Tencent LIVoice-Simul 4B weights were inaccessible through local CLI and full runtime requires greater RAM/disk; exact 0.6B checkpoint was unavailable (publisher page 404 / API 401). No audio or timing fabricated. 0.6B supports English↔Chinese, not Hindi/Bengali. [Matched French results](reports/Hibiki-matched-French-comparison.csv).

## 6. End-to-end conversation scenarios

- Ten scenarios, 11 source turns, 4 STT models, 3 LLMs, 9 TTS configurations and Seamless V2; 337 row comparison, 161 audio paths including 52 assembled conversations. [Actual cases and all variants](benchmarks/ten-scenario/), [report](reports/ten-scenario-report.html).
- [English teacher/student 10-minute recording](listening/english-classroom-10min.mp3): 16 subjects, 50 turns, Mythos answers after Nano transcription; teacher corrects geometry, seasons, probability. [Verbatim transcript](reports/english-classroom-transcript.md).
- [English-Spanish museum interpreter 5-minute recording](listening/museum-interpreter-5min.mp3): 20 actual translations, time/ticket errors corrected, [verbatim transcript](reports/museum-interpreter-transcript.md).
- [English–Hindi science](listening/01-english-hindi-science-2min.wav), [Bengali–English library](listening/02-bengali-english-library-2min.wav), [Hindi–Bengali shopping](listening/03-hindi-bengali-shop-2min.wav). [All trilingual case transcripts and timing](reports/trilingual-conversations-and-test-report.md) and [raw outputs](benchmarks/trilingual/).
- [Mythos actual six-turn memory dialogue](listening/Mythos-actual-six-turn-memory-dialogue.wav).

Other audio covers horror/science narration, technical explanation, names/homophones, numbers/dates/code, mixed language, silence/noise, 5 dB telephone, fast speech, long-form and multilingual failure diagnostics. See [Audio index](AUDIO_INDEX.md) and [case detail index](CASE_INDEX.md).

## 7. Reproduce and deploy responsibly

Start with [prototype v1](benchmarks/prototype-v1/) or [optimized v2](benchmarks/prototype-v2/). Individual suite folders retain scripts, manifests, recorded revisions, expected test prompts, model metadata, input/output, metrics and logs. Install only the model package/runtime matching the experiment; downloads are not bundled. Historical scripts may require adjusting `<WORKSPACE>` paths and recreating exact Python/runtime dependencies. This is an evidence publication, not a fresh deployment test.

Recommended architecture: route language first; English Nano STT + Mythos or LFM + small expressive TTS; Hindi/Bengali OmniASR; use independent validation of names, numbers, times and appointments; separate live translation from LLM response generation. Prefer v2 for supported offline translation; streaming model only if throughput is improved.

**Remaining work:** native speaker listening ratings (Bengali especially), accurate Hindi/Bengali conversation/recall, code-switching/noise, 30–60 minute sustained physical microphone/audio playback, simultaneous sessions, network jitter/reconnect, production tail latency and load testing, dependency/licensing review, and larger hardware for blocked checkpoints. All 36 languages have matched short evidence; full two-minute conversational audio for every language remains to be tested.

## 8. Attribution and distribution boundaries

Original generated prompts and synthetic test audio are research artifacts. FLEURS source clips come from [Google FLEURS](https://huggingface.co/datasets/google/fleurs) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribution is to the Google FLEURS dataset and its contributors. Some inputs were repeated, resampled, concatenated, or padded to fixed duration, and listenable versions were pitch-preserving tempo-adjusted. Original authors retain rights to their work. Benchmark model cards and package licenses apply separately; noncommercial models (e.g. SeamlessM4T family, Phonon 40M and Breeze weights) are research-use evaluations, not a grant of commercial rights. No gated model weights, third-party model binaries or authentication tokens are published. Exact tested math question references are identified in the pinned HuggingFaceH4/MATH-500 sample; the full 500-question dataset was not redistributed.

This repository reproduces observed tests, not publisher marketing claims, and is not a production deployment.
