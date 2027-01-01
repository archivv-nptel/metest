# Ming-3.0-TTS-Tiny — final exact case recovery

2027-01-01: **22/22** genuine synthesis cases completed on two Tesla T4 GPUs. The previously failing long horror/science case was re-run only, applying FP32 KDA recurrence, normalization, inputs and gates with autocast and flash SDP disabled, BF16 model weights and BF16 output boundary. The saved 21 successful receipt rows are exactly unchanged.

- [Raw final WAV](10-long-horror-explainer.wav): 116.32 s, native mono PCM 16-bit, 44,100 Hz; 10,259,502 bytes; SHA-256 `8ed0f4ca3153cc66a352758397918c05903e7a971ce5174c05c4276a4a67a194`.
- Generation time: 982.952974508 s (0.1183× real time); model split 4,498,726,284 + 4,482,271,648 parameters. Peak torch allocation: 9,453,672,448 + 9,235,868,160 bytes. 1,454 layer calls on all 24 layers and norm.
- [Full exact text, case metadata and timing](ming-final-fp32-status.json), [full log](ming-final-fp32.log), [FP32 preflight](publisher-layer-fp32-preflight.json), [all 22 receipt rows](results.json).
- Total: 426.40 s native audio; 3,466.913310919 s combined generation time. Audio decode and waveform non-silence verified; no human quality score or ASR readback claimed for this case.
