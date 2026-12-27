# Compact TTS suite — part 1/1

Source: [verbatim CSV](../../reports/compact-tts-results.csv). Blank source cells omitted. Numbering follows the original recorded row order.

## Row 1: 01-horror-story

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-01-horror-story.wav](../../benchmarks/compact-tts/wav/tiny-voca-01-horror-story.wav) (39.669s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
01-horror-story
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
F2
```

**duration_s**

```text
39.66933
```

**tts_s**

```text
0.69443
```

**rt_speed**

```text
57.1252
```

**peak_rss_mib**

```text
327.359375
```

**asr**

```text
nano
```

**asr_s**

```text
4.009456390000196
```

**metric**

```text
WER
```

**errors**

```text
3
```

**ref_units**

```text
112
```

**error_pct**

```text
2.679
```

**reference**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**readback**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11.59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-01-horror-story.wav
```

**sha256**

```text
3c59b0b08c64994e96050d4444674e2223a85c019007a6f4247dca26d2922dfe
```

## Row 2: 02-horror-character

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-02-horror-character.wav](../../benchmarks/compact-tts/wav/tiny-voca-02-horror-character.wav) (17.099s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
02-horror-character
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
M2
```

**duration_s**

```text
17.09867
```

**tts_s**

```text
0.21867
```

**rt_speed**

```text
78.1934
```

**peak_rss_mib**

```text
334.8984375
```

**asr**

```text
nano
```

**asr_s**

```text
1.82143109499998
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
62
```

**error_pct**

```text
0.0
```

**reference**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**readback**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-02-horror-character.wav
```

**sha256**

```text
ce4cd3a7c552d7675d4b2870c67e28715d42282c3f04f552a06d1962517afb0f
```

## Row 3: 03-technical-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-03-technical-explanation.wav](../../benchmarks/compact-tts/wav/tiny-voca-03-technical-explanation.wav) (44.011s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
03-technical-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
M2
```

**duration_s**

```text
44.01067
```

**tts_s**

```text
0.55578
```

**rt_speed**

```text
79.1865
```

**peak_rss_mib**

```text
356.5
```

**asr**

```text
nano
```

**asr_s**

```text
4.111997732999953
```

**metric**

```text
WER
```

**errors**

```text
5
```

**ref_units**

```text
120
```

**error_pct**

```text
4.167
```

**reference**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.
```

**readback**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During out-or-aggressive generation, the key-value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-03-technical-explanation.wav
```

**sha256**

```text
7b5f5700a060b7f33226b529640dfe7068812ac333d62cd799d5d577e8cce50e
```

## Row 4: 04-science-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-04-science-explanation.wav](../../benchmarks/compact-tts/wav/tiny-voca-04-science-explanation.wav) (45.291s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
04-science-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
F2
```

**duration_s**

```text
45.29067
```

**tts_s**

```text
0.45516
```

**rt_speed**

```text
99.504
```

**peak_rss_mib**

```text
359.84765625
```

**asr**

```text
nano
```

**asr_s**

```text
4.043351886999972
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
102
```

**error_pct**

```text
0.0
```

**reference**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**readback**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-04-science-explanation.wav
```

**sha256**

```text
124304ccc6118a34b52d985cd6cc6bcc2e567b514c0533d6828410a4679f3692
```

## Row 5: 05-numbers-structured

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-05-numbers-structured.wav](../../benchmarks/compact-tts/wav/tiny-voca-05-numbers-structured.wav) (38.389s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
05-numbers-structured
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
M2
```

**duration_s**

```text
38.38933
```

**tts_s**

```text
0.52938
```

**rt_speed**

```text
72.5178
```

**peak_rss_mib**

```text
395.2890625
```

**asr**

```text
nano
```

**asr_s**

```text
3.36964404299988
```

**metric**

```text
WER
```

**errors**

```text
7
```

**ref_units**

```text
87
```

**error_pct**

```text
8.046
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**readback**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32GB, and the file is 64.5 MB.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-05-numbers-structured.wav
```

**sha256**

```text
0288f61aef3752b4b080eb15f3b1f935fdca4d99fc0f79bfc94e48febf77b9dc
```

## Row 6: 06-names-and-homophones

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-06-names-and-homophones.wav](../../benchmarks/compact-tts/wav/tiny-voca-06-names-and-homophones.wav) (34.165s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
06-names-and-homophones
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
F2
```

**duration_s**

```text
34.16533
```

**tts_s**

```text
0.42109
```

**rt_speed**

```text
81.1346
```

**peak_rss_mib**

```text
395.2890625
```

**asr**

```text
nano
```

**asr_s**

```text
2.780512010999928
```

**metric**

```text
WER
```

**errors**

```text
12
```

**ref_units**

```text
94
```

**error_pct**

```text
12.766
```

**reference**

```text
Saoirse O'Connor and Nguyen Thi Minh exchanged notes with Xochitl Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Wroclaw to Ljubljana via Zurich. The courier said that the principal had followed the principle, and that the stationary cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either aisle four or I'll wait for you.
```

**readback**

```text
Sour O'Connor and Nuente Min exchanged notes with Kakitil Ramirez and Reykjavik. Their colleague Wojciech Kowalski traveled from Rocklaw to Ljubljana via Zurich. The courier said that the principal had followed the principal and that the stationary cabinet held the stationary. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said, Either I'll 4 or I'll wait for you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-06-names-and-homophones.wav
```

**sha256**

```text
598140941cf4ca03469e0ae1455cfc5c51b28484c0c219a4a1a8e08fdfe4e5cb
```

## Row 7: 07-dialogue

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-07-dialogue.wav](../../benchmarks/compact-tts/wav/tiny-voca-07-dialogue.wav) (33.092s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
07-dialogue
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
F2; M2
```

**duration_s**

```text
33.092
```

**tts_s**

```text
0.5034
```

**rt_speed**

```text
65.7373
```

**peak_rss_mib**

```text
395.2890625
```

**asr**

```text
nano
```

**asr_s**

```text
2.4990807520000544
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
89
```

**error_pct**

```text
0.0
```

**reference**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed; the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**readback**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed. The real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right! One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-07-dialogue.wav
```

**sha256**

```text
2ba8afb3be2fef169bcbfe6515404fd4888d234ffa99aded2b8ab04850296a73
```

## Row 8: 10-long-horror-explainer

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-10-long-horror-explainer.wav](../../benchmarks/compact-tts/wav/tiny-voca-10-long-horror-explainer.wav) (116.085s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
10-long-horror-explainer
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
M2
```

**duration_s**

```text
116.08533
```

**tts_s**

```text
1.81081
```

**rt_speed**

```text
64.107
```

**peak_rss_mib**

```text
395.2890625
```

**asr**

```text
nano
```

**asr_s**

```text
5.867063463000022
```

**metric**

```text
WER
```

**errors**

```text
11
```

**ref_units**

```text
340
```

**error_pct**

```text
3.235
```

**reference**

```text
At twenty minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly forty years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near eleven kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature: its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached twelve forty-three, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.
```

**readback**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kHz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature. Its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it written in plain English Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed, but when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked 40 years ago, on the night it was abandoned.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-10-long-horror-explainer.wav
```

**sha256**

```text
f3f768fe3d29c1006175b6395f24d13c343c96314b4d13af12f22c2738e5f72a
```

## Row 9: quick-en

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/tiny-voca-quick-en.wav](../../benchmarks/compact-tts/wav/tiny-voca-quick-en.wav) (3.531s)

**model**

```text
tiny-voca
```

**label**

```text
Tiny-Voca 4.537M (F2/M2)
```

**case**

```text
quick-en
```

**suite**

```text
micro
```

**language**

```text
en
```

**voices**

```text
F2
```

**duration_s**

```text
3.53067
```

**tts_s**

```text
0.22472
```

**rt_speed**

```text
15.7114
```

**peak_rss_mib**

```text
324.140625
```

**asr**

```text
nano
```

**asr_s**

```text
0.3518840490000912
```

**metric**

```text
WER
```

**errors**

```text
1
```

**ref_units**

```text
6
```

**error_pct**

```text
16.667
```

**reference**

```text
The tolerance is 0.003 millimeters.
```

**readback**

```text
The tolerance is 0.003, mm.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
tiny-voca-quick-en.wav
```

**sha256**

```text
4f8507a6a4f26b13fb5c69b8ef344b66e05d048857ff1d38a3fc1b59dbe08dbb
```

## Row 10: 01-horror-story

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-01-horror-story.wav](../../benchmarks/compact-tts/wav/sano-heart-01-horror-story.wav) (46.655s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
01-horror-story
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
46.65467
```

**tts_s**

```text
0.48598
```

**rt_speed**

```text
96.0013
```

**peak_rss_mib**

```text
206.2265625
```

**asr**

```text
nano
```

**asr_s**

```text
2.8197346350000316
```

**metric**

```text
WER
```

**errors**

```text
4
```

**ref_units**

```text
112
```

**error_pct**

```text
3.571
```

**reference**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**readback**

```text
The last train had left Blackthorne Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-01-horror-story.wav
```

**sha256**

```text
0bf70fa17316406634c058ca318442647adb3cc9b91e6b73133345e889a11006
```

## Row 11: 02-horror-character

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-02-horror-character.wav](../../benchmarks/compact-tts/wav/sano-heart-02-horror-character.wav) (22.836s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
02-horror-character
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
22.836
```

**tts_s**

```text
0.19039
```

**rt_speed**

```text
119.9406
```

**peak_rss_mib**

```text
206.2265625
```

**asr**

```text
nano
```

**asr_s**

```text
1.4893589140001495
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
62
```

**error_pct**

```text
0.0
```

**reference**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**readback**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-02-horror-character.wav
```

**sha256**

```text
7a529d8315a987d2aa57920a1bb3970c59e72687975184dc21034ecf1ff0f629
```

## Row 12: 03-technical-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-03-technical-explanation.wav](../../benchmarks/compact-tts/wav/sano-heart-03-technical-explanation.wav) (56.139s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
03-technical-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
56.13867
```

**tts_s**

```text
0.46179
```

**rt_speed**

```text
121.5675
```

**peak_rss_mib**

```text
206.2265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.687446528999999
```

**metric**

```text
WER
```

**errors**

```text
2
```

**ref_units**

```text
120
```

**error_pct**

```text
1.667
```

**reference**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.
```

**readback**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-03-technical-explanation.wav
```

**sha256**

```text
87ee2b3cf7cd378c32e1aa957f095436b692014662b21a3bf6a55552d8b24672
```

## Row 13: 04-science-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-04-science-explanation.wav](../../benchmarks/compact-tts/wav/sano-heart-04-science-explanation.wav) (52.593s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
04-science-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
52.59333
```

**tts_s**

```text
0.39205
```

**rt_speed**

```text
134.1502
```

**peak_rss_mib**

```text
206.2265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.5529878729998927
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
102
```

**error_pct**

```text
0.0
```

**reference**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**readback**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-04-science-explanation.wav
```

**sha256**

```text
cbb42f025cf0deb9b18b3a953721b6793ad2cf5b0b8a1cb140a69305791113c9
```

## Row 14: 05-numbers-structured

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-05-numbers-structured.wav](../../benchmarks/compact-tts/wav/sano-heart-05-numbers-structured.wav) (47.203s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
05-numbers-structured
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
47.20267
```

**tts_s**

```text
0.46388
```

**rt_speed**

```text
101.7567
```

**peak_rss_mib**

```text
206.29296875
```

**asr**

```text
nano
```

**asr_s**

```text
2.3396476569998867
```

**metric**

```text
WER
```

**errors**

```text
8
```

**ref_units**

```text
87
```

**error_pct**

```text
9.195
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**readback**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to K Team Exampluscom. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-05-numbers-structured.wav
```

**sha256**

```text
c3f68d740cff0fc7e9f95c2f0f9ee7ddc6731845305dd5ddd59a3d3cd54378f4
```

## Row 15: 06-names-and-homophones

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-06-names-and-homophones.wav](../../benchmarks/compact-tts/wav/sano-heart-06-names-and-homophones.wav) (39.953s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
06-names-and-homophones
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
39.95333
```

**tts_s**

```text
0.30824
```

**rt_speed**

```text
129.619
```

**peak_rss_mib**

```text
206.2265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.6072865510000156
```

**metric**

```text
WER
```

**errors**

```text
16
```

**ref_units**

```text
94
```

**error_pct**

```text
17.021
```

**reference**

```text
Saoirse O'Connor and Nguyen Thi Minh exchanged notes with Xochitl Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Wroclaw to Ljubljana via Zurich. The courier said that the principal had followed the principle, and that the stationary cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either aisle four or I'll wait for you.
```

**readback**

```text
Sowers Okanor and Ngayan Thyman exchanged notes with Zakatil Ramarez in Reykjavik. Their colleague, Wosiak Kowalski, traveled from Rokla to Ljubljana via Zurich. The courier said that the principal had followed the principal, and that the stationary cabinet held the stationary. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial arc. Archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either I'll 4 or I'll wait for you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-06-names-and-homophones.wav
```

**sha256**

```text
89f7d26f180474731885703554633f9fdb4197f63540d0bd6e1bd30fb5ce52cc
```

## Row 16: 07-dialogue

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-07-dialogue.wav](../../benchmarks/compact-tts/wav/sano-heart-07-dialogue.wav) (37.572s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
07-dialogue
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart; hfc-nano
```

**duration_s**

```text
37.572
```

**tts_s**

```text
0.54539
```

**rt_speed**

```text
68.89
```

**peak_rss_mib**

```text
211.73046875
```

**asr**

```text
nano
```

**asr_s**

```text
3.4933630450000237
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
89
```

**error_pct**

```text
0.0
```

**reference**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed; the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**readback**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed, the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right, one record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-07-dialogue.wav
```

**sha256**

```text
a471600f341a5bc9ae5429ae58de7d1b74c5fb53a50b8e89f2656b4c92fcf37c
```

## Row 17: 10-long-horror-explainer

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-10-long-horror-explainer.wav](../../benchmarks/compact-tts/wav/sano-heart-10-long-horror-explainer.wav) (149.265s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
10-long-horror-explainer
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
149.26533
```

**tts_s**

```text
1.19294
```

**rt_speed**

```text
125.1235
```

**peak_rss_mib**

```text
206.2265625
```

**asr**

```text
nano
```

**asr_s**

```text
5.733159604999855
```

**metric**

```text
WER
```

**errors**

```text
10
```

**ref_units**

```text
340
```

**error_pct**

```text
2.941
```

**reference**

```text
At twenty minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly forty years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near eleven kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature: its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached twelve forty-three, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.
```

**readback**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kHz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago on the night it was abandoned.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-10-long-horror-explainer.wav
```

**sha256**

```text
0d1214c1ab294d6b61a6f7f6ca568cc3d37fa97e38677cc121063caa3ebe8c06
```

## Row 18: quick-en

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-heart-quick-en.wav](../../benchmarks/compact-tts/wav/sano-heart-quick-en.wav) (3.915s)

**model**

```text
sano-heart
```

**label**

```text
sanoTTS heart 888k + hfc-nano dialogue
```

**case**

```text
quick-en
```

**suite**

```text
micro
```

**language**

```text
en
```

**voices**

```text
heart
```

**duration_s**

```text
3.91467
```

**tts_s**

```text
0.13952
```

**rt_speed**

```text
28.0579
```

**peak_rss_mib**

```text
206.42578125
```

**asr**

```text
nano
```

**asr_s**

```text
0.33319789899996977
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
6
```

**error_pct**

```text
0.0
```

**reference**

```text
The tolerance is 0.003 millimeters.
```

**readback**

```text
The tolerance is 0.003 millimeters.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-heart-quick-en.wav
```

**sha256**

```text
4d15aa9948d5f82f60e5231a8d705002a245e410acc43620357b26f59fe1056a
```

## Row 19: 01-horror-story

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-01-horror-story.wav](../../benchmarks/compact-tts/wav/sano-nano-01-horror-story.wav) (47.828s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
01-horror-story
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
47.828
```

**tts_s**

```text
0.3913
```

**rt_speed**

```text
122.2274
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.1361021180000535
```

**metric**

```text
WER
```

**errors**

```text
3
```

**ref_units**

```text
112
```

**error_pct**

```text
2.679
```

**reference**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**readback**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-01-horror-story.wav
```

**sha256**

```text
0f4c6a640652a13b1b5e5f7e965af120b60391e4df5e599a003d6698e0a6765a
```

## Row 20: 02-horror-character

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-02-horror-character.wav](../../benchmarks/compact-tts/wav/sano-nano-02-horror-character.wav) (23.476s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
02-horror-character
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
23.476
```

**tts_s**

```text
0.12256
```

**rt_speed**

```text
191.5531
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
1.5763182209998376
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
62
```

**error_pct**

```text
0.0
```

**reference**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**readback**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-02-horror-character.wav
```

**sha256**

```text
a3cab95a92b5aebeded9b6e35b1b5ca4e33f3146746a316671085bb8e148a785
```

## Row 21: 03-technical-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-03-technical-explanation.wav](../../benchmarks/compact-tts/wav/sano-nano-03-technical-explanation.wav) (54.955s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
03-technical-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
54.95467
```

**tts_s**

```text
0.30224
```

**rt_speed**

```text
181.8236
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.3972460449999744
```

**metric**

```text
WER
```

**errors**

```text
2
```

**ref_units**

```text
120
```

**error_pct**

```text
1.667
```

**reference**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.
```

**readback**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-03-technical-explanation.wav
```

**sha256**

```text
bd564f6825b1d33143d1b49b5241edabe7a693004696fb741688b002b55044a5
```

## Row 22: 04-science-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-04-science-explanation.wav](../../benchmarks/compact-tts/wav/sano-nano-04-science-explanation.wav) (51.964s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
04-science-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
51.964
```

**tts_s**

```text
0.2826
```

**rt_speed**

```text
183.8784
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
4.22799044899989
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
102
```

**error_pct**

```text
0.0
```

**reference**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**readback**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-04-science-explanation.wav
```

**sha256**

```text
9f3062e78bb76b2a2bcc70feec5f543d132675855e01c8aa4e037e48be7f9913
```

## Row 23: 05-numbers-structured

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-05-numbers-structured.wav](../../benchmarks/compact-tts/wav/sano-nano-05-numbers-structured.wav) (45.769s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
05-numbers-structured
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
45.76933
```

**tts_s**

```text
0.25072
```

**rt_speed**

```text
182.5544
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.0663606289999734
```

**metric**

```text
WER
```

**errors**

```text
8
```

**ref_units**

```text
87
```

**error_pct**

```text
9.195
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**readback**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to K Team ExamplusCon. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-05-numbers-structured.wav
```

**sha256**

```text
5d21ba5b4964a12f7b0ad291eb96179ab364bcea83d5f05847b7330429455a0f
```

## Row 24: 06-names-and-homophones

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-06-names-and-homophones.wav](../../benchmarks/compact-tts/wav/sano-nano-06-names-and-homophones.wav) (39.495s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
06-names-and-homophones
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
39.49467
```

**tts_s**

```text
0.20191
```

**rt_speed**

```text
195.6073
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.827037948999987
```

**metric**

```text
WER
```

**errors**

```text
15
```

**ref_units**

```text
94
```

**error_pct**

```text
15.957
```

**reference**

```text
Saoirse O'Connor and Nguyen Thi Minh exchanged notes with Xochitl Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Wroclaw to Ljubljana via Zurich. The courier said that the principal had followed the principle, and that the stationary cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either aisle four or I'll wait for you.
```

**readback**

```text
Sowers Okanor and Ngayan Thai Min exchanged notes with Zakatul Ramarez in Reykjavik. Their colleague, Wosiak Kowalski, traveled from Rokla to Ljubljana via Zurich. The courier said that the principal had followed the principal, and that the stationery cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar Paleontological discovery. The handwritten label said either I'll for or I'll wait for you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-06-names-and-homophones.wav
```

**sha256**

```text
c29e4a0c359c5890b1e203ee952234e1ce4f969f685f11eeec7ef514386bdc2f
```

## Row 25: 07-dialogue

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-07-dialogue.wav](../../benchmarks/compact-tts/wav/sano-nano-07-dialogue.wav) (39.640s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
07-dialogue
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano; hfc-nano
```

**duration_s**

```text
39.64
```

**tts_s**

```text
0.24824
```

**rt_speed**

```text
159.6822
```

**peak_rss_mib**

```text
203.22265625
```

**asr**

```text
nano
```

**asr_s**

```text
3.282962032000114
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
89
```

**error_pct**

```text
0.0
```

**reference**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed; the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**readback**

```text
Wait, did you say the backup completed? Or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed, the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-07-dialogue.wav
```

**sha256**

```text
3efbc5d9e1bc0439d3c0f3bfcf52d64e05cf0784206929a2fde225da7278e871
```

## Row 26: 10-long-horror-explainer

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-10-long-horror-explainer.wav](../../benchmarks/compact-tts/wav/sano-nano-10-long-horror-explainer.wav) (147.772s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
10-long-horror-explainer
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
147.772
```

**tts_s**

```text
0.76282
```

**rt_speed**

```text
193.7183
```

**peak_rss_mib**

```text
212.20703125
```

**asr**

```text
nano
```

**asr_s**

```text
6.525899059000039
```

**metric**

```text
WER
```

**errors**

```text
10
```

**ref_units**

```text
340
```

**error_pct**

```text
2.941
```

**reference**

```text
At twenty minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly forty years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near eleven kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature: its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached twelve forty-three, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.
```

**readback**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kHz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-10-long-horror-explainer.wav
```

**sha256**

```text
7db5f3ab0029327acdbfb6aa5cb2fc83cf2099d0cfd2443ad30f6a79915f8396
```

## Row 27: quick-en

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-nano-quick-en.wav](../../benchmarks/compact-tts/wav/sano-nano-quick-en.wav) (3.936s)

**model**

```text
sano-nano
```

**label**

```text
sanoTTS heart-nano 104k + hfc-nano dialogue
```

**case**

```text
quick-en
```

**suite**

```text
micro
```

**language**

```text
en
```

**voices**

```text
heart-nano
```

**duration_s**

```text
3.936
```

**tts_s**

```text
0.10885
```

**rt_speed**

```text
36.1588
```

**peak_rss_mib**

```text
203.44140625
```

**asr**

```text
nano
```

**asr_s**

```text
0.31556232299999465
```

**metric**

```text
WER
```

**errors**

```text
1
```

**ref_units**

```text
6
```

**error_pct**

```text
16.667
```

**reference**

```text
The tolerance is 0.003 millimeters.
```

**readback**

```text
The tolerance is 0.003, mm.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-nano-quick-en.wav
```

**sha256**

```text
efb5c0aec34de0dbe7f9bc93cbe9de3bcf2a229635162d1b90167086f2519e4d
```

## Row 28: 01-horror-story

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-26k-01-horror-story.wav](../../benchmarks/compact-tts/wav/sano-26k-01-horror-story.wav) (43.295s)

**model**

```text
sano-26k
```

**label**

```text
sanoTTS en-hfc-26k (26,435; single voice)
```

**case**

```text
01-horror-story
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
en-hfc-26k
```

**duration_s**

```text
43.29467
```

**tts_s**

```text
0.30321
```

**rt_speed**

```text
142.7877
```

**peak_rss_mib**

```text
132.734375
```

**asr**

```text
nano
```

**asr_s**

```text
3.532630086999916
```

**metric**

```text
WER
```

**errors**

```text
3
```

**ref_units**

```text
112
```

**error_pct**

```text
2.679
```

**reference**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**readback**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-26k-01-horror-story.wav
```

**sha256**

```text
854848db3e60ded0db293f1f8cd24c6a6d3f19d662441df3b9df833c7a051e16
```

## Row 29: 05-numbers-structured

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-26k-05-numbers-structured.wav](../../benchmarks/compact-tts/wav/sano-26k-05-numbers-structured.wav) (40.607s)

**model**

```text
sano-26k
```

**label**

```text
sanoTTS en-hfc-26k (26,435; single voice)
```

**case**

```text
05-numbers-structured
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
en-hfc-26k
```

**duration_s**

```text
40.60667
```

**tts_s**

```text
0.20919
```

**rt_speed**

```text
194.1101
```

**peak_rss_mib**

```text
132.734375
```

**asr**

```text
nano
```

**asr_s**

```text
3.3434878399998524
```

**metric**

```text
WER
```

**errors**

```text
14
```

**ref_units**

```text
87
```

**error_pct**

```text
16.092
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**readback**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 pm, the balance was $1286.47, not $1268.74. The tolerance is 0.003, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send a sample report to cawteam at example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-26k-05-numbers-structured.wav
```

**sha256**

```text
a82d4294488193da2ac5382ed50b84640374aa340eae6ef755d6123a9a9d62ea
```

## Row 30: 07-dialogue

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-26k-07-dialogue.wav](../../benchmarks/compact-tts/wav/sano-26k-07-dialogue.wav) (37.176s)

**model**

```text
sano-26k
```

**label**

```text
sanoTTS en-hfc-26k (26,435; single voice)
```

**case**

```text
07-dialogue
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
en-hfc-26k
```

**duration_s**

```text
37.176
```

**tts_s**

```text
0.1739
```

**rt_speed**

```text
213.7821
```

**peak_rss_mib**

```text
132.734375
```

**asr**

```text
nano
```

**asr_s**

```text
3.2668117149999034
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
89
```

**error_pct**

```text
0.0
```

**reference**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed; the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**readback**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed. The real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-26k-07-dialogue.wav
```

**sha256**

```text
509d264ceddc8148d24717a023accee981b698f3cc680a72a163e3c10db9b323
```

## Row 31: quick-en

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-26k-quick-en.wav](../../benchmarks/compact-tts/wav/sano-26k-quick-en.wav) (3.488s)

**model**

```text
sano-26k
```

**label**

```text
sanoTTS en-hfc-26k (26,435; single voice)
```

**case**

```text
quick-en
```

**suite**

```text
micro
```

**language**

```text
en
```

**voices**

```text
en-hfc-26k
```

**duration_s**

```text
3.488
```

**tts_s**

```text
0.16968
```

**rt_speed**

```text
20.5569
```

**peak_rss_mib**

```text
132.2421875
```

**asr**

```text
nano
```

**asr_s**

```text
0.30173906900017755
```

**metric**

```text
WER
```

**errors**

```text
1
```

**ref_units**

```text
6
```

**error_pct**

```text
16.667
```

**reference**

```text
The tolerance is 0.003 millimeters.
```

**readback**

```text
The tolerance is 0.003, mm.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-26k-quick-en.wav
```

**sha256**

```text
246e2fa2fe48dd2ab47a948121180aad03cbbfb3fd49cd954e7caffc2b2a7b59
```

## Row 32: hi-intro

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-hi-intro.wav](../../benchmarks/compact-tts/wav/sano-native-hi-intro.wav) (7.869s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
hi-intro
```

**suite**

```text
full
```

**language**

```text
hi
```

**voices**

```text
hi-pratham-nano
```

**duration_s**

```text
7.86933
```

**tts_s**

```text
0.17582
```

**rt_speed**

```text
44.7587
```

**peak_rss_mib**

```text
134.29296875
```

**asr**

```text
omni
```

**asr_s**

```text
0.6465573450000193
```

**metric**

```text
CER
```

**errors**

```text
4
```

**ref_units**

```text
82
```

**error_pct**

```text
4.878
```

**reference**

```text
नमस्ते। मेरा नाम आरव है और मुझे विज्ञान पढ़ना बहुत पसंद है। आज हम प्रकाश संश्लेषण के बारे में बात करेंगे।
```

**readback**

```text
नमस्े मेरा नाम आरभ है और मुझे विज्ञान पढ़ना बहुत पसंद है आज हम प्रकाश संक्श्लेषण के बारे में बात करेंगे
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-hi-intro.wav
```

**sha256**

```text
a6e05072f1200b72b7ec1846792a91722b55f8303f653828040743be8ca2ea14
```

## Row 33: hi-numbers

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-hi-numbers.wav](../../benchmarks/compact-tts/wav/sano-native-hi-numbers.wav) (9.448s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
hi-numbers
```

**suite**

```text
full
```

**language**

```text
hi
```

**voices**

```text
hi-pratham-nano
```

**duration_s**

```text
9.448
```

**tts_s**

```text
0.05458
```

**rt_speed**

```text
173.1039
```

**peak_rss_mib**

```text
134.29296875
```

**asr**

```text
omni
```

**asr_s**

```text
0.703788768999857
```

**metric**

```text
CER
```

**errors**

```text
44
```

**ref_units**

```text
103
```

**error_pct**

```text
42.718
```

**reference**

```text
मेरे पास पाँच सौ रुपये हैं। तीन किताबें साठ रुपये की और दो पेंसिल पंद्रह रुपये की हैं। कुल दो सौ दस रुपये हुए, और दो सौ नब्बे रुपये बचे।
```

**readback**

```text
मेरे पास 5 सौ रूपि हैं 3ीन किताबें स रूपिए की और 2ो पेंसिल 15 रूपिए की हैं कुल 210 रूपिए हुए और 29 रूपिए बचे
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-hi-numbers.wav
```

**sha256**

```text
82ba7d8484f5742f9ad96ed4a0cb025d87ccebb124ba4caa064b5e5e5408fccb
```

## Row 34: bn-intro

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-bn-intro.wav](../../benchmarks/compact-tts/wav/sano-native-bn-intro.wav) (9.480s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
bn-intro
```

**suite**

```text
full
```

**language**

```text
bn
```

**voices**

```text
bn-google-nano
```

**duration_s**

```text
9.48
```

**tts_s**

```text
0.0629
```

**rt_speed**

```text
150.7059
```

**peak_rss_mib**

```text
134.29296875
```

**asr**

```text
omni
```

**asr_s**

```text
0.7305898539998452
```

**metric**

```text
CER
```

**errors**

```text
13
```

**ref_units**

```text
85
```

**error_pct**

```text
15.294
```

**reference**

```text
নমস্কার। আমার নাম মীরা, আমি আজ গ্রন্থাগারে এসেছি। বিজ্ঞান নিয়ে একটি বই এবং বাংলায় লেখা একটি গল্প খুঁজছি।
```

**readback**

```text
নমস্তা আমার নাম মিরা আমি আজ গ্রণথাগারে এসেছি বিদ্ধাননি একটি বই এবং বানলায় লেখা একটি গল্প খুরছি
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-bn-intro.wav
```

**sha256**

```text
63c9a6d4a7b39240fc2c06b1c08faad3ed314ab493e7d3eef1f54a66694531ff
```

## Row 35: bn-numbers

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-bn-numbers.wav](../../benchmarks/compact-tts/wav/sano-native-bn-numbers.wav) (10.877s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
bn-numbers
```

**suite**

```text
full
```

**language**

```text
bn
```

**voices**

```text
bn-google-nano
```

**duration_s**

```text
10.87733
```

**tts_s**

```text
0.055
```

**rt_speed**

```text
197.7751
```

**peak_rss_mib**

```text
134.29296875
```

**asr**

```text
omni
```

**asr_s**

```text
1.0801782680000542
```

**metric**

```text
CER
```

**errors**

```text
22
```

**ref_units**

```text
105
```

**error_pct**

```text
20.952
```

**reference**

```text
গ্রন্থাগার সকাল নয়টা থেকে বিকেল চারটা পর্যন্ত খোলা থাকে। নিয়মিত টিকিট আশি টাকা, আর ছাত্রদের টিকিট পঞ্চাশ টাকা। তফাত ত্রিশ টাকা।
```

**readback**

```text
গ্রোণ খাগার সকাল নয়তা থেকে বিকেল চারটা পর্যন্ত খোলা থাকে নিরমিত টিকিত আসি টাকা আর ছত্রদের টিকিত ৫ টাকা তফা ৩ টাকা
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-bn-numbers.wav
```

**sha256**

```text
d83e45fa0efb02194c51b98649f12c0106c7908bc93f2991f0f58d1bbaa94a96
```

## Row 36: zh-intro

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-zh-intro.wav](../../benchmarks/compact-tts/wav/sano-native-zh-intro.wav) (10.056s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
zh-intro
```

**suite**

```text
full
```

**language**

```text
zh
```

**voices**

```text
zh-xiaoya-nano
```

**duration_s**

```text
10.056
```

**tts_s**

```text
0.40926
```

**rt_speed**

```text
24.5714
```

**peak_rss_mib**

```text
135.7890625
```

**asr**

```text
nano
```

**asr_s**

```text
0.7886018350000086
```

**metric**

```text
CER
```

**errors**

```text
0
```

**ref_units**

```text
37
```

**error_pct**

```text
0.0
```

**reference**

```text
你好，我叫小明。我喜欢学习科学。今天我们来讨论植物如何通过光合作用制造自己的食物。
```

**readback**

```text
你好,我叫小明。我喜欢学习科学。今天我们来讨论植物如何通过光合作用制造自己的食物。
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-zh-intro.wav
```

**sha256**

```text
ed6032b1de4e5bc37ded8b84b8776521f21caf660fa915d638ddfc0d5adb0bd9
```

## Row 37: zh-numbers

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-zh-numbers.wav](../../benchmarks/compact-tts/wav/sano-native-zh-numbers.wav) (11.037s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
zh-numbers
```

**suite**

```text
full
```

**language**

```text
zh
```

**voices**

```text
zh-xiaoya-nano
```

**duration_s**

```text
11.03733
```

**tts_s**

```text
0.06055
```

**rt_speed**

```text
182.291
```

**peak_rss_mib**

```text
135.7890625
```

**asr**

```text
nano
```

**asr_s**

```text
0.9001514809999662
```

**metric**

```text
CER
```

**errors**

```text
1
```

**ref_units**

```text
38
```

**error_pct**

```text
2.632
```

**reference**

```text
我有五百元。三本笔记本每本六十元，两支铅笔每支十五元。一共二百一十元，还剩二百九十元。
```

**readback**

```text
我有五百元,三本笔记本每本六十元,两支千笔每支十五元,一共二百一十元,还剩二百九十元。
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-zh-numbers.wav
```

**sha256**

```text
8b75774447110b0b16b3ddcf7d131fa6cad361f111e6cd198f6be1287a0cba1f
```

## Row 38: quick-hi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-quick-hi.wav](../../benchmarks/compact-tts/wav/sano-native-quick-hi.wav) (2.176s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
quick-hi
```

**suite**

```text
micro
```

**language**

```text
hi
```

**voices**

```text
hi-pratham-nano
```

**duration_s**

```text
2.176
```

**tts_s**

```text
0.20184
```

**rt_speed**

```text
10.7806
```

**peak_rss_mib**

```text
134.4375
```

**asr**

```text
omni
```

**asr_s**

```text
0.32818044099985855
```

**metric**

```text
CER
```

**errors**

```text
1
```

**ref_units**

```text
18
```

**error_pct**

```text
5.556
```

**reference**

```text
नमस्ते, मेरा नाम आरव है।
```

**readback**

```text
नमस्ते मेरा नाम आरभ है
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-quick-hi.wav
```

**sha256**

```text
1c446f43a3981f90dcf301b511f1619792a8aaf1327328ca75258043fff90e91
```

## Row 39: quick-bn

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-quick-bn.wav](../../benchmarks/compact-tts/wav/sano-native-quick-bn.wav) (2.347s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
quick-bn
```

**suite**

```text
micro
```

**language**

```text
bn
```

**voices**

```text
bn-google-nano
```

**duration_s**

```text
2.34667
```

**tts_s**

```text
0.02371
```

**rt_speed**

```text
98.9555
```

**peak_rss_mib**

```text
134.4375
```

**asr**

```text
omni
```

**asr_s**

```text
0.22678641800007426
```

**metric**

```text
CER
```

**errors**

```text
18
```

**ref_units**

```text
18
```

**error_pct**

```text
100.0
```

**reference**

```text
নমস্কার, আমার নাম মীরা।
```

**readback**

```text
नमुस्कार आमर नान निरा
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-quick-bn.wav
```

**sha256**

```text
33a302f4e685335b6b5e7a8fb46cd5f115adbca8be8160ff59c647387e1540ce
```

## Row 40: quick-zh

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/sano-native-quick-zh.wav](../../benchmarks/compact-tts/wav/sano-native-quick-zh.wav) (2.283s)

**model**

```text
sano-native
```

**label**

```text
sanoTTS native nano (Hindi/Bengali/Mandarin)
```

**case**

```text
quick-zh
```

**suite**

```text
micro
```

**language**

```text
zh
```

**voices**

```text
zh-xiaoya-nano
```

**duration_s**

```text
2.28267
```

**tts_s**

```text
0.15695
```

**rt_speed**

```text
14.544
```

**peak_rss_mib**

```text
134.4375
```

**asr**

```text
nano
```

**asr_s**

```text
0.5791308960001516
```

**metric**

```text
CER
```

**errors**

```text
0
```

**ref_units**

```text
6
```

**error_pct**

```text
0.0
```

**reference**

```text
你好，我叫小明。
```

**readback**

```text
你好,我叫小明
```

**historical_baseline**

```text
False
```

**wav_file**

```text
sano-native-quick-zh.wav
```

**sha256**

```text
4824b56bb4b3f4412626f39411d9b73f60de1fe1f643b895552fab89d51d1c76
```

## Row 41: quick-en

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/libra-quick-en.wav](../../benchmarks/compact-tts/wav/libra-quick-en.wav) (4.320s)

**model**

```text
libra
```

**label**

```text
Libra-TTS 307M + 114M codec, native PyTorch CPU
```

**case**

```text
quick-en
```

**suite**

```text
micro
```

**language**

```text
en
```

**voices**

```text
nina
```

**duration_s**

```text
4.32
```

**tts_s**

```text
17.86589
```

**rt_speed**

```text
0.2418
```

**peak_rss_mib**

```text
2202.29296875
```

**asr**

```text
nano
```

**asr_s**

```text
0.3586210339999525
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
6
```

**error_pct**

```text
0.0
```

**reference**

```text
The tolerance is 0.003 millimeters.
```

**readback**

```text
The tolerance is 0.003 millimeters.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
libra-quick-en.wav
```

**sha256**

```text
4625f4abdb32431315002de139e239c8cae31fb71ecf641b2a4b4fbb4a74fe76
```

## Row 42: quick-hi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/libra-quick-hi.wav](../../benchmarks/compact-tts/wav/libra-quick-hi.wav) (2.880s)

**model**

```text
libra
```

**label**

```text
Libra-TTS 307M + 114M codec, native PyTorch CPU
```

**case**

```text
quick-hi
```

**suite**

```text
micro
```

**language**

```text
hi
```

**voices**

```text
nina
```

**duration_s**

```text
2.88
```

**tts_s**

```text
10.30418
```

**rt_speed**

```text
0.2795
```

**peak_rss_mib**

```text
2229.5625
```

**asr**

```text
omni
```

**asr_s**

```text
0.27845399300008467
```

**metric**

```text
CER
```

**errors**

```text
18
```

**ref_units**

```text
18
```

**error_pct**

```text
100.0
```

**reference**

```text
नमस्ते, मेरा नाम आरव है।
```

**readback**

```text
ਨਸਤੇ ਮਿਰਾ ਨਾම ਆਰਵ ਹੈ
```

**historical_baseline**

```text
False
```

**wav_file**

```text
libra-quick-hi.wav
```

**sha256**

```text
ef8b28f4f47d21235c3122f787263bb4684c1d129cfed412b5bef9d6f6924117
```

## Row 43: quick-bn

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/libra-quick-bn.wav](../../benchmarks/compact-tts/wav/libra-quick-bn.wav) (2.464s)

**model**

```text
libra
```

**label**

```text
Libra-TTS 307M + 114M codec, native PyTorch CPU
```

**case**

```text
quick-bn
```

**suite**

```text
micro
```

**language**

```text
bn
```

**voices**

```text
nina
```

**duration_s**

```text
2.46446
```

**tts_s**

```text
7.68537
```

**rt_speed**

```text
0.3207
```

**peak_rss_mib**

```text
2229.5625
```

**asr**

```text
omni
```

**asr_s**

```text
0.26473885700011124
```

**metric**

```text
CER
```

**errors**

```text
1
```

**ref_units**

```text
18
```

**error_pct**

```text
5.556
```

**reference**

```text
নমস্কার, আমার নাম মীরা।
```

**readback**

```text
নমস্কার আমার নাম মিরা
```

**historical_baseline**

```text
False
```

**wav_file**

```text
libra-quick-bn.wav
```

**sha256**

```text
9c3dc9be0debb510d3fda9d2a6c80cf2e4a3c030f65f207b9f5a8628670337db
```

## Row 44: quick-zh

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/compact-tts/wav/libra-quick-zh.wav](../../benchmarks/compact-tts/wav/libra-quick-zh.wav) (1.840s)

**model**

```text
libra
```

**label**

```text
Libra-TTS 307M + 114M codec, native PyTorch CPU
```

**case**

```text
quick-zh
```

**suite**

```text
micro
```

**language**

```text
zh
```

**voices**

```text
nina
```

**duration_s**

```text
1.84
```

**tts_s**

```text
5.88603
```

**rt_speed**

```text
0.3126
```

**peak_rss_mib**

```text
2229.5625
```

**asr**

```text
nano
```

**asr_s**

```text
0.20910637899987705
```

**metric**

```text
CER
```

**errors**

```text
0
```

**ref_units**

```text
6
```

**error_pct**

```text
0.0
```

**reference**

```text
你好，我叫小明。
```

**readback**

```text
你好我叫小明。
```

**historical_baseline**

```text
False
```

**wav_file**

```text
libra-quick-zh.wav
```

**sha256**

```text
3b9487bdeabea979f9a7a64acc4abd94426725239cfb74079d1499431fba3690
```

## Row 45: 01-horror-story

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/01-horror-story.wav](../../benchmarks/phonon-40m/40M/01-horror-story.wav) (41.200s)
- [benchmarks/phonon-40m/local/01-horror-story.wav](../../benchmarks/phonon-40m/local/01-horror-story.wav) (41.200s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
01-horror-story
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
Maeve
```

**duration_s**

```text
41.2
```

**tts_s**

```text
20.17511
```

**rt_speed**

```text
2.0421
```

**asr**

```text
nano
```

**asr_s**

```text
22.19385893399999
```

**metric**

```text
WER
```

**errors**

```text
3
```

**ref_units**

```text
112
```

**error_pct**

```text
2.679
```

**reference**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**readback**

```text
The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. 11 59. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-01-horror-story.wav
```

**sha256**

```text
244b6ff8c7beb593e51e7a63804975af32c1b610aac0f7f558ee87fc4d0034cd
```

## Row 46: 02-horror-character

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/02-horror-character.wav](../../benchmarks/phonon-40m/40M/02-horror-character.wav) (24.560s)
- [benchmarks/phonon-40m/local/02-horror-character.wav](../../benchmarks/phonon-40m/local/02-horror-character.wav) (24.560s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
02-horror-character
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
The Thing Under the Stairs
```

**duration_s**

```text
24.56
```

**tts_s**

```text
12.64801
```

**rt_speed**

```text
1.9418
```

**asr**

```text
nano
```

**asr_s**

```text
29.10730443800003
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
62
```

**error_pct**

```text
0.0
```

**reference**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**readback**

```text
Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-02-horror-character.wav
```

**sha256**

```text
52695e82471438d58211021972dc081dffb6ad75301dd544dbf8a2875a1dec9a
```

## Row 47: 03-technical-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/03-technical-explanation.wav](../../benchmarks/phonon-40m/40M/03-technical-explanation.wav) (46.320s)
- [benchmarks/phonon-40m/local/03-technical-explanation.wav](../../benchmarks/phonon-40m/local/03-technical-explanation.wav) (46.320s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
03-technical-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
Easton
```

**duration_s**

```text
46.32
```

**tts_s**

```text
23.72994
```

**rt_speed**

```text
1.952
```

**asr**

```text
nano
```

**asr_s**

```text
24.999237194999978
```

**metric**

```text
WER
```

**errors**

```text
2
```

**ref_units**

```text
120
```

**error_pct**

```text
1.667
```

**reference**

```text
A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.
```

**readback**

```text
A transformer does not process every token independently. Self attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, Thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous 99th percentile. Always measure warm and cold runs separately.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-03-technical-explanation.wav
```

**sha256**

```text
bf1b6977fc5a1ba3943ffe4fa2f598cced0f259cca03c1c2e4042f511b45514b
```

## Row 48: 04-science-explanation

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/04-science-explanation.wav](../../benchmarks/phonon-40m/40M/04-science-explanation.wav) (47.520s)
- [benchmarks/phonon-40m/local/04-science-explanation.wav](../../benchmarks/phonon-40m/local/04-science-explanation.wav) (47.520s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
04-science-explanation
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
Zoey
```

**duration_s**

```text
47.52
```

**tts_s**

```text
17.75648
```

**rt_speed**

```text
2.6762
```

**asr**

```text
nano
```

**asr_s**

```text
57.08494418400005
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
102
```

**error_pct**

```text
0.0
```

**reference**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**readback**

```text
Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-04-science-explanation.wav
```

**sha256**

```text
e6e5dd233ff94cccc122fa4aa10314151e4b9127c083e58fb99aafa697cc2fb9
```

## Row 49: 05-numbers-structured

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/05-numbers-structured.wav](../../benchmarks/phonon-40m/40M/05-numbers-structured.wav) (40.960s)
- [benchmarks/phonon-40m/local/05-numbers-structured.wav](../../benchmarks/phonon-40m/local/05-numbers-structured.wav) (40.960s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
05-numbers-structured
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
Easton
```

**duration_s**

```text
40.96
```

**tts_s**

```text
21.03524
```

**rt_speed**

```text
1.9472
```

**asr**

```text
nano
```

**asr_s**

```text
18.848620959000073
```

**metric**

```text
WER
```

**errors**

```text
8
```

**ref_units**

```text
87
```

**error_pct**

```text
9.195
```

**reference**

```text
The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.
```

**readback**

```text
The fictional invoice number is QX4072B. On December 24, 2026, at 7 35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.03, mm, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 GHz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32GB, and the file is 64.5 MB.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-05-numbers-structured.wav
```

**sha256**

```text
f5595944d891789e47459901923094a838ffb213974959d5cc5742cd34656e41
```

## Row 50: 06-names-and-homophones

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/06-names-and-homophones.wav](../../benchmarks/phonon-40m/40M/06-names-and-homophones.wav) (39.040s)
- [benchmarks/phonon-40m/local/06-names-and-homophones.wav](../../benchmarks/phonon-40m/local/06-names-and-homophones.wav) (39.040s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
06-names-and-homophones
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
Maeve
```

**duration_s**

```text
39.04
```

**tts_s**

```text
20.53022
```

**rt_speed**

```text
1.9016
```

**asr**

```text
nano
```

**asr_s**

```text
11.14010684599998
```

**metric**

```text
WER
```

**errors**

```text
12
```

**ref_units**

```text
94
```

**error_pct**

```text
12.766
```

**reference**

```text
Saoirse O'Connor and Nguyen Thi Minh exchanged notes with Xochitl Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Wroclaw to Ljubljana via Zurich. The courier said that the principal had followed the principle, and that the stationary cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either aisle four or I'll wait for you.
```

**readback**

```text
So O'Connor and YNTN T Ming exchanged notes with Zocytito Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Rocklaw to Lubiljana via Zurich. The courier said that the principal had followed the principal and that the stationery cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either I'll fall or I'll wait for you.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-06-names-and-homophones.wav
```

**sha256**

```text
593b8a1eab0257f6197ce42e5bea566586bc0f8b52a8a9b1e0ddefb4a7780729
```

## Row 51: 07-dialogue

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/07-dialogue.wav](../../benchmarks/phonon-40m/40M/07-dialogue.wav) (35.460s)
- [benchmarks/phonon-40m/local/07-dialogue.wav](../../benchmarks/phonon-40m/local/07-dialogue.wav) (35.460s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
07-dialogue
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
mixed
```

**duration_s**

```text
35.46
```

**tts_s**

```text
23.01357
```

**rt_speed**

```text
1.5408
```

**asr**

```text
nano
```

**asr_s**

```text
7.966469247000077
```

**metric**

```text
WER
```

**errors**

```text
0
```

**ref_units**

```text
89
```

**error_pct**

```text
0.0
```

**reference**

```text
Wait, did you say the backup completed, or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed; the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response, without creating another record. Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**readback**

```text
Wait, did you say the backup completed or the backup was merely scheduled? It was scheduled. Sorry, I mean the dry run completed, the real backup has not started. So the report should say pending, not successful. And what happened to the duplicate request? Um, the server recognized the same request identifier and returned its original response without creating another record. Right. One record, one charge, zero duplicate entries. Please double check that the timestamp is in UTC. Confirmed. I will send the corrected report after the verification finishes.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-07-dialogue.wav
```

**sha256**

```text
d90e36ca0f163d94c3c011d2abdaabb0cdb72af48d36e95c2d75e2603895577a
```

## Row 52: 10-long-horror-explainer

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/phonon-40m/40M/10-long-horror-explainer.wav](../../benchmarks/phonon-40m/40M/10-long-horror-explainer.wav) (119.760s)
- [benchmarks/phonon-40m/local/10-long-horror-explainer.wav](../../benchmarks/phonon-40m/local/10-long-horror-explainer.wav) (119.760s)

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
10-long-horror-explainer
```

**suite**

```text
full
```

**language**

```text
en
```

**voices**

```text
Easton
```

**duration_s**

```text
119.76
```

**tts_s**

```text
46.69796
```

**rt_speed**

```text
2.5646
```

**asr**

```text
nano
```

**asr_s**

```text
12.67079158499996
```

**metric**

```text
WER
```

**errors**

```text
10
```

**ref_units**

```text
340
```

**error_pct**

```text
2.941
```

**reference**

```text
At twenty minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly forty years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near eleven kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature: its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached twelve forty-three, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.
```

**readback**

```text
At 20 minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly 40 years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every 17 seconds, precisely on schedule. Dr. Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near 11 kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly, the monitor displayed a timestamp dated 40 years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached 12 43, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked 40 years ago, on the night it was abandoned.
```

**historical_baseline**

```text
True
```

**wav_file**

```text
phonon40-10-long-horror-explainer.wav
```

**sha256**

```text
689dedd879467a0c247c3393a33a003a393d34dc43c5ae36d9f29b10d63a4e5b
```

## Row 53: hi-intro

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
hi-intro
```

**suite**

```text
full
```

**language**

```text
hi
```

**voices**

```text
Maeve
```

**duration_s**

```text
7.2
```

**tts_s**

```text
1.10298
```

**rt_speed**

```text
6.5278
```

**peak_rss_mib**

```text
299.16796875
```

**asr**

```text
omni
```

**asr_s**

```text
0.6917224719998103
```

**metric**

```text
CER
```

**errors**

```text
4
```

**ref_units**

```text
82
```

**error_pct**

```text
4.878
```

**reference**

```text
नमस्ते। मेरा नाम आरव है और मुझे विज्ञान पढ़ना बहुत पसंद है। आज हम प्रकाश संश्लेषण के बारे में बात करेंगे।
```

**readback**

```text
नमस्ते मेरा नाम आरव है और मुझे विज्ञान पढ़ना बहुत पसंद है आज हम प्रकाश संशेशन के बारे में बात करेंगे
```

**historical_baseline**

```text
False
```

**wav_file**

```text
phonon40-hi-intro.wav
```

**sha256**

```text
15a0be2b40c38b38c562a86697833f6aa481801f0ebcbf91ddeda4a793ec7b5f
```

## Row 54: hi-numbers

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
hi-numbers
```

**suite**

```text
full
```

**language**

```text
hi
```

**voices**

```text
Maeve
```

**duration_s**

```text
9.2
```

**tts_s**

```text
1.02129
```

**rt_speed**

```text
9.0082
```

**peak_rss_mib**

```text
345.1015625
```

**asr**

```text
omni
```

**asr_s**

```text
0.9851020080000126
```

**metric**

```text
CER
```

**errors**

```text
38
```

**ref_units**

```text
103
```

**error_pct**

```text
36.893
```

**reference**

```text
मेरे पास पाँच सौ रुपये हैं। तीन किताबें साठ रुपये की और दो पेंसिल पंद्रह रुपये की हैं। कुल दो सौ दस रुपये हुए, और दो सौ नब्बे रुपये बचे।
```

**readback**

```text
मेरे पास 5 स0 रुपिये हैं 3ीन किताबें सा रुपिये की और 2 पेंसिल 5 रुपियए की हैं कुल 2010 रुपियए हुए और 2स09 रूपियए बचे
```

**historical_baseline**

```text
False
```

**wav_file**

```text
phonon40-hi-numbers.wav
```

**sha256**

```text
15a9a55dc2805035f56ba549a95dcb7414147bc42fcd2cd5ce1de8c35c8a58df
```

## Row 55: quick-en

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
quick-en
```

**suite**

```text
micro
```

**language**

```text
en
```

**voices**

```text
Maeve
```

**duration_s**

```text
3.28
```

**tts_s**

```text
0.79236
```

**rt_speed**

```text
4.1395
```

**peak_rss_mib**

```text
282.72265625
```

**asr**

```text
nano
```

**asr_s**

```text
0.294124082000053
```

**metric**

```text
WER
```

**errors**

```text
2
```

**ref_units**

```text
6
```

**error_pct**

```text
33.333
```

**reference**

```text
The tolerance is 0.003 millimeters.
```

**readback**

```text
The tolerance is 0.03, mm.
```

**historical_baseline**

```text
False
```

**wav_file**

```text
phonon40-quick-en.wav
```

**sha256**

```text
9fe93ce2c2cb57da8bd0bea76ba061078520a5d91116435fba83391c1bd329aa
```

## Row 56: quick-hi

**model**

```text
phonon40
```

**label**

```text
Phonon 40M Q8 (prior exact EN baseline/new HI)
```

**case**

```text
quick-hi
```

**suite**

```text
micro
```

**language**

```text
hi
```

**voices**

```text
Maeve
```

**duration_s**

```text
2.0
```

**tts_s**

```text
0.66278
```

**rt_speed**

```text
3.0176
```

**peak_rss_mib**

```text
412.69140625
```

**asr**

```text
omni
```

**asr_s**

```text
0.20981610100011494
```

**metric**

```text
CER
```

**errors**

```text
0
```

**ref_units**

```text
18
```

**error_pct**

```text
0.0
```

**reference**

```text
नमस्ते, मेरा नाम आरव है।
```

**readback**

```text
नमस्ते मेरा नाम आरव है
```

**historical_baseline**

```text
False
```

**wav_file**

```text
phonon40-quick-hi.wav
```

**sha256**

```text
6ebf4616b760b9b2a3d6df43e2d87f3f5a49d04a17c51eea9274ca52b816e656
```

