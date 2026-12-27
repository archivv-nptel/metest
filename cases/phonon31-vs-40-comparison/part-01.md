# Phonon 31M vs 40M — part 1/1

Source: [verbatim CSV](../../reports/phonon31-vs-40-comparison.csv). Blank source cells omitted. Numbering follows the original recorded row order.

## Row 1: 01-horror-story

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/01-horror-story.wav](../../benchmarks/cohere-complex-english/01-horror-story.wav) (41.680s)
- [benchmarks/cohere-complex-english/local/01-horror-story.wav](../../benchmarks/cohere-complex-english/local/01-horror-story.wav) (41.680s)
- [benchmarks/cohere-nano-vs-2b/complex-english/01-horror-story.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/01-horror-story.wav) (41.680s)
- [benchmarks/phonon-40m/40M/01-horror-story.wav](../../benchmarks/phonon-40m/40M/01-horror-story.wav) (41.200s)
- [benchmarks/phonon-40m/local/01-horror-story.wav](../../benchmarks/phonon-40m/local/01-horror-story.wav) (41.200s)

**case**

```text
01-horror-story
```

**category**

```text
Suspenseful horror narration
```

**voice**

```text
Maeve
```

**reference**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**31M_audio**

```text
01-horror-story.wav
```

**40M_audio**

```text
01-horror-story.wav
```

**31M_sha256**

```text
4bed753c3fd59968d5852b747345532a394a7021fd993c5ea922f1bc058a0e9c
```

**40M_sha256**

```text
244b6ff8c7beb593e51e7a63804975af32c1b610aac0f7f558ee87fc4d0034cd
```

**31M_duration_s**

```text
41.68
```

**40M_duration_s**

```text
41.2
```

**31M_TTS_s**

```text
10.42957721599987
```

**40M_TTS_s**

```text
20.175108808000005
```

**31M + Nano transcript**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, "Nora, please don't turn around." She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**31M + Nano ASR s**

```text
17.490079716999986
```

**31M + Nano errors**

```text
0
```

**31M + Nano words**

```text
112
```

**31M + Nano WER %**

```text
0.0
```

**31M + Nano differences**

```text
Exact normalized match
```

**31M + 2B transcript**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**31M + 2B ASR s**

```text
59.93805157200018
```

**31M + 2B errors**

```text
3
```

**31M + 2B words**

```text
112
```

**31M + 2B WER %**

```text
2.6785714285714284
```

**31M + 2B differences**

```text
replace: eleven fifty nine → 11 59
```

**40M + Nano transcript**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**40M + Nano ASR s**

```text
22.19385893399999
```

**40M + Nano errors**

```text
3
```

**40M + Nano words**

```text
112
```

**40M + Nano WER %**

```text
2.6785714285714284
```

**40M + Nano differences**

```text
replace: eleven fifty nine → 11 59
```

**40M + 2B transcript**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**40M + 2B ASR s**

```text
47.80408933900003
```

**40M + 2B errors**

```text
3
```

**40M + 2B words**

```text
112
```

**40M + 2B WER %**

```text
2.6785714285714284
```

**40M + 2B differences**

```text
replace: eleven fifty nine → 11 59
```

## Row 2: 02-horror-character

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/02-horror-character.wav](../../benchmarks/cohere-complex-english/02-horror-character.wav) (24.320s)
- [benchmarks/cohere-complex-english/local/02-horror-character.wav](../../benchmarks/cohere-complex-english/local/02-horror-character.wav) (24.320s)
- [benchmarks/cohere-nano-vs-2b/complex-english/02-horror-character.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/02-horror-character.wav) (24.320s)
- [benchmarks/phonon-40m/40M/02-horror-character.wav](../../benchmarks/phonon-40m/40M/02-horror-character.wav) (24.560s)
- [benchmarks/phonon-40m/local/02-horror-character.wav](../../benchmarks/phonon-40m/local/02-horror-character.wav) (24.560s)

**case**

```text
02-horror-character
```

**category**

```text
Designed sinister character voice
```

**voice**

```text
The Thing Under the Stairs
```

**reference**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**31M_audio**

```text
02-horror-character.wav
```

**40M_audio**

```text
02-horror-character.wav
```

**31M_sha256**

```text
2763b64952fcaace29c5ea259da3b9f7eca111c19e296c874dca12e4f1878d70
```

**40M_sha256**

```text
52695e82471438d58211021972dc081dffb6ad75301dd544dbf8a2875a1dec9a
```

**31M_duration_s**

```text
24.32
```

**40M_duration_s**

```text
24.56
```

**31M_TTS_s**

```text
6.822486614999889
```

**40M_TTS_s**

```text
12.648009039000044
```

**31M + Nano transcript**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**31M + Nano ASR s**

```text
11.096634677999987
```

**31M + Nano errors**

```text
0
```

**31M + Nano words**

```text
62
```

**31M + Nano WER %**

```text
0.0
```

**31M + Nano differences**

```text
Exact normalized match
```

**31M + 2B transcript**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**31M + 2B ASR s**

```text
36.03961575099993
```

**31M + 2B errors**

```text
0
```

**31M + 2B words**

```text
62
```

**31M + 2B WER %**

```text
0.0
```

**31M + 2B differences**

```text
Exact normalized match
```

**40M + Nano transcript**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**40M + Nano ASR s**

```text
29.10730443800003
```

**40M + Nano errors**

```text
0
```

**40M + Nano words**

```text
62
```

**40M + Nano WER %**

```text
0.0
```

**40M + Nano differences**

```text
Exact normalized match
```

**40M + 2B transcript**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**40M + 2B ASR s**

```text
16.582480310999927
```

**40M + 2B errors**

```text
0
```

**40M + 2B words**

```text
62
```

**40M + 2B WER %**

```text
0.0
```

**40M + 2B differences**

```text
Exact normalized match
```

## Row 3: 03-technical-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/03-technical-explanation.wav](../../benchmarks/cohere-complex-english/03-technical-explanation.wav) (47.200s)
- [benchmarks/cohere-complex-english/local/03-technical-explanation.wav](../../benchmarks/cohere-complex-english/local/03-technical-explanation.wav) (47.200s)
- [benchmarks/cohere-nano-vs-2b/complex-english/03-technical-explanation.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/03-technical-explanation.wav) (47.200s)
- [benchmarks/phonon-40m/40M/03-technical-explanation.wav](../../benchmarks/phonon-40m/40M/03-technical-explanation.wav) (46.320s)
- [benchmarks/phonon-40m/local/03-technical-explanation.wav](../../benchmarks/phonon-40m/local/03-technical-explanation.wav) (46.320s)

**case**

```text
03-technical-explanation
```

**category**

```text
Software and AI engineering explanation
```

**voice**

```text
Easton
```

**reference**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.
```

**31M_audio**

```text
03-technical-explanation.wav
```

**40M_audio**

```text
03-technical-explanation.wav
```

**31M_sha256**

```text
ee2db452eec6ecb1c8154402b0b049d0485915ea0d24488e51e4c1dc64808a4c
```

**40M_sha256**

```text
bf1b6977fc5a1ba3943ffe4fa2f598cced0f259cca03c1c2e4042f511b45514b
```

**31M_duration_s**

```text
47.2
```

**40M_duration_s**

```text
46.32
```

**31M_TTS_s**

```text
14.167857868000056
```

**40M_TTS_s**

```text
23.729941517000043
```

**31M + Nano transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mass prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, Thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**31M + Nano ASR s**

```text
22.82438116200001
```

**31M + Nano errors**

```text
3
```

**31M + Nano words**

```text
120
```

**31M + Nano WER %**

```text
2.5
```

**31M + Nano differences**

```text
replace: mask → mass
replace: ninety ninth → 99th
```

**31M + 2B transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, Thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**31M + 2B ASR s**

```text
72.42360636900003
```

**31M + 2B errors**

```text
2
```

**31M + 2B words**

```text
120
```

**31M + 2B WER %**

```text
1.6666666666666667
```

**31M + 2B differences**

```text
replace: ninety ninth → 99th
```

**40M + Nano transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, Thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**40M + Nano ASR s**

```text
24.999237194999978
```

**40M + Nano errors**

```text
2
```

**40M + Nano words**

```text
120
```

**40M + Nano WER %**

```text
1.6666666666666667
```

**40M + Nano differences**

```text
replace: ninety ninth → 99th
```

**40M + 2B transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, Thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**40M + 2B ASR s**

```text
52.38270375000002
```

**40M + 2B errors**

```text
2
```

**40M + 2B words**

```text
120
```

**40M + 2B WER %**

```text
1.6666666666666667
```

**40M + 2B differences**

```text
replace: ninety ninth → 99th
```

## Row 4: 04-science-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/04-science-explanation.wav](../../benchmarks/cohere-complex-english/04-science-explanation.wav) (48.080s)
- [benchmarks/cohere-complex-english/local/04-science-explanation.wav](../../benchmarks/cohere-complex-english/local/04-science-explanation.wav) (48.080s)
- [benchmarks/cohere-nano-vs-2b/complex-english/04-science-explanation.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/04-science-explanation.wav) (48.080s)
- [benchmarks/phonon-40m/40M/04-science-explanation.wav](../../benchmarks/phonon-40m/40M/04-science-explanation.wav) (47.520s)
- [benchmarks/phonon-40m/local/04-science-explanation.wav](../../benchmarks/phonon-40m/local/04-science-explanation.wav) (47.520s)

**case**

```text
04-science-explanation
```

**category**

```text
Scientific terminology and explanation
```

**voice**

```text
Zoey
```

**reference**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**31M_audio**

```text
04-science-explanation.wav
```

**40M_audio**

```text
04-science-explanation.wav
```

**31M_sha256**

```text
3328f325095a50bc6265ad9936640b98214785a86f491e933451582b6e5f6c2b
```

**40M_sha256**

```text
e6e5dd233ff94cccc122fa4aa10314151e4b9127c083e58fb99aafa697cc2fb9
```

**31M_duration_s**

```text
48.08
```

**40M_duration_s**

```text
47.52
```

**31M_TTS_s**

```text
16.001751586999944
```

**40M_TTS_s**

```text
17.75647501100002
```

**31M + Nano transcript**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**31M + Nano ASR s**

```text
14.461804458000017
```

**31M + Nano errors**

```text
0
```

**31M + Nano words**

```text
102
```

**31M + Nano WER %**

```text
0.0
```

**31M + Nano differences**

```text
Exact normalized match
```

**31M + 2B transcript**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**31M + 2B ASR s**

```text
53.657408812000085
```

**31M + 2B errors**

```text
0
```

**31M + 2B words**

```text
102
```

**31M + 2B WER %**

```text
0.0
```

**31M + 2B differences**

```text
Exact normalized match
```

**40M + Nano transcript**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**40M + Nano ASR s**

```text
57.08494418400005
```

**40M + Nano errors**

```text
0
```

**40M + Nano words**

```text
102
```

**40M + Nano WER %**

```text
0.0
```

**40M + Nano differences**

```text
Exact normalized match
```

**40M + 2B transcript**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**40M + 2B ASR s**

```text
67.6357487969999
```

**40M + 2B errors**

```text
0
```

**40M + 2B words**

```text
102
```

**40M + 2B WER %**

```text
0.0
```

**40M + 2B differences**

```text
Exact normalized match
```

## Row 5: 05-numbers-structured

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/05-numbers-structured.wav](../../benchmarks/cohere-complex-english/05-numbers-structured.wav) (40.560s)
- [benchmarks/cohere-complex-english/local/05-numbers-structured.wav](../../benchmarks/cohere-complex-english/local/05-numbers-structured.wav) (40.560s)
- [benchmarks/cohere-nano-vs-2b/complex-english/05-numbers-structured.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/05-numbers-structured.wav) (40.560s)
- [benchmarks/phonon-40m/40M/05-numbers-structured.wav](../../benchmarks/phonon-40m/40M/05-numbers-structured.wav) (40.960s)
- [benchmarks/phonon-40m/local/05-numbers-structured.wav](../../benchmarks/phonon-40m/local/05-numbers-structured.wav) (40.960s)

**case**

```text
05-numbers-structured
```

**category**

```text
Numbers, dates, amounts, units, acronyms and an address
```

**voice**

```text
Easton
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**31M_audio**

```text
05-numbers-structured.wav
```

**40M_audio**

```text
05-numbers-structured.wav
```

**31M_sha256**

```text
3be9c32f207f32f15e8fd4f98c228300b08079349c5841b3b54c9b81ab41587d
```

**40M_sha256**

```text
f5595944d891789e47459901923094a838ffb213974959d5cc5742cd34656e41
```

**31M_duration_s**

```text
40.56
```

**40M_duration_s**

```text
40.96
```

**31M_TTS_s**

```text
15.043051581999862
```

**40M_TTS_s**

```text
21.035235805000184
```

**31M + Nano transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to QA-team at example.com. The CPU has eight cores, the RAM is 32GB, and the file is 64.5 MB.
```

**31M + Nano ASR s**

```text
12.080323576000012
```

**31M + Nano errors**

```text
10
```

**31M + Nano words**

```text
87
```

**31M + Nano WER %**

```text
11.494252873563218
```

**31M + Nano differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 millimeters → 03 mm
replace: gigahertz → ghz
insert: ∅ → at
replace: 8 → eight
replace: 32 gb → 32gb
```

**31M + 2B transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa team at example.com. The CPU has 8 cores. The RAM is 32 gigabytes, and the file is 64.5 megabytes.
```

**31M + 2B ASR s**

```text
86.25691918299981
```

**31M + 2B errors**

```text
7
```

**31M + 2B words**

```text
87
```

**31M + 2B WER %**

```text
8.045977011494253
```

**31M + 2B differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 → 03
insert: ∅ → at
replace: gb → gigabytes
replace: mb → megabytes
```

**40M + Nano transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32GB, and the file is 64.5 MB.
```

**40M + Nano ASR s**

```text
18.848620959000073
```

**40M + Nano errors**

```text
8
```

**40M + Nano words**

```text
87
```

**40M + Nano WER %**

```text
9.195402298850574
```

**40M + Nano differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 millimeters → 03 mm
replace: gigahertz → ghz
replace: 32 gb → 32gb
```

**40M + 2B transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 gigabytes, and the file is 64.5 megabytes.
```

**40M + 2B ASR s**

```text
40.28949611100006
```

**40M + 2B errors**

```text
6
```

**40M + 2B words**

```text
87
```

**40M + 2B WER %**

```text
6.896551724137931
```

**40M + 2B differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 → 03
replace: gb → gigabytes
replace: mb → megabytes
```

## Row 6: 06-names-and-homophones

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/06-names-and-homophones.wav](../../benchmarks/cohere-complex-english/06-names-and-homophones.wav) (38.640s)
- [benchmarks/cohere-complex-english/local/06-names-and-homophones.wav](../../benchmarks/cohere-complex-english/local/06-names-and-homophones.wav) (38.640s)
- [benchmarks/cohere-nano-vs-2b/complex-english/06-names-and-homophones.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/06-names-and-homophones.wav) (38.640s)
- [benchmarks/phonon-40m/40M/06-names-and-homophones.wav](../../benchmarks/phonon-40m/40M/06-names-and-homophones.wav) (39.040s)
- [benchmarks/phonon-40m/local/06-names-and-homophones.wav](../../benchmarks/phonon-40m/local/06-names-and-homophones.wav) (39.040s)

**case**

```text
06-names-and-homophones
```

**category**

```text
Rare names, proper nouns, tongue twisters and homophones
```

**voice**

```text
Maeve
```

**reference**

```text
Saoirse O'Connor and Nguyen Thi Minh exchanged notes with Xochitl Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Wroclaw to Ljubljana via Zurich. The courier said that the principal had followed the principle, and that the stationary cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either aisle four or I'll wait for you.
```

**31M_audio**

```text
06-names-and-homophones.wav
```

**40M_audio**

```text
06-names-and-homophones.wav
```

**31M_sha256**

```text
5f0ce0e05bd8c04916526be75b668cd62f816177064c9426bde26244ff7eb7e3
```

**40M_sha256**

```text
593b8a1eab0257f6197ce42e5bea566586bc0f8b52a8a9b1e0ddefb4a7780729
```

**31M_duration_s**

```text
38.64
```

**40M_duration_s**

```text
39.04
```

**31M_TTS_s**

```text
18.020973781000066
```

**40M_TTS_s**

```text
20.53021837899996
```

**31M + Nano transcript**

```text
Ses Earth Connor and Guant E. Min exchanged notes with Zirkshitul Ramirez in Reykjavik. Their colleague, Wojciech Kawalski, traveled from Rooklaw to Lubjornar via Zurich. The courier said that the principal had followed the principal and that the stationery cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either I'll four or I'll wait for you.
```

**31M + Nano ASR s**

```text
28.257864395000013
```

**31M + Nano errors**

```text
13
```

**31M + Nano words**

```text
94
```

**31M + Nano WER %**

```text
13.829787234042554
```

**31M + Nano differences**

```text
replace: saoirse o → ses earth
replace: nguyen thi minh → guant e min
replace: xochitl → zirkshitul
replace: kowalski → kawalski
replace: wroclaw → rooklaw
replace: ljubljana → lubjornar
replace: principle → principal
replace: stationary → stationery
replace: aisle → i ll
```

**31M + 2B transcript**

```text
Sess Earth Connor and Guyan T. E. Min exchanged notes with Zurkshito Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Ruklaw to Lubyona via Zurich. The courier said that the principal had followed the principal and that the stationery cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either I'll four or I'll wait for you.
```

**31M + 2B ASR s**

```text
77.92448283300018
```

**31M + 2B errors**

```text
13
```

**31M + 2B words**

```text
94
```

**31M + 2B WER %**

```text
13.829787234042554
```

**31M + 2B differences**

```text
replace: saoirse o → sess earth
replace: nguyen thi minh → guyan t e min
replace: xochitl → zurkshito
replace: wroclaw → ruklaw
replace: ljubljana → lubyona
replace: principle → principal
replace: stationary → stationery
replace: aisle → i ll
```

**40M + Nano transcript**

```text
So O'Connor and YNTN T Ming exchanged notes with Zocytito Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Rocklaw to Lubiljana via Zurich. The courier said that the principal had followed the principal and that the stationery cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either I'll fall or I'll wait for you.
```

**40M + Nano ASR s**

```text
11.14010684599998
```

**40M + Nano errors**

```text
12
```

**40M + Nano words**

```text
94
```

**40M + Nano WER %**

```text
12.76595744680851
```

**40M + Nano differences**

```text
replace: saoirse → so
replace: nguyen thi minh → yntn t ming
replace: xochitl → zocytito
replace: wroclaw → rocklaw
replace: ljubljana → lubiljana
replace: principle → principal
replace: stationary → stationery
replace: aisle four → i ll fall
```

**40M + 2B transcript**

```text
So O'Seis O'Connor and YNTNT Ming exchanged notes with Zocitito Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Rocklaw to Lubuljana via Zurich. The courier said that the principal had followed the principal and that the stationary cabinet held the stationary. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either I'll fall or I'll wait for you.
```

**40M + 2B ASR s**

```text
52.63826227199979
```

**40M + 2B errors**

```text
14
```

**40M + 2B words**

```text
94
```

**40M + 2B WER %**

```text
14.893617021276595
```

**40M + 2B differences**

```text
replace: saoirse → so o seis
replace: nguyen thi minh → yntnt ming
replace: xochitl → zocitito
replace: wroclaw → rocklaw
replace: ljubljana → lubuljana
replace: principle → principal
replace: stationery → stationary
replace: aisle four → i ll fall
```

## Row 7: 07-dialogue

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/07-dialogue.wav](../../benchmarks/cohere-complex-english/07-dialogue.wav) (35.300s)
- [benchmarks/cohere-complex-english/local/07-dialogue.wav](../../benchmarks/cohere-complex-english/local/07-dialogue.wav) (35.300s)
- [benchmarks/cohere-nano-vs-2b/complex-english/07-dialogue.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/07-dialogue.wav) (35.300s)
- [benchmarks/phonon-40m/40M/07-dialogue.wav](../../benchmarks/phonon-40m/40M/07-dialogue.wav) (35.460s)
- [benchmarks/phonon-40m/local/07-dialogue.wav](../../benchmarks/phonon-40m/local/07-dialogue.wav) (35.460s)

**case**

```text
07-dialogue
```

**category**

```text
Alternating US female and male speakers, interruptions and corrections
```

**voice**

```text
dialogue/derived
```

**reference**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed; the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**31M_audio**

```text
07-dialogue.wav
```

**40M_audio**

```text
07-dialogue.wav
```

**31M_sha256**

```text
35725edae45e7819c64baa7c2ef2914e2ebbeed5e8b7bd4fbb7faf35780492d6
```

**40M_sha256**

```text
d90e36ca0f163d94c3c011d2abdaabb0cdb72af48d36e95c2d75e2603895577a
```

**31M_duration_s**

```text
35.3
```

**40M_duration_s**

```text
35.46
```

**31M_TTS_s**

```text
16.114167447
```

**40M_TTS_s**

```text
23.013574222999978
```

**31M + Nano transcript**

```text
Wait, did you say the backup completed or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed, the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**31M + Nano ASR s**

```text
5.2558820429999855
```

**31M + Nano errors**

```text
0
```

**31M + Nano words**

```text
89
```

**31M + Nano WER %**

```text
0.0
```

**31M + Nano differences**

```text
Exact normalized match
```

**31M + 2B transcript**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed. The real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**31M + 2B ASR s**

```text
52.39771802800033
```

**31M + 2B errors**

```text
0
```

**31M + 2B words**

```text
89
```

**31M + 2B WER %**

```text
0.0
```

**31M + 2B differences**

```text
Exact normalized match
```

**40M + Nano transcript**

```text
Wait, did you say the backup completed or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed, the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**40M + Nano ASR s**

```text
7.966469247000077
```

**40M + Nano errors**

```text
0
```

**40M + Nano words**

```text
89
```

**40M + Nano WER %**

```text
0.0
```

**40M + Nano differences**

```text
Exact normalized match
```

**40M + 2B transcript**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed. The real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**40M + 2B ASR s**

```text
43.11545717099989
```

**40M + 2B errors**

```text
0
```

**40M + 2B words**

```text
89
```

**40M + 2B WER %**

```text
0.0
```

**40M + 2B differences**

```text
Exact normalized match
```

## Row 8: 08-fast-technical

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/08-fast-technical.wav](../../benchmarks/cohere-complex-english/08-fast-technical.wav) (32.555s)
- [benchmarks/cohere-complex-english/local/08-fast-technical.wav](../../benchmarks/cohere-complex-english/local/08-fast-technical.wav) (32.555s)
- [benchmarks/cohere-nano-vs-2b/complex-english/08-fast-technical.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/08-fast-technical.wav) (32.555s)
- [benchmarks/phonon-40m/40M/08-fast-technical.wav](../../benchmarks/phonon-40m/40M/08-fast-technical.wav) (31.947s)
- [benchmarks/phonon-40m/local/08-fast-technical.wav](../../benchmarks/phonon-40m/local/08-fast-technical.wav) (31.947s)

**case**

```text
08-fast-technical
```

**category**

```text
Same explanation at 1.45x speech speed
```

**voice**

```text
dialogue/derived
```

**reference**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.
```

**31M_audio**

```text
08-fast-technical.wav
```

**40M_audio**

```text
08-fast-technical.wav
```

**31M_sha256**

```text
093e4dc9fd86270e43399dbb89db2054e395e7ebb6a8ad8a51f14076b25b4545
```

**40M_sha256**

```text
a07e4d95be45d871cb35d444e359800727fbbd20f28eb4a0fb199403a3a717ee
```

**31M_duration_s**

```text
32.55466666666667
```

**40M_duration_s**

```text
31.947375
```

**31M + Nano transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mass prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 90th percentile. Always measure warm and cold runs separately.
```

**31M + Nano ASR s**

```text
4.870583468999996
```

**31M + Nano errors**

```text
3
```

**31M + Nano words**

```text
120
```

**31M + Nano WER %**

```text
2.5
```

**31M + Nano differences**

```text
replace: mask → mass
replace: ninety ninth → 90th
```

**31M + 2B transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mass prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**31M + 2B ASR s**

```text
46.43431016800014
```

**31M + 2B errors**

```text
3
```

**31M + 2B words**

```text
120
```

**31M + 2B WER %**

```text
2.5
```

**31M + 2B differences**

```text
replace: mask → mass
replace: ninety ninth → 99th
```

**40M + Nano transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mass prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 90 nth percentile. Always measure warm and cold runs separately.
```

**40M + Nano ASR s**

```text
31.23756438500004
```

**40M + Nano errors**

```text
3
```

**40M + Nano words**

```text
120
```

**40M + Nano WER %**

```text
2.5
```

**40M + Nano differences**

```text
replace: mask → mass
replace: ninety ninth → 90 nth
```

**40M + 2B transcript**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 90 nth percentile. Always measure warm and cold runs separately.
```

**40M + 2B ASR s**

```text
80.23420400299983
```

**40M + 2B errors**

```text
2
```

**40M + 2B words**

```text
120
```

**40M + 2B WER %**

```text
1.6666666666666667
```

**40M + 2B differences**

```text
replace: ninety ninth → 90 nth
```

## Row 9: 09-telephone-numbers

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/09-telephone-numbers.wav](../../benchmarks/cohere-complex-english/09-telephone-numbers.wav) (40.560s)
- [benchmarks/cohere-complex-english/local/09-telephone-numbers.wav](../../benchmarks/cohere-complex-english/local/09-telephone-numbers.wav) (40.560s)
- [benchmarks/cohere-nano-vs-2b/complex-english/09-telephone-numbers.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/09-telephone-numbers.wav) (40.560s)
- [benchmarks/phonon-40m/40M/09-telephone-numbers.wav](../../benchmarks/phonon-40m/40M/09-telephone-numbers.wav) (40.960s)
- [benchmarks/phonon-40m/local/09-telephone-numbers.wav](../../benchmarks/phonon-40m/local/09-telephone-numbers.wav) (40.960s)

**case**

```text
09-telephone-numbers
```

**category**

```text
Telephone-band speech, 8 kHz
```

**voice**

```text
dialogue/derived
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**31M_audio**

```text
09-telephone-numbers.wav
```

**40M_audio**

```text
09-telephone-numbers.wav
```

**31M_sha256**

```text
6ae5724dda2db190172ca3830ef0915bf8a19ed80e9972f3d231c093eda6a54c
```

**40M_sha256**

```text
13d8e623d0a37baacd2eafb1afb8149fe24f78854756b5579964b46872c1f016
```

**31M_duration_s**

```text
40.56
```

**40M_duration_s**

```text
40.96
```

**31M + Nano transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to QA-team at example.com. The CPU has eight cores, the RAM is 32GB, and the file is 64.5 MB.
```

**31M + Nano ASR s**

```text
13.305851072999985
```

**31M + Nano errors**

```text
10
```

**31M + Nano words**

```text
87
```

**31M + Nano WER %**

```text
11.494252873563218
```

**31M + Nano differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 millimeters → 03 mm
replace: gigahertz → ghz
insert: ∅ → at
replace: 8 → eight
replace: 32 gb → 32gb
```

**31M + 2B transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa team at example.com. The CPU has 8 cores. The RAM is 32 gigabytes, and the file is 64.5 megabytes.
```

**31M + 2B ASR s**

```text
53.05357399200011
```

**31M + 2B errors**

```text
7
```

**31M + 2B words**

```text
87
```

**31M + 2B WER %**

```text
8.045977011494253
```

**31M + 2B differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 → 03
insert: ∅ → at
replace: gb → gigabytes
replace: mb → megabytes
```

**40M + Nano transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32GB, and the file is 64.5 MB.
```

**40M + Nano ASR s**

```text
9.40930651299982
```

**40M + Nano errors**

```text
8
```

**40M + Nano words**

```text
87
```

**40M + Nano WER %**

```text
9.195402298850574
```

**40M + Nano differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 millimeters → 03 mm
replace: gigahertz → ghz
replace: 32 gb → 32gb
```

**40M + 2B transcript**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 gigabytes, and the file is 64.5 megabytes.
```

**40M + 2B ASR s**

```text
43.039512536000075
```

**40M + 2B errors**

```text
6
```

**40M + 2B words**

```text
87
```

**40M + 2B WER %**

```text
6.896551724137931
```

**40M + 2B differences**

```text
replace: qx 4072 b → qx4072b
replace: 003 → 03
replace: gb → gigabytes
replace: mb → megabytes
```

## Row 10: 10-long-horror-explainer

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/cohere-complex-english/10-long-horror-explainer.wav](../../benchmarks/cohere-complex-english/10-long-horror-explainer.wav) (120.400s)
- [benchmarks/cohere-complex-english/local/10-long-horror-explainer.wav](../../benchmarks/cohere-complex-english/local/10-long-horror-explainer.wav) (120.400s)
- [benchmarks/cohere-nano-vs-2b/complex-english/10-long-horror-explainer.wav](../../benchmarks/cohere-nano-vs-2b/complex-english/10-long-horror-explainer.wav) (120.400s)
- [benchmarks/phonon-40m/40M/10-long-horror-explainer.wav](../../benchmarks/phonon-40m/40M/10-long-horror-explainer.wav) (119.760s)
- [benchmarks/phonon-40m/local/10-long-horror-explainer.wav](../../benchmarks/phonon-40m/local/10-long-horror-explainer.wav) (119.760s)

**case**

```text
10-long-horror-explainer
```

**category**

```text
Long original narrative blending horror and scientific explanation
```

**voice**

```text
Easton
```

**reference**

```text
At twenty minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly forty years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near eleven kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature: its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached twelve forty-three, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.
```

**31M_audio**

```text
10-long-horror-explainer.wav
```

**40M_audio**

```text
10-long-horror-explainer.wav
```

**31M_sha256**

```text
d87af1dcd10213e5e32cf7af696814c4452690cc1b5145b9063d57d120e55403
```

**40M_sha256**

```text
689dedd879467a0c247c3393a33a003a393d34dc43c5ae36d9f29b10d63a4e5b
```

**31M_duration_s**

```text
120.4
```

**40M_duration_s**

```text
119.76
```

**31M_TTS_s**

```text
46.037581659000125
```

**40M_TTS_s**

```text
46.69795737200002
```

**31M + Nano transcript**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked 40 years ago, on the night it was abandoned.
```

**31M + Nano ASR s**

```text
28.034309525000026
```

**31M + Nano errors**

```text
10
```

**31M + Nano words**

```text
340
```

**31M + Nano WER %**

```text
2.9411764705882355
```

**31M + Nano differences**

```text
replace: twenty → 20
replace: forty → 40
replace: seventeen → 17
replace: doctor → dr
replace: eleven → 11
replace: forty → 40
replace: twelve forty three → 12 43
replace: forty → 40
```

**31M + 2B transcript**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked 40 years ago, on the night it was abandoned.
```

**31M + 2B ASR s**

```text
113.16452659499964
```

**31M + 2B errors**

```text
10
```

**31M + 2B words**

```text
340
```

**31M + 2B WER %**

```text
2.9411764705882355
```

**31M + 2B differences**

```text
replace: twenty → 20
replace: forty → 40
replace: seventeen → 17
replace: doctor → dr
replace: eleven → 11
replace: forty → 40
replace: twelve forty three → 12 43
replace: forty → 40
```

**40M + Nano transcript**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked 40 years ago, on the night it was abandoned.
```

**40M + Nano ASR s**

```text
12.67079158499996
```

**40M + Nano errors**

```text
10
```

**40M + Nano words**

```text
340
```

**40M + Nano WER %**

```text
2.9411764705882355
```

**40M + Nano differences**

```text
replace: twenty → 20
replace: forty → 40
replace: seventeen → 17
replace: doctor → dr
replace: eleven → 11
replace: forty → 40
replace: twelve forty three → 12 43
replace: forty → 40
```

**40M + 2B transcript**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked 40 years ago, on the night it was abandoned.
```

**40M + 2B ASR s**

```text
87.63749767599984
```

**40M + 2B errors**

```text
10
```

**40M + 2B words**

```text
340
```

**40M + 2B WER %**

```text
2.9411764705882355
```

**40M + 2B differences**

```text
replace: twenty → 20
replace: forty → 40
replace: seventeen → 17
replace: doctor → dr
replace: eleven → 11
replace: forty → 40
replace: twelve forty three → 12 43
replace: forty → 40
```

