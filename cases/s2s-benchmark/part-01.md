# Original local streaming prototype — part 1/1

Source: [verbatim CSV](../../reports/s2s-benchmark.csv). Blank source cells omitted. Numbering follows the original recorded row order.

## Row 1: 1

**turn_id**

```text
1
```

**User_Audio_s**

```text
2.08
```

**STT_ms**

```text
2415.0519169998006
```

**LLM_TTFT_ms**

```text
4867.856230999678
```

**TTS_First_Chunk_ms**

```text
1461.1235770007625
```

**Voice_to_Voice_TTFA_ms**

```text
11744.569972000136
```

**Total_Turn_ms**

```text
20952.773531000275
```

**Peak_RSS_GiB**

```text
3.1074485778808594
```

**transcript**

```text
Hey, can you tell me what you do?
```

**reply**

```text
I'm a Liquid Foundation Model from Liquid AI. I can help with answering questions, providing explanations, and assisting with various tasks using my language model capabilities.
```

**status**

```text
ok
```

**spoken_chunks**

```text
["I'm a Liquid Foundation Model from Liquid AI.", 'I can help with answering questions, providing explanations, and assisting with various tasks using my language model capabilities.']
```

**case**

```text
1
```

**reference**

```text
Hey can you tell me what you do?
```

**raw_input_s**

```text
2.08
```

**profile**

```text
optimized
```

**llm_affinity**

```text
{0, 1, 2, 3}
```

**tts_affinity**

```text
{8, 6, 7}
```

**assistant_audio_s**

```text
10.0
```

## Row 2: 2

**turn_id**

```text
2
```

**User_Audio_s**

```text
4.928
```

**STT_ms**

```text
2643.294082000466
```

**LLM_TTFT_ms**

```text
1244.3711149999217
```

**TTS_First_Chunk_ms**

```text
626.5406890006489
```

**Voice_to_Voice_TTFA_ms**

```text
9828.668162999747
```

**Total_Turn_ms**

```text
21404.49594799975
```

**Peak_RSS_GiB**

```text
3.2127952575683594
```

**transcript**

```text
What does 0.003 millimeters mean, and what is the 99th item?
```

**reply**

```text
0.003 millimeters is 3 micrometers, a very small unit of length used in precision measurements like engineering or biology.

The "99th item" depends on context—could you clarify what list or sequence you're referring to? For example, the 99th Fibonacci number, an item from a product line, or something else entirely?
```

**status**

```text
ok
```

**spoken_chunks**

```text
['zero point zero zero three millimeters is 3 micrometers, a very small unit of length used in precision measurements like engineering or biology.', 'The "ninety-ninth item" depends on context—could you clarify what list or sequence you\'re referring to?', 'For example, the ninety-ninth Fibonacci number, an item from a product line, or something else entirely?']
```

**case**

```text
2
```

**reference**

```text
What does zero point zero zero three millimeters mean and what is the ninety-ninth item?
```

**raw_input_s**

```text
4.96
```

**profile**

```text
optimized
```

**llm_affinity**

```text
{0, 1, 2, 3}
```

**tts_affinity**

```text
{8, 6, 7}
```

**assistant_audio_s**

```text
19.52
```

## Row 3: 3

**turn_id**

```text
3
```

**User_Audio_s**

```text
4.224
```

**STT_ms**

```text
2156.3167090007482
```

**LLM_TTFT_ms**

```text
1992.003097999259
```

**TTS_First_Chunk_ms**

```text
377.52311999975063
```

**Voice_to_Voice_TTFA_ms**

```text
9528.494655999566
```

**Total_Turn_ms**

```text
11532.238889999462
```

**Barge_In_Abort_ms**

```text
214.62822000012238
```

**Peak_RSS_GiB**

```text
3.2127952575683594
```

**transcript**

```text
Tell me a long, scary story about an empty station at midnight.
```

**reply**

```text
The station was silent, save for the hum of distant machinery and the occasional crackle of old power lines. At midnight, the lights flickered on their
```

**status**

```text
interrupted
```

**spoken_chunks**

```text
['The station was silent, save for the hum of distant machinery and the occasional crackle of old power lines.']
```

**case**

```text
3
```

**reference**

```text
Tell me a long, scary story about an empty station at midnight.
```

**raw_input_s**

```text
4.32
```

**profile**

```text
optimized
```

**llm_affinity**

```text
{0, 1, 2, 3}
```

**tts_affinity**

```text
{8, 6, 7}
```

**assistant_audio_s**

```text
0.8569166666666667
```

**LLM_Abort_ms**

```text
14.294935000179976
```

**TTS_Abort_ms**

```text
213.30799699990166
```

**Interrupt_injection_to_clear_ms**

```text
547.9686620001303
```

**Old_packets_after_clear**

```text
0
```

**Discarded_buffered_samples**

```text
15914
```

## Row 4: 5

**turn_id**

```text
4
```

**User_Audio_s**

```text
3.168
```

**STT_ms**

```text
2116.3063670001065
```

**LLM_TTFT_ms**

```text
13842.652866999742
```

**TTS_First_Chunk_ms**

```text
587.7189900002122
```

**Voice_to_Voice_TTFA_ms**

```text
21224.792914999853
```

**Total_Turn_ms**

```text
32229.467782999563
```

**Peak_RSS_GiB**

```text
3.2433624267578125
```

**transcript**

```text
Stop the story and tell me a quick joke instead.
```

**reply**

```text
Sure! Here's a quick one:

Why don't skeletons fight each other?

Because they don't have the guts. 😄

Let me know if you need anything else.
```

**status**

```text
ok
```

**spoken_chunks**

```text
["Sure! Here's a quick one: Why don't skeletons fight each other?", "Because they don't have the guts.", '😄 Let me know if you need anything else.']
```

**case**

```text
5
```

**reference**

```text
Stop the story and tell me a quick joke instead.
```

**raw_input_s**

```text
3.12
```

**profile**

```text
optimized
```

**llm_affinity**

```text
{0, 1, 2, 3}
```

**tts_affinity**

```text
{8, 6, 7}
```

**assistant_audio_s**

```text
7.92
```

## Row 5: 4

**turn_id**

```text
5
```

**User_Audio_s**

```text
3.04
```

**STT_ms**

```text
2208.710171000348
```

**LLM_TTFT_ms**

```text
2273.602528000083
```

**TTS_First_Chunk_ms**

```text
210.883757999909
```

**Voice_to_Voice_TTFA_ms**

```text
9457.711797998854
```

**Total_Turn_ms**

```text
20778.204377998918
```

**Peak_RSS_GiB**

```text
3.2433624267578125
```

**transcript**

```text
What was the exact measurement I mentioned earlier?
```

**reply**

```text
The exact measurement you mentioned earlier was 0.003 millimeters, which equals 3 micrometers.

Let me know if you need anything else!
```

**status**

```text
ok
```

**spoken_chunks**

```text
['The exact measurement you mentioned earlier was zero point zero zero three millimeters,', 'which equals 3 micrometers.', 'Let me know if you need anything else!']
```

**case**

```text
4
```

**reference**

```text
What was the exact measurement I mentioned earlier?
```

**raw_input_s**

```text
3.04
```

**profile**

```text
optimized
```

**llm_affinity**

```text
{0, 1, 2, 3}
```

**tts_affinity**

```text
{8, 6, 7}
```

**assistant_audio_s**

```text
9.2
```

