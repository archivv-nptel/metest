# Optimized local Mythos prototype — part 1/1

Source: [verbatim CSV](../../reports/mythos-v2-results.csv). Blank source cells omitted. Numbering follows the original recorded row order.

## Row 1: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
0
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
59.16540599992004
```

**gen_ms**

```text
339.9360919997889
```

**encoder_ms**

```text
260.566989000381
```

**nonencoder_gen_ms**

```text
79.36910299940791
```

**total_ms**

```text
399.285774999953
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1390.6171875
```

## Row 2: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
1
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
4.919791000247642
```

**gen_ms**

```text
343.35555500001647
```

**encoder_ms**

```text
289.42298599986316
```

**nonencoder_gen_ms**

```text
53.93256900015331
```

**total_ms**

```text
348.4387319999769
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1400.8671875
```

## Row 3: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
2
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
3.6007059998155455
```

**gen_ms**

```text
251.8501709996599
```

**encoder_ms**

```text
195.6987640000989
```

**nonencoder_gen_ms**

```text
56.151406999561004
```

**total_ms**

```text
255.6036179998955
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1400.8671875
```

## Row 4: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
0
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
5.402936999871599
```

**gen_ms**

```text
627.856047000023
```

**encoder_ms**

```text
318.0654469997535
```

**nonencoder_gen_ms**

```text
309.7906000002695
```

**total_ms**

```text
633.4464870001284
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1412.9921875
```

## Row 5: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
1
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
4.718177000086143
```

**gen_ms**

```text
581.045260999872
```

**encoder_ms**

```text
312.27544799958196
```

**nonencoder_gen_ms**

```text
268.76981300029
```

**total_ms**

```text
585.9476649998214
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1418.8671875
```

## Row 6: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
2
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
5.106020999846805
```

**gen_ms**

```text
591.8916810001065
```

**encoder_ms**

```text
300.85146800001894
```

**nonencoder_gen_ms**

```text
291.04021300008753
```

**total_ms**

```text
597.1849839997958
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1418.8671875
```

## Row 7: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
0
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
26.924941999823204
```

**gen_ms**

```text
1610.8427369999845
```

**encoder_ms**

```text
1178.4707609999714
```

**nonencoder_gen_ms**

```text
432.3719760000131
```

**total_ms**

```text
1637.9656569997678
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 8: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
1
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
8.480717000111326
```

**gen_ms**

```text
942.8861139999754
```

**encoder_ms**

```text
511.6827510000803
```

**nonencoder_gen_ms**

```text
431.20336299989503
```

**total_ms**

```text
951.6078429996924
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 9: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
4
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
2
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
12.83753899997464
```

**gen_ms**

```text
1636.3057819999085
```

**encoder_ms**

```text
963.5769070000606
```

**nonencoder_gen_ms**

```text
672.7288749998479
```

**total_ms**

```text
1649.3380039996737
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 10: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
0
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
9.071260999917286
```

**gen_ms**

```text
338.86222599994653
```

**encoder_ms**

```text
270.48571500017715
```

**nonencoder_gen_ms**

```text
68.37651099976938
```

**total_ms**

```text
348.60136999986935
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 11: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
1
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
3.6715370001729752
```

**gen_ms**

```text
400.27511299967955
```

**encoder_ms**

```text
347.5612149995868
```

**nonencoder_gen_ms**

```text
52.71389800009274
```

**total_ms**

```text
404.0921790001448
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 12: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
2
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
3.3865789996525564
```

**gen_ms**

```text
227.8025999999045
```

**encoder_ms**

```text
177.26214999993317
```

**nonencoder_gen_ms**

```text
50.540449999971315
```

**total_ms**

```text
231.36396199970477
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 13: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
0
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
5.960927000160154
```

**gen_ms**

```text
549.7752179999225
```

**encoder_ms**

```text
287.17008400008126
```

**nonencoder_gen_ms**

```text
262.6051339998412
```

**total_ms**

```text
555.904708000071
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 14: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
1
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
4.368154000076174
```

**gen_ms**

```text
511.95286700021825
```

**encoder_ms**

```text
242.79622999983985
```

**nonencoder_gen_ms**

```text
269.1566370003784
```

**total_ms**

```text
516.5136010000424
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 15: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
2
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
4.566672000237304
```

**gen_ms**

```text
468.85050299988507
```

**encoder_ms**

```text
246.68475199996465
```

**nonencoder_gen_ms**

```text
222.16575099992042
```

**total_ms**

```text
473.6350719999791
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1454.9921875
```

## Row 16: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
0
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
7.237314999656519
```

**gen_ms**

```text
1169.9547340003846
```

**encoder_ms**

```text
655.3642439998839
```

**nonencoder_gen_ms**

```text
514.5904900005007
```

**total_ms**

```text
1177.405269999781
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1479.40625
```

## Row 17: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
1
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
7.195161000254302
```

**gen_ms**

```text
777.3355469998933
```

**encoder_ms**

```text
393.15092800006823
```

**nonencoder_gen_ms**

```text
384.18461899982503
```

**total_ms**

```text
784.7196729999268
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1479.40625
```

## Row 18: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
6
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
2
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
6.159144000321248
```

**gen_ms**

```text
722.5661699999364
```

**encoder_ms**

```text
362.4512629999117
```

**nonencoder_gen_ms**

```text
360.1149070000247
```

**total_ms**

```text
728.9442539999982
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1479.40625
```

## Row 19: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
0
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
29.925811999873986
```

**gen_ms**

```text
1221.5883280000526
```

**encoder_ms**

```text
896.4156029996957
```

**nonencoder_gen_ms**

```text
325.1727250003569
```

**total_ms**

```text
1251.678288000221
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1480.15625
```

## Row 20: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
1
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
30.9616399999868
```

**gen_ms**

```text
804.191474000163
```

**encoder_ms**

```text
724.2976070001532
```

**nonencoder_gen_ms**

```text
79.89386700000978
```

**total_ms**

```text
835.3275860004032
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1480.15625
```

## Row 21: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
2
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
3.662516999611398
```

**gen_ms**

```text
545.5850839998675
```

**encoder_ms**

```text
399.7904479997487
```

**nonencoder_gen_ms**

```text
145.79463600011877
```

**total_ms**

```text
549.3932800000039
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1480.15625
```

## Row 22: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
0
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
5.215581999891583
```

**gen_ms**

```text
1613.171360999786
```

**encoder_ms**

```text
724.1378310000073
```

**nonencoder_gen_ms**

```text
889.0335299997787
```

**total_ms**

```text
1618.7427479999315
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1480.65625
```

## Row 23: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
1
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
4.876992999925278
```

**gen_ms**

```text
652.0252529999198
```

**encoder_ms**

```text
414.07508500014956
```

**nonencoder_gen_ms**

```text
237.9501679997702
```

**total_ms**

```text
657.0794730000671
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1480.65625
```

## Row 24: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
2
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
4.7046230001797085
```

**gen_ms**

```text
1251.6593979999016
```

**encoder_ms**

```text
413.2704939997893
```

**nonencoder_gen_ms**

```text
838.3889040001122
```

**total_ms**

```text
1256.543291000071
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1480.65625
```

## Row 25: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
0
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
12.185920999854716
```

**gen_ms**

```text
1508.0886989999271
```

**encoder_ms**

```text
625.7657230003133
```

**nonencoder_gen_ms**

```text
882.3229759996138
```

**total_ms**

```text
1520.491876000051
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1503.03125
```

## Row 26: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
1
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
26.58791400017435
```

**gen_ms**

```text
2925.2507909995984
```

**encoder_ms**

```text
1670.2237580002475
```

**nonencoder_gen_ms**

```text
1255.027032999351
```

**total_ms**

```text
2952.0598770000106
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1503.03125
```

## Row 27: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
8
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
2
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
6.812540000282752
```

**gen_ms**

```text
2068.106408999938
```

**encoder_ms**

```text
1575.7702739997512
```

**nonencoder_gen_ms**

```text
492.3361350001869
```

**total_ms**

```text
2075.1215330001287
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1503.03125
```

## Row 28: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
0
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
19.704708000062965
```

**gen_ms**

```text
885.576970999864
```

**encoder_ms**

```text
622.7337240002271
```

**nonencoder_gen_ms**

```text
262.8432469996369
```

**total_ms**

```text
905.4357800000616
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1503.40625
```

## Row 29: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
1
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
24.29775200016593
```

**gen_ms**

```text
1226.437901999816
```

**encoder_ms**

```text
884.5385320000787
```

**nonencoder_gen_ms**

```text
341.89936999973725
```

**total_ms**

```text
1250.889565000307
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1503.40625
```

## Row 30: short

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
short
```

**repeat**

```text
2
```

**duration_s**

```text
3.0
```

**preprocess_ms**

```text
44.770384000003105
```

**gen_ms**

```text
2223.2055679996847
```

**encoder_ms**

```text
933.7847480001074
```

**nonencoder_gen_ms**

```text
1289.4208199995774
```

**total_ms**

```text
2268.156174000069
```

**shapes**

```text
{"attention_mask": [1, 301], "input_features": [1, 301, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
Good morning.
```

**hyp**

```text
Good morning.
```

**peak_rss_mib**

```text
1503.40625
```

## Row 31: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
0
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
79.90490800011685
```

**gen_ms**

```text
4818.861039999774
```

**encoder_ms**

```text
2983.489110999926
```

**nonencoder_gen_ms**

```text
1835.371928999848
```

**total_ms**

```text
4898.995423000088
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1503.78125
```

## Row 32: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
1
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
35.49357600013536
```

**gen_ms**

```text
4480.4582739998295
```

**encoder_ms**

```text
3378.425009000239
```

**nonencoder_gen_ms**

```text
1102.0332649995908
```

**total_ms**

```text
4516.350161999981
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1503.78125
```

## Row 33: clean

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
clean
```

**repeat**

```text
2
```

**duration_s**

```text
6.0
```

**preprocess_ms**

```text
5.580673999702412
```

**gen_ms**

```text
4099.511958000221
```

**encoder_ms**

```text
2775.4403349999848
```

**nonencoder_gen_ms**

```text
1324.0716230002363
```

**total_ms**

```text
4105.298711999694
```

**shapes**

```text
{"attention_mask": [1, 601], "input_features": [1, 601, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**hyp**

```text
The quick brown fox jumps over the lazy dog. This is a speech recognition test.
```

**peak_rss_mib**

```text
1503.78125
```

## Row 34: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
0
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
8.315881999806152
```

**gen_ms**

```text
4878.758160999951
```

**encoder_ms**

```text
2167.0727670002634
```

**nonencoder_gen_ms**

```text
2711.685393999687
```

**total_ms**

```text
4887.813840000035
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1511.65625
```

## Row 35: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
1
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
68.59411599998566
```

**gen_ms**

```text
3298.882746000345
```

**encoder_ms**

```text
2227.0828870000514
```

**nonencoder_gen_ms**

```text
1071.7998590002935
```

**total_ms**

```text
3367.6723270000366
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1530.78125
```

## Row 36: technical

**stage**

```text
stt_sweep
```

**backend**

```text
native BF16
```

**threads**

```text
9
```

**inter_threads**

```text
1
```

**case**

```text
technical
```

**repeat**

```text
2
```

**duration_s**

```text
12.0
```

**preprocess_ms**

```text
7.9119289998743625
```

**gen_ms**

```text
4911.843847
```

**encoder_ms**

```text
1265.0682249995953
```

**nonencoder_gen_ms**

```text
3646.775622000405
```

**total_ms**

```text
4919.97972199988
```

**shapes**

```text
{"attention_mask": [1, 1201], "input_features": [1, 1201, 128], "decoder_input_ids": [1, 6]}
```

**ref**

```text
The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.
```

**hyp**

```text
The Python function returns a JSON object. The server uses HTTPS and a POSTGRESQL database.
```

**peak_rss_mib**

```text
1530.78125
```

## Row 37: base

**stage**

```text
server_load
```

**model**

```text
base
```

**ms**

```text
3222.0432839999376
```

**server_rss_mib**

```text
851.671875
```

## Row 38: base

**stage**

```text
warm
```

**model**

```text
base
```

**ms**

```text
562.7730179999162
```

## Row 39: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
689.769236000302
```

**ref**

```text
Hey can you tell me what you do?
```

**model**

```text
base
```

**server_rss_mib**

```text
901.91015625
```

**lang**

```text
en
```

**reply**

```text
I am an AI assistant designed to help with tasks like answering questions, writing stories, and solving problems.
```

**first_ms**

```text
172.45140500017442
```

**first_chunk_ms**

```text
388.1585300000552
```

**llm_first_ms**

```text
172.4290810002458
```

**llm_total_ms**

```text
689.7029760002624
```

**llm_reply**

```text
I am an AI assistant designed to help with tasks like answering questions, writing stories, and solving problems.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
68
```

**server_prompt_n**

```text
21
```

**server_prompt_ms**

```text
164.363
```

**server_prompt_per_token_ms**

```text
7.826809523809524
```

**server_prompt_per_second**

```text
127.76598139483947
```

**server_predicted_n**

```text
22
```

**server_predicted_ms**

```text
522.075
```

**server_predicted_per_token_ms**

```text
24.860714285714288
```

**server_predicted_per_second**

```text
40.22410573193506
```

## Row 40: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
1783.740824999768
```

**ref**

```text
What does zero point zero zero three millimeters mean and what is the ninety-ninth item?
```

**model**

```text
base
```

**server_rss_mib**

```text
940.52734375
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters is a tiny measurement (0.003 mm). The ninety-ninth item is the last digit in the number 99.999.
```

**first_ms**

```text
606.4690309999605
```

**first_chunk_ms**

```text
925.0466690000394
```

**llm_first_ms**

```text
606.4471179997781
```

**llm_total_ms**

```text
1783.67630799994
```

**llm_reply**

```text
Zero point zero zero three millimeters is a tiny measurement (0.003 mm). The ninety-ninth item is the last digit in the number 99.999.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
85
```

**server_prompt_n**

```text
54
```

**server_prompt_ms**

```text
602.487
```

**server_prompt_per_token_ms**

```text
11.157166666666667
```

**server_prompt_per_second**

```text
89.62848990932585
```

**server_predicted_n**

```text
40
```

**server_predicted_ms**

```text
1172.614
```

**server_predicted_per_token_ms**

```text
30.06702564102564
```

**server_predicted_per_second**

```text
33.25902641448934
```

## Row 41: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
1833.3946489997288
```

**ref**

```text
Tell me a long, scary story about an empty station at midnight.
```

**model**

```text
base
```

**server_rss_mib**

```text
940.625
```

**lang**

```text
en
```

**reply**

```text
A lonely train station sits empty at midnight, its windows reflecting the dark sky. No passengers wait, no one leaves, and the silence is absolute. A single figure stands on the platform, staring at the empty seats. The wind howls through the station, but nothing moves.
```

**first_ms**

```text
434.57604099967284
```

**first_chunk_ms**

```text
656.7258979998769
```

**llm_first_ms**

```text
434.55539000024146
```

**llm_total_ms**

```text
1833.141478000016
```

**llm_reply**

```text
A lonely train station sits empty at midnight, its windows reflecting the dark sky. No passengers wait, no one leaves, and the silence is absolute. A single figure stands on the platform, staring at the empty seats. The wind howls through the station, but nothing moves.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
135
```

**server_prompt_n**

```text
67
```

**server_prompt_ms**

```text
430.084
```

**server_prompt_per_token_ms**

```text
6.419164179104477
```

**server_prompt_per_second**

```text
155.78352135861832
```

**server_predicted_n**

```text
57
```

**server_predicted_ms**

```text
1398.909
```

**server_predicted_per_token_ms**

```text
24.98051785714286
```

**server_predicted_per_second**

```text
40.031195738965145
```

## Row 42: 4

**stage**

```text
text
```

**case**

```text
4
```

**total_ms**

```text
809.6260130000701
```

**ref**

```text
Stop the story and tell me a quick joke instead.
```

**model**

```text
base
```

**server_rss_mib**

```text
940.73046875
```

**lang**

```text
en
```

**reply**

```text
What if you could travel back in time to save your life?
```

**first_ms**

```text
518.6942610002916
```

**first_chunk_ms**

```text
697.124886000438
```

**llm_first_ms**

```text
518.6593190001076
```

**llm_total_ms**

```text
809.3434890001845
```

**llm_reply**

```text
What if you could travel back in time to save your life?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
198
```

**server_prompt_n**

```text
81
```

**server_prompt_ms**

```text
504.935
```

**server_prompt_per_token_ms**

```text
6.233765432098766
```

**server_prompt_per_second**

```text
160.41668729638468
```

**server_predicted_n**

```text
14
```

**server_predicted_ms**

```text
295.916
```

**server_predicted_per_token_ms**

```text
22.76276923076923
```

**server_predicted_per_second**

```text
43.931385933846094
```

## Row 43: 5

**stage**

```text
text
```

**case**

```text
5
```

**total_ms**

```text
1136.840513000152
```

**ref**

```text
What was the exact measurement I mentioned earlier?
```

**model**

```text
base
```

**server_rss_mib**

```text
960.1171875
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters is 0.003 mm. The ninety-ninth item is the last digit in the number 99.999.
```

**first_ms**

```text
307.13246100003744
```

**first_chunk_ms**

```text
629.1930950001188
```

**llm_first_ms**

```text
307.1038190000763
```

**llm_total_ms**

```text
1136.77378400007
```

**llm_reply**

```text
Zero point zero zero three millimeters is 0.003 mm. The ninety-ninth item is the last digit in the number 99.999.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
275
```

**server_prompt_n**

```text
36
```

**server_prompt_ms**

```text
301.947
```

**server_prompt_per_token_ms**

```text
8.387416666666667
```

**server_prompt_per_second**

```text
119.22622182038569
```

**server_predicted_n**

```text
37
```

**server_predicted_ms**

```text
829.539
```

**server_predicted_per_token_ms**

```text
23.042749999999998
```

**server_predicted_per_second**

```text
43.39759794295386
```

## Row 44: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
1613.286560999768
```

**ref**

```text
नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।
```

**model**

```text
base
```

**server_rss_mib**

```text
1022.07421875
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते, आरव! तुम्हारा पसंदीदा रंग नीला है, तो मैं तुम्हारे साथ नीले रंग के साथ बातचीत कर सकता हूँ।
```

**first_ms**

```text
555.4059279998
```

**first_chunk_ms**

```text
1129.9457949999123
```

**llm_first_ms**

```text
555.383473999882
```

**llm_total_ms**

```text
1613.2297449998987
```

**llm_reply**

```text
नमस्ते, आरव! तुम्हारा पसंदीदा रंग नीला है, तो मैं तुम्हारे साथ नीले रंग के साथ बातचीत कर सकता हूँ।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
95
```

**server_prompt_ms**

```text
529.583
```

**server_prompt_per_token_ms**

```text
5.5745578947368415
```

**server_prompt_per_second**

```text
179.38642290254785
```

**server_predicted_n**

```text
47
```

**server_predicted_ms**

```text
1058.059
```

**server_predicted_per_token_ms**

```text
23.00128260869565
```

**server_predicted_per_second**

```text
43.47583641365935
```

## Row 45: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
1575.8204870003283
```

**ref**

```text
समझाइए कि बारिश कैसे होती है।
```

**model**

```text
base
```

**server_rss_mib**

```text
1060.703125
```

**lang**

```text
hi
```

**reply**

```text
बारीक बारिश के लिए, तूरा तूरा! जब तूरा तूरा बारिश आती है, तो तूरा तूरा बारिश के तारे नीले रंग में उड़ते हैं।
```

**first_ms**

```text
443.2095670003946
```

**first_chunk_ms**

```text
630.0590190003277
```

**llm_first_ms**

```text
443.1193819996224
```

**llm_total_ms**

```text
1575.6159789998492
```

**llm_reply**

```text
बारीक बारिश के लिए, तूरा तूरा! जब तूरा तूरा बारिश आती है, तो तूरा तूरा बारिश के तारे नीले रंग में उड़ते हैं।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
91
```

**server_prompt_n**

```text
72
```

**server_prompt_ms**

```text
436.681
```

**server_prompt_per_token_ms**

```text
6.065013888888888
```

**server_prompt_per_second**

```text
164.8800840888429
```

**server_predicted_n**

```text
51
```

**server_predicted_ms**

```text
1131.91
```

**server_predicted_per_token_ms**

```text
22.6382
```

**server_predicted_per_second**

```text
44.17312330485639
```

## Row 46: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
986.931585000093
```

**ref**

```text
मेरा नाम और पसंदीदा रंग क्या था?
```

**model**

```text
base
```

**server_rss_mib**

```text
1060.8046875
```

**lang**

```text
hi
```

**reply**

```text
आरव! मेरा नाम आरव था और मैंने नीले रंग के साथ बातचीत की है।
```

**first_ms**

```text
407.0262149998598
```

**first_chunk_ms**

```text
759.6764680001797
```

**llm_first_ms**

```text
407.0009269998991
```

**llm_total_ms**

```text
986.7819300002338
```

**llm_reply**

```text
आरव! मेरा नाम आरव था और मैंने नीले रंग के साथ बातचीत की है।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
159
```

**server_prompt_n**

```text
78
```

**server_prompt_ms**

```text
402.155
```

**server_prompt_per_token_ms**

```text
5.155833333333333
```

**server_prompt_per_second**

```text
193.9550670761274
```

**server_predicted_n**

```text
27
```

**server_predicted_ms**

```text
579.747
```

**server_predicted_per_token_ms**

```text
22.297961538461536
```

**server_predicted_per_second**

```text
44.84714884251234
```

## Row 47: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
965.6634439998015
```

**ref**

```text
নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।
```

**model**

```text
base
```

**server_rss_mib**

```text
1121.70703125
```

**lang**

```text
bn
```

**reply**

```text
আরিফ, নীল রংয়ের সাথে মিলিয়ে দেখা যাবে!
```

**first_ms**

```text
528.7547179996182
```

**first_chunk_ms**

```text
965.6592679998539
```

**llm_first_ms**

```text
528.7339259998589
```

**llm_total_ms**

```text
965.5908449999515
```

**llm_reply**

```text
আরিফ, নীল রংয়ের সাথে মিলিয়ে দেখা যাবে!
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
96
```

**server_prompt_ms**

```text
494.223
```

**server_prompt_per_token_ms**

```text
5.14815625
```

**server_prompt_per_second**

```text
194.2442986263286
```

**server_predicted_n**

```text
21
```

**server_predicted_ms**

```text
439.69
```

**server_predicted_per_token_ms**

```text
21.9845
```

**server_predicted_per_second**

```text
45.486592826764316
```

## Row 48: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
863.4741860000759
```

**ref**

```text
বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।
```

**model**

```text
base
```

**server_rss_mib**

```text
1160.26953125
```

**lang**

```text
bn
```

**reply**

```text
বৃষ্টি শুধু পাতা পড়ে না, এটি জ্বালাতে পারে।
```

**first_ms**

```text
321.2758509998821
```

**first_chunk_ms**

```text
650.7087640002283
```

**llm_first_ms**

```text
321.222730000045
```

**llm_total_ms**

```text
863.3815059997687
```

**llm_reply**

```text
বৃষ্টি শুধু পাতা পড়ে না, এটি জ্বালাতে পারে।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
92
```

**server_prompt_n**

```text
50
```

**server_prompt_ms**

```text
313.41
```

**server_prompt_per_token_ms**

```text
6.2682
```

**server_prompt_per_second**

```text
159.53543281962922
```

**server_predicted_n**

```text
24
```

**server_predicted_ms**

```text
542.198
```

**server_predicted_per_token_ms**

```text
23.573826086956522
```

**server_predicted_per_second**

```text
42.4199277754621
```

## Row 49: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
722.5632390000101
```

**ref**

```text
আমার নাম আর প্রিয় রং কী ছিল?
```

**model**

```text
base
```

**server_rss_mib**

```text
1160.3046875
```

**lang**

```text
bn
```

**reply**

```text
আরিফ, নীল রংয়ের সাথে মিলিয়ে দেখা যাবে!
```

**first_ms**

```text
286.35427999961394
```

**first_chunk_ms**

```text
722.5601639997876
```

**llm_first_ms**

```text
286.33362999971723
```

**llm_total_ms**

```text
722.3526019997735
```

**llm_reply**

```text
আরিফ, নীল রংয়ের সাথে মিলিয়ে দেখা যাবে!
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
138
```

**server_prompt_n**

```text
50
```

**server_prompt_ms**

```text
282.758
```

**server_prompt_per_token_ms**

```text
5.6551599999999995
```

**server_prompt_per_second**

```text
176.82965645534347
```

**server_predicted_n**

```text
20
```

**server_predicted_ms**

```text
435.31
```

**server_predicted_per_token_ms**

```text
22.911052631578947
```

**server_predicted_per_second**

```text
43.64705612092532
```

## Row 50: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
741.119714999968
```

**ref**

```text
Hola, me llamo Ana y mi color favorito es el azul.
```

**model**

```text
base
```

**server_rss_mib**

```text
1220.53515625
```

**lang**

```text
es
```

**reply**

```text
¡Hola Ana! ¿Qué tal? ¿Te gustaría hablar sobre algo nuevo o simplemente saludarte?
```

**first_ms**

```text
324.7839290002048
```

**first_chunk_ms**

```text
489.8982569998225
```

**llm_first_ms**

```text
324.74675200001
```

**llm_total_ms**

```text
741.0454930000014
```

**llm_reply**

```text
¡Hola Ana! ¿Qué tal? ¿Te gustaría hablar sobre algo nuevo o simplemente saludarte?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
62
```

**server_prompt_ms**

```text
298.176
```

**server_prompt_per_token_ms**

```text
4.809290322580645
```

**server_prompt_per_second**

```text
207.9308864563211
```

**server_predicted_n**

```text
21
```

**server_predicted_ms**

```text
418.551
```

**server_predicted_per_token_ms**

```text
20.92755
```

**server_predicted_per_second**

```text
47.78390208122786
```

## Row 51: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
1131.2994969998726
```

**ref**

```text
Explícame cómo se forma la lluvia.
```

**model**

```text
base
```

**server_rss_mib**

```text
1259.0703125
```

**lang**

```text
es
```

**reply**

```text
La lluvia se forma cuando el agua del suelo se evapora y se vuelve muy caliente, lo que hace que se condensa en pequeñas gotas y se vuelva a caer por el cielo.
```

**first_ms**

```text
269.4532559999061
```

**first_chunk_ms**

```text
437.72089999993113
```

**llm_first_ms**

```text
269.42879899979744
```

**llm_total_ms**

```text
1131.241478999982
```

**llm_reply**

```text
La lluvia se forma cuando el agua del suelo se evapora y se vuelve muy caliente, lo que hace que se condensa en pequeñas gotas y se vuelva a caer por el cielo.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
58
```

**server_prompt_n**

```text
43
```

**server_prompt_ms**

```text
266.188
```

**server_prompt_per_token_ms**

```text
6.190418604651162
```

**server_prompt_per_second**

```text
161.53996423580327
```

**server_predicted_n**

```text
41
```

**server_predicted_ms**

```text
861.778
```

**server_predicted_per_token_ms**

```text
21.54445
```

**server_predicted_per_second**

```text
46.415666215661105
```

## Row 52: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
783.5847030000878
```

**ref**

```text
¿Cuál era mi nombre y mi color favorito?
```

**model**

```text
base
```

**server_rss_mib**

```text
1259.11328125
```

**lang**

```text
es
```

**reply**

```text
Hola, Ana. ¿Qué tal? ¿Te gustaría hablar sobre algo nuevo o simplemente saludarte?
```

**first_ms**

```text
359.3179929998769
```

**first_chunk_ms**

```text
532.3988969998936
```

**llm_first_ms**

```text
359.1532130003543
```

**llm_total_ms**

```text
783.3878750002441
```

**llm_reply**

```text
Hola, Ana. ¿Qué tal? ¿Te gustaría hablar sobre algo nuevo o simplemente saludarte?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
97
```

**server_prompt_n**

```text
64
```

**server_prompt_ms**

```text
355.475
```

**server_prompt_per_token_ms**

```text
5.554296875
```

**server_prompt_per_second**

```text
180.04079049159574
```

**server_predicted_n**

```text
21
```

**server_predicted_ms**

```text
424.326
```

**server_predicted_per_token_ms**

```text
21.2163
```

**server_predicted_per_second**

```text
47.13357182920679
```

## Row 53: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
1364.120541000375
```

**ref**

```text
Bonjour, je m’appelle Camille et ma couleur préférée est le bleu.
```

**model**

```text
base
```

**server_rss_mib**

```text
1319.05859375
```

**lang**

```text
fr
```

**reply**

```text
Bonjour Camille, je suis ravi de vous rencontrer ! Votre couleur préférée est le bleu. Que vous ayez besoin d'un conseil, d'une musique ou simplement de discuter, je suis là pour vous.
```

**first_ms**

```text
394.67961400032436
```

**first_chunk_ms**

```text
612.0084060003137
```

**llm_first_ms**

```text
394.6624380000685
```

**llm_total_ms**

```text
1363.6858139998367
```

**llm_reply**

```text
Bonjour Camille, je suis ravi de vous rencontrer ! Votre couleur préférée est le bleu. Que vous ayez besoin d'un conseil, d'une musique ou simplement de discuter, je suis là pour vous.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
64
```

**server_prompt_ms**

```text
368.359
```

**server_prompt_per_token_ms**

```text
5.755609375
```

**server_prompt_per_second**

```text
173.74354909205422
```

**server_predicted_n**

```text
43
```

**server_predicted_ms**

```text
972.385
```

**server_predicted_per_token_ms**

```text
23.152023809523808
```

**server_predicted_per_second**

```text
43.19276829650806
```

## Row 54: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
1495.330241999909
```

**ref**

```text
Explique-moi comment se forme la pluie.
```

**model**

```text
base
```

**server_rss_mib**

```text
1357.59765625
```

**lang**

```text
fr
```

**reply**

```text
La pluie se forme lorsque des gouttes d'eau, souvent chargées de particules de poussière ou de poussière de poussière, tombent au sol et se condensent sous l'effet de la chaleur et de la lumière du soleil.
```

**first_ms**

```text
400.84397999999055
```

**first_chunk_ms**

```text
630.7033369998862
```

**llm_first_ms**

```text
400.80886600026133
```

**llm_total_ms**

```text
1495.2587540001332
```

**llm_reply**

```text
La pluie se forme lorsque des gouttes d'eau, souvent chargées de particules de poussière ou de poussière de poussière, tombent au sol et se condensent sous l'effet de la chaleur et de la lumière du soleil.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
60
```

**server_prompt_n**

```text
66
```

**server_prompt_ms**

```text
393.233
```

**server_prompt_per_token_ms**

```text
5.958075757575758
```

**server_prompt_per_second**

```text
167.83942344615025
```

**server_predicted_n**

```text
51
```

**server_predicted_ms**

```text
1097.79
```

**server_predicted_per_token_ms**

```text
21.9558
```

**server_predicted_per_second**

```text
45.54605161278569
```

## Row 55: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
683.8727580002342
```

**ref**

```text
Quel était mon prénom et ma couleur préférée ?
```

**model**

```text
base
```

**server_rss_mib**

```text
1357.625
```

**lang**

```text
fr
```

**reply**

```text
Mon prénom est Camille et ma couleur préférée est le bleu.
```

**first_ms**

```text
387.11677800029065
```

**first_chunk_ms**

```text
599.9607610001476
```

**llm_first_ms**

```text
387.09008800015
```

**llm_total_ms**

```text
683.8121360001423
```

**llm_reply**

```text
Mon prénom est Camille et ma couleur préférée est le bleu.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
122
```

**server_prompt_n**

```text
75
```

**server_prompt_ms**

```text
382.272
```

**server_prompt_per_token_ms**

```text
5.09696
```

**server_prompt_per_second**

```text
196.19537920642892
```

**server_predicted_n**

```text
15
```

**server_predicted_ms**

```text
296.706
```

**server_predicted_per_token_ms**

```text
21.193285714285715
```

**server_predicted_per_second**

```text
47.18475527963708
```

## Row 56: base

**stage**

```text
reasoning_toggle
```

**total_ms**

```text
671.1056959998132
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
base
```

**reply**

```text
Area = 100 cm².
```

**llm_first_ms**

```text
479.00534500013237
```

**llm_total_ms**

```text
671.0471279998274
```

**llm_reply**

```text
Area = 100 cm².
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
105
```

**server_prompt_ms**

```text
473.333
```

**server_prompt_per_token_ms**

```text
4.507933333333334
```

**server_prompt_per_second**

```text
221.83114213460715
```

**server_predicted_n**

```text
10
```

**server_predicted_ms**

```text
191.567
```

**server_predicted_per_token_ms**

```text
21.285222222222224
```

**server_predicted_per_second**

```text
46.98095183408416
```

**thinking**

```text
False
```

## Row 57: base

**stage**

```text
reasoning_toggle
```

**total_ms**

```text
8470.555449999665
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
base
```

**llm_total_ms**

```text
8470.326345000103
```

**llm_reasoning_chars**

```text
1180
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
101
```

**server_prompt_n**

```text
2
```

**server_prompt_ms**

```text
32.983
```

**server_prompt_per_token_ms**

```text
16.4915
```

**server_prompt_per_second**

```text
60.63729800200104
```

**server_predicted_n**

```text
384
```

**server_predicted_ms**

```text
8433.391
```

**server_predicted_per_token_ms**

```text
22.019297650130547
```

**server_predicted_per_second**

```text
45.414709219577276
```

**thinking**

```text
True
```

## Row 58: mythos

**stage**

```text
server_load
```

**model**

```text
mythos
```

**ms**

```text
2057.270547000371
```

**server_rss_mib**

```text
896.59375
```

## Row 59: mythos

**stage**

```text
warm
```

**model**

```text
mythos
```

**ms**

```text
609.005905000231
```

## Row 60: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
796.9911879999927
```

**ref**

```text
Hey can you tell me what you do?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
946.828125
```

**lang**

```text
en
```

**reply**

```text
I am Qwen3.5, a large language model developed by Tongyi Lab. I can help with writing, coding, and more.
```

**first_ms**

```text
175.0984300001619
```

**first_chunk_ms**

```text
457.6478839999254
```

**llm_first_ms**

```text
175.07505499997933
```

**llm_total_ms**

```text
796.9329810002819
```

**llm_reply**

```text
I am Qwen3.5, a large language model developed by Tongyi Lab. I can help with writing, coding, and more.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
68
```

**server_prompt_n**

```text
21
```

**server_prompt_ms**

```text
165.4
```

**server_prompt_per_token_ms**

```text
7.876190476190477
```

**server_prompt_per_second**

```text
126.96493349455864
```

**server_predicted_n**

```text
30
```

**server_predicted_ms**

```text
628.24
```

**server_predicted_per_token_ms**

```text
21.66344827586207
```

**server_predicted_per_second**

```text
46.160702916083025
```

## Row 61: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
3199.9412029999803
```

**ref**

```text
What does zero point zero zero three millimeters mean and what is the ninety-ninth item?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
985.47265625
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters is a very small measurement (0.003 mm). The ninety-ninth item is the number 99.999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**first_ms**

```text
388.73206299967933
```

**first_chunk_ms**

```text
583.1767119998403
```

**llm_first_ms**

```text
388.7082470000678
```

**llm_total_ms**

```text
3199.795063000238
```

**llm_reply**

```text
Zero point zero zero three millimeters is a very small measurement (0.003 mm). The ninety-ninth item is the number 99.999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
85
```

**server_prompt_n**

```text
62
```

**server_prompt_ms**

```text
385.197
```

**server_prompt_per_token_ms**

```text
6.212854838709678
```

**server_prompt_per_second**

```text
160.9566014273216
```

**server_predicted_n**

```text
128
```

**server_predicted_ms**

```text
2810.783
```

**server_predicted_per_token_ms**

```text
22.132149606299212
```

**server_predicted_per_second**

```text
45.18313936010002
```

## Row 62: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
1502.4506160002602
```

**ref**

```text
Tell me a long, scary story about an empty station at midnight.
```

**model**

```text
mythos
```

**server_rss_mib**

```text
993.23828125
```

**lang**

```text
en
```

**reply**

```text
The station was empty at midnight. The clock tower's bell rang, but no one answered. The air was thick with silence, and the wind howled through the windows.
```

**first_ms**

```text
727.8842589998931
```

**first_chunk_ms**

```text
889.0758210000058
```

**llm_first_ms**

```text
727.8520109998681
```

**llm_total_ms**

```text
1502.38021999985
```

**llm_reply**

```text
The station was empty at midnight. The clock tower's bell rang, but no one answered. The air was thick with silence, and the wind howled through the windows.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
143
```

**server_prompt_n**

```text
156
```

**server_prompt_ms**

```text
720.278
```

**server_prompt_per_token_ms**

```text
4.617166666666667
```

**server_prompt_per_second**

```text
216.5830415478468
```

**server_predicted_n**

```text
36
```

**server_predicted_ms**

```text
774.459
```

**server_predicted_per_token_ms**

```text
22.127399999999998
```

**server_predicted_per_second**

```text
45.192837839059266
```

## Row 63: 4

**stage**

```text
text
```

**case**

```text
4
```

**total_ms**

```text
866.762770999685
```

**ref**

```text
Stop the story and tell me a quick joke instead.
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1012.64453125
```

**lang**

```text
en
```

**reply**

```text
What did the empty station do at midnight? It just sat there, waiting for the next passenger.
```

**first_ms**

```text
416.4179919998787
```

**first_chunk_ms**

```text
624.9893330000305
```

**llm_first_ms**

```text
416.39580900027795
```

**llm_total_ms**

```text
866.7009190003228
```

**llm_reply**

```text
What did the empty station do at midnight? It just sat there, waiting for the next passenger.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
295
```

**server_prompt_n**

```text
60
```

**server_prompt_ms**

```text
408.218
```

**server_prompt_per_token_ms**

```text
6.803633333333334
```

**server_prompt_per_second**

```text
146.98028994311863
```

**server_predicted_n**

```text
21
```

**server_predicted_ms**

```text
449.956
```

**server_predicted_per_token_ms**

```text
22.4978
```

**server_predicted_per_second**

```text
44.44879054840918
```

## Row 64: 5

**stage**

```text
text
```

**case**

```text
5
```

**total_ms**

```text
649.4159809999474
```

**ref**

```text
What was the exact measurement I mentioned earlier?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1032.04296875
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters is 0.003 mm.
```

**first_ms**

```text
289.61798199998157
```

**first_chunk_ms**

```text
604.3348789999072
```

**llm_first_ms**

```text
289.59918400005336
```

**llm_total_ms**

```text
649.3549410001833
```

**llm_reply**

```text
Zero point zero zero three millimeters is 0.003 mm.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
351
```

**server_prompt_n**

```text
43
```

**server_prompt_ms**

```text
285.034
```

**server_prompt_per_token_ms**

```text
6.628697674418604
```

**server_prompt_per_second**

```text
150.859195745069
```

**server_predicted_n**

```text
17
```

**server_predicted_ms**

```text
359.224
```

**server_predicted_per_token_ms**

```text
22.4515
```

**server_predicted_per_second**

```text
44.54045386722491
```

## Row 65: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
2774.7112700003527
```

**ref**

```text
नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1094.765625
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! मैं एक तैयार और सवाभवी वॉइस असिस्टेंट हूँ। आपकी नमस्ती और पसंदीदा रंग **नीला** है।

यहाँ आपके लिए एक छोटा-सा वीडियो क्लाइप (Script) तैयार किया है जो आप अपने वीडियो या वॉइस में इस्तेमाल कर सकते हैं। यह
```

**first_ms**

```text
636.4070590002484
```

**first_chunk_ms**

```text
1156.4638390000255
```

**llm_first_ms**

```text
636.3777659998959
```

**llm_total_ms**

```text
2774.6381799997835
```

**llm_reply**

```text
नमस्ते! मैं एक तैयार और सवाभवी वॉइस असिस्टेंट हूँ। आपकी नमस्ती और पसंदीदा रंग **नीला** है।

यहाँ आपके लिए एक छोटा-सा वीडियो क्लाइप (Script) तैयार किया है जो आप अपने वीडियो या वॉइस में इस्तेमाल कर सकते हैं। यह
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
124
```

**server_prompt_ms**

```text
617.404
```

**server_prompt_per_token_ms**

```text
4.979064516129032
```

**server_prompt_per_second**

```text
200.84094045390054
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
2140.04
```

**server_predicted_per_token_ms**

```text
22.52673684210526
```

**server_predicted_per_second**

```text
44.39169361320349
```

## Row 66: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
3065.435935000096
```

**ref**

```text
समझाइए कि बारिश कैसे होती है।
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1133.39453125
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! आपकें **बारिश कॅस** (बॉरीश कॅस) होंटी है।

यह एक **समझाई** (समझाई) वॉइस असिस्टेंट हूँ जो आपकें **बॉरीश कॅस** (बॉरीश कॅस) होंटी है।

यह व
```

**first_ms**

```text
916.5389510003479
```

**first_chunk_ms**

```text
1670.343509000304
```

**llm_first_ms**

```text
916.5160859997741
```

**llm_total_ms**

```text
3065.3750029996445
```

**llm_reply**

```text
नमस्ते! आपकें **बारिश कॅस** (बॉरीश कॅस) होंटी है।

यह एक **समझाई** (समझाई) वॉइस असिस्टेंट हूँ जो आपकें **बॉरीश कॅस** (बॉरीश कॅस) होंटी है।

यह व
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
120
```

**server_prompt_n**

```text
159
```

**server_prompt_ms**

```text
913.268
```

**server_prompt_per_token_ms**

```text
5.743823899371069
```

**server_prompt_per_second**

```text
174.10004511271606
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
2145.907
```

**server_predicted_per_token_ms**

```text
22.588494736842108
```

**server_predicted_per_second**

```text
44.270324855643786
```

## Row 67: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
2808.2085910000387
```

**ref**

```text
मेरा नाम और पसंदीदा रंग क्या था?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1152.76953125
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! आपकें **नमस्त** (नमस्त) आणि **पसंदीद** (पसंदीद) होंटी है।

यह वॉइस असिस्टेंट हूँ जो आपकें **नमस्त** (नमस्त) आणि **पसंदीद** (पसंदीद) होंटी है
```

**first_ms**

```text
783.3307230002902
```

**first_chunk_ms**

```text
1621.7031390001466
```

**llm_first_ms**

```text
783.3073970000441
```

**llm_total_ms**

```text
2808.1072489999315
```

**llm_reply**

```text
नमस्ते! आपकें **नमस्त** (नमस्त) आणि **पसंदीद** (पसंदीद) होंटी है।

यह वॉइस असिस्टेंट हूँ जो आपकें **नमस्त** (नमस्त) आणि **पसंदीद** (पसंदीद) होंटी है
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
275
```

**server_prompt_n**

```text
134
```

**server_prompt_ms**

```text
774.282
```

**server_prompt_per_token_ms**

```text
5.778223880597015
```

**server_prompt_per_second**

```text
173.06356082150944
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
2026.85
```

**server_predicted_per_token_ms**

```text
21.335263157894737
```

**server_predicted_per_second**

```text
46.870760046377384
```

## Row 68: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
1212.9968280000867
```

**ref**

```text
নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1216.5078125
```

**lang**

```text
bn
```

**reply**

```text
আমি আপনার নমস্কার। আমার নাম **আরফ** এবং আমার রং **নীল**।
```

**first_ms**

```text
659.1473670000596
```

**first_chunk_ms**

```text
1067.998421000084
```

**llm_first_ms**

```text
659.126164999634
```

**llm_total_ms**

```text
1212.9350449999947
```

**llm_reply**

```text
আমি আপনার নমস্কার। আমার নাম **আরফ** এবং আমার রং **নীল**।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
126
```

**server_prompt_ms**

```text
619.784
```

**server_prompt_per_token_ms**

```text
4.918920634920635
```

**server_prompt_per_second**

```text
203.29663237515007
```

**server_predicted_n**

```text
28
```

**server_predicted_ms**

```text
555.653
```

**server_predicted_per_token_ms**

```text
20.579740740740743
```

**server_predicted_per_second**

```text
48.59147705492457
```

## Row 69: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
2779.508448999877
```

**ref**

```text
বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1255.078125
```

**lang**

```text
bn
```

**reply**

```text
বৃষ্টিতে হওয়ার সম্ভাবনা বেশি, কিন্তু এটি সাধারণত একটি অত্যন্ত ক্ষুদ্র ঘটনা।

**সহজ বলা:**
বৃষ্টিতে হওয়ার সম্ভাবনা **১০০%**।

**বলা:**
বৃষ্টিতে হওয়ার সম্ভাবনা **১০০%**।
```

**first_ms**

```text
447.2416409998914
```

**first_chunk_ms**

```text
783.8100779999877
```

**llm_first_ms**

```text
447.22112999988894
```

**llm_total_ms**

```text
2779.4465759998275
```

**llm_reply**

```text
বৃষ্টিতে হওয়ার সম্ভাবনা বেশি, কিন্তু এটি সাধারণত একটি অত্যন্ত ক্ষুদ্র ঘটনা।

**সহজ বলা:**
বৃষ্টিতে হওয়ার সম্ভাবনা **১০০%**।

**বলা:**
বৃষ্টিতে হওয়ার সম্ভাবনা **১০০%**।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
122
```

**server_prompt_n**

```text
74
```

**server_prompt_ms**

```text
443.351
```

**server_prompt_per_token_ms**

```text
5.99122972972973
```

**server_prompt_per_second**

```text
166.9106419067511
```

**server_predicted_n**

```text
91
```

**server_predicted_ms**

```text
2332.258
```

**server_predicted_per_token_ms**

```text
25.913977777777777
```

**server_predicted_per_second**

```text
38.58921268573203
```

## Row 70: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
1246.0275779999392
```

**ref**

```text
আমার নাম আর প্রিয় রং কী ছিল?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1255.109375
```

**lang**

```text
bn
```

**reply**

```text
আমার নাম **আরফ** এবং আমার রং **নীল**।
```

**first_ms**

```text
818.0003090001264
```

**first_chunk_ms**

```text
1246.024362999833
```

**llm_first_ms**

```text
817.9646660000799
```

**llm_total_ms**

```text
1245.9248340001068
```

**llm_reply**

```text
আমার নাম **আরফ** এবং আমার রং **নীল**।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
192
```

**server_prompt_n**

```text
153
```

**server_prompt_ms**

```text
812.473
```

**server_prompt_per_token_ms**

```text
5.310281045751633
```

**server_prompt_per_second**

```text
188.31395012511186
```

**server_predicted_n**

```text
20
```

**server_predicted_ms**

```text
428.443
```

**server_predicted_per_token_ms**

```text
22.549631578947366
```

**server_predicted_per_second**

```text
44.34662253788719
```

## Row 71: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
866.1314159999165
```

**ref**

```text
Hola, me llamo Ana y mi color favorito es el azul.
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1317.1875
```

**lang**

```text
es
```

**reply**

```text
¡Hola! Soy Ana, mi color favorito es el azul. ¿Qué te gustaría escuchar hoy?
```

**first_ms**

```text
435.08631099984996
```

**first_chunk_ms**

```text
670.9844840002006
```

**llm_first_ms**

```text
435.0563660000262
```

**llm_total_ms**

```text
865.6859370003076
```

**llm_reply**

```text
¡Hola! Soy Ana, mi color favorito es el azul. ¿Qué te gustaría escuchar hoy?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
62
```

**server_prompt_ms**

```text
388.85
```

**server_prompt_per_token_ms**

```text
6.271774193548388
```

**server_prompt_per_second**

```text
159.44451588015943
```

**server_predicted_n**

```text
21
```

**server_predicted_ms**

```text
433.147
```

**server_predicted_per_token_ms**

```text
21.65735
```

**server_predicted_per_second**

```text
46.173700845209595
```

## Row 72: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
1063.3605540001554
```

**ref**

```text
Explícame cómo se forma la lluvia.
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1355.71875
```

**lang**

```text
es
```

**reply**

```text
La lluvia es un fenómeno natural donde el agua de la superficie del océano se vuelve muy fría y se deshidrata, creando nubes que caen por gravedad.
```

**first_ms**

```text
297.626412000227
```

**first_chunk_ms**

```text
470.8398850002595
```

**llm_first_ms**

```text
297.5042289999692
```

**llm_total_ms**

```text
1063.030538000021
```

**llm_reply**

```text
La lluvia es un fenómeno natural donde el agua de la superficie del océano se vuelve muy fría y se deshidrata, creando nubes que caen por gravedad.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
58
```

**server_prompt_n**

```text
43
```

**server_prompt_ms**

```text
292.645
```

**server_prompt_per_token_ms**

```text
6.805697674418604
```

**server_prompt_per_second**

```text
146.9357070853765
```

**server_predicted_n**

```text
35
```

**server_predicted_ms**

```text
765.682
```

**server_predicted_per_token_ms**

```text
22.52005882352941
```

**server_predicted_per_second**

```text
44.40485736898608
```

## Row 73: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
787.2721069998079
```

**ref**

```text
¿Cuál era mi nombre y mi color favorito?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1355.7578125
```

**lang**

```text
es
```

**reply**

```text
Hola, me llamo Ana y mi color favorito es el azul.
```

**first_ms**

```text
358.6174779998146
```

**first_chunk_ms**

```text
700.1129300001594
```

**llm_first_ms**

```text
358.5967359999813
```

**llm_total_ms**

```text
786.9057650000286
```

**llm_reply**

```text
Hola, me llamo Ana y mi color favorito es el azul.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
97
```

**server_prompt_n**

```text
58
```

**server_prompt_ms**

```text
351.783
```

**server_prompt_per_token_ms**

```text
6.065224137931034
```

**server_prompt_per_second**

```text
164.87436857380828
```

**server_predicted_n**

```text
15
```

**server_predicted_ms**

```text
428.644
```

**server_predicted_per_token_ms**

```text
30.617428571428572
```

**server_predicted_per_second**

```text
32.66113604762926
```

## Row 74: 1

**stage**

```text
text
```

**case**

```text
1
```

**total_ms**

```text
1029.6455049997348
```

**ref**

```text
Bonjour, je m’appelle Camille et ma couleur préférée est le bleu.
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1415.5625
```

**lang**

```text
fr
```

**reply**

```text
Bonjour Camille, je suis prêt à vous accompagner. Quelle est votre première couleur préférée ?
```

**first_ms**

```text
531.6971219999687
```

**first_chunk_ms**

```text
853.8439459998699
```

**llm_first_ms**

```text
531.6720949999763
```

**llm_total_ms**

```text
1029.5860960000027
```

**llm_reply**

```text
Bonjour Camille, je suis prêt à vous accompagner. Quelle est votre première couleur préférée ?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
64
```

**server_prompt_ms**

```text
511.97
```

**server_prompt_per_token_ms**

```text
7.99953125
```

**server_prompt_per_second**

```text
125.00732464792858
```

**server_predicted_n**

```text
20
```

**server_predicted_ms**

```text
498.753
```

**server_predicted_per_token_ms**

```text
26.25015789473684
```

**server_predicted_per_second**

```text
38.095008952327106
```

## Row 75: 2

**stage**

```text
text
```

**case**

```text
2
```

**total_ms**

```text
1513.3182969998416
```

**ref**

```text
Explique-moi comment se forme la pluie.
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1454.11328125
```

**lang**

```text
fr
```

**reply**

```text
La pluie se forme lorsque les gouttes d'eau, qui tombent à la surface de la terre, se condensent et se condensent à nouveau. Le processus commence par la condensation de l'air humide, puis la formation de gouttes de pluie.
```

**first_ms**

```text
348.5503149995566
```

**first_chunk_ms**

```text
597.3857009998937
```

**llm_first_ms**

```text
348.5282410001673
```

**llm_total_ms**

```text
1513.2482510002774
```

**llm_reply**

```text
La pluie se forme lorsque les gouttes d'eau, qui tombent à la surface de la terre, se condensent et se condensent à nouveau. Le processus commence par la condensation de l'air humide, puis la formation de gouttes de pluie.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
60
```

**server_prompt_n**

```text
43
```

**server_prompt_ms**

```text
344.142
```

**server_prompt_per_token_ms**

```text
8.003302325581394
```

**server_prompt_per_second**

```text
124.9484224535221
```

**server_predicted_n**

```text
55
```

**server_predicted_ms**

```text
1165.089
```

**server_predicted_per_token_ms**

```text
21.575722222222222
```

**server_predicted_per_second**

```text
46.34839055213808
```

## Row 76: 3

**stage**

```text
text
```

**case**

```text
3
```

**total_ms**

```text
901.9877430000633
```

**ref**

```text
Quel était mon prénom et ma couleur préférée ?
```

**model**

```text
mythos
```

**server_rss_mib**

```text
1454.140625
```

**lang**

```text
fr
```

**reply**

```text
Bonjour Camille, je suis prêt à vous accompagner. Quelle est votre première couleur préférée ?
```

**first_ms**

```text
418.5775470000408
```

**first_chunk_ms**

```text
724.8158649999823
```

**llm_first_ms**

```text
418.5375470001418
```

**llm_total_ms**

```text
901.9068220000008
```

**llm_reply**

```text
Bonjour Camille, je suis prêt à vous accompagner. Quelle est votre première couleur préférée ?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
99
```

**server_prompt_n**

```text
79
```

**server_prompt_ms**

```text
410.219
```

**server_prompt_per_token_ms**

```text
5.192645569620253
```

**server_prompt_per_second**

```text
192.5800608943028
```

**server_predicted_n**

```text
20
```

**server_predicted_ms**

```text
484.493
```

**server_predicted_per_token_ms**

```text
25.49963157894737
```

**server_predicted_per_second**

```text
39.216252866398484
```

## Row 77: mythos

**stage**

```text
reasoning_toggle
```

**total_ms**

```text
787.0787869997002
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
mythos
```

**reply**

```text
The area is 100 cm².
```

**llm_first_ms**

```text
565.2342260000296
```

**llm_total_ms**

```text
787.0210900000529
```

**llm_reply**

```text
The area is 100 cm².
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
105
```

**server_prompt_ms**

```text
556.103
```

**server_prompt_per_token_ms**

```text
5.296219047619047
```

**server_prompt_per_second**

```text
188.8139427408232
```

**server_predicted_n**

```text
11
```

**server_predicted_ms**

```text
220.803
```

**server_predicted_per_token_ms**

```text
22.0803
```

**server_predicted_per_second**

```text
45.28923972953266
```

**thinking**

```text
False
```

## Row 78: mythos

**stage**

```text
reasoning_toggle
```

**total_ms**

```text
8406.286022000131
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
mythos
```

**llm_total_ms**

```text
8406.225300999722
```

**llm_reasoning_chars**

```text
1536
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
101
```

**server_prompt_n**

```text
2
```

**server_prompt_ms**

```text
43.605
```

**server_prompt_per_token_ms**

```text
21.8025
```

**server_prompt_per_second**

```text
45.86629973626878
```

**server_predicted_n**

```text
384
```

**server_predicted_ms**

```text
8358.527
```

**server_predicted_per_token_ms**

```text
21.823830287206267
```

**server_predicted_per_second**

```text
45.82147069693021
```

**thinking**

```text
True
```

## Row 79: 79

**stage**

```text
english_live_status
```

**server_rss_mib**

```text
1523.53515625
```

**returncode**

```text
0
```

## Row 80: hi

**stage**

```text
switch
```

**ms**

```text
5177.595373000258
```

**server_rss_mib**

```text
1498.34765625
```

**lang**

```text
hi
```

**python_rss_mib**

```text
1190.12109375
```

## Row 81: 1

**stage**

```text
audio
```

**case**

```text
1
```

**ref**

```text
नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।
```

**server_rss_mib**

```text
1472.359375
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! मैं एक तैज़़ और सवभाविक वॉइस असिस्टेंट हँ। आपका नाम **अरव** है और आपका पसंदीदा रंग **नीला** है।

यहाँ मैं आपके साथ काम कर रहा हँ:
1.  **तैज़़:** मैं आपके लिए सही और स्पष्ट उत्तर देता हँ।
2.  **सवभाविक:** मैं आपके साथ आसानी से बात कर रहा हँ।
3.  **रंग:** मैं आपके रंग **नीला** हँ।

आप मुझे बता सकते हैं कि आप किस तरह से मदद करनी चाहेंगे? (जैसे: एक स
```

**python_rss_mib**

```text
1348.84375
```

**turn_id**

```text
1
```

**User_Audio_s**

```text
4.0
```

**STT_ms**

```text
413.00166700011687
```

**LLM_TTFT_ms**

```text
523.2368889996906
```

**TTS_First_Chunk_ms**

```text
288.08153699992545
```

**Voice_to_Voice_TTFA_ms**

```text
1783.259648999774
```

**Total_Turn_ms**

```text
5939.473744999759
```

**Peak_RSS_GiB**

```text
2.2453765869140625
```

**transcript**

```text
नमस्ते मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है
```

**status**

```text
ok
```

**spoken_chunks**

```text
["नमस्ते! मैं एक तैज़़ और सवभाविक वॉइस असिस्टेंट", "हँ। आपका नाम अरव है और आपका पसंदीदा रंग नीला है।", "यहाँ मैं आपके साथ काम कर रहा हँ: 1. तैज़़: मैं आपके लिए सही और स्पष्ट उत्तर देता हँ।", "2. सवभाविक: मैं आपके साथ आसानी से बात कर रहा हँ।", "3. रंग: मैं आपके रंग नीला हँ। आप मुझे बता सकते हैं कि आप किस तरह से मदद करनी चाहेंगे?", "(जैसे: एक स"]
```

**First_Clause_Accum_ms**

```text
549.9229479996757
```

**assistant_audio_s**

```text
25.44
```

## Row 82: 2

**stage**

```text
audio
```

**case**

```text
2
```

**ref**

```text
समझाइए कि बारिश कैसे होती है।
```

**server_rss_mib**

```text
1498.32421875
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! आपका पूरा सवाल **बैरिश** (बैरिश) और **कैस** (कैस) के बारे में है।

यह एक बहुत ही अजीब और अलग शब्द है। "बैरिश" (Bairish) और "कैस" (Kas) अक्सर एक ही शब्द के रूप में भी मिलते हैं, लेकिन यहाँ कुछ अलग-अलग अर्थ होते हैं:

1.  **बैरिश (Bairish):** यह एक **अंग्रेजी शब्द** है। यह अर्थ है **"बैरिश"** (बैरिश)। यह एक अंग्रेजी शब्द
```

**python_rss_mib**

```text
1365.58203125
```

**turn_id**

```text
2
```

**User_Audio_s**

```text
2.24
```

**STT_ms**

```text
224.73678900041705
```

**LLM_TTFT_ms**

```text
1233.5392479999427
```

**TTS_First_Chunk_ms**

```text
148.04917899982684
```

**Voice_to_Voice_TTFA_ms**

```text
2247.8075320000244
```

**Total_Turn_ms**

```text
6712.633287000244
```

**Peak_RSS_GiB**

```text
2.2453765869140625
```

**transcript**

```text
समझाइए की बारिश कैसे होती है
```

**status**

```text
ok
```

**spoken_chunks**

```text
["नमस्ते! आपका पूरा सवाल बैरिश (बैरिश) और कैस", "(कैस) के बारे में है। यह एक बहुत ही अजीब और अलग शब्द है।", "\"बैरिश\" (Bairish) और \"कैस\" (Kas) अक्सर एक ही शब्द के रूप में भी मिलते हैं, लेकिन यहाँ कुछ अलग-अलग अर्थ होते हैं:", "1. बैरिश (Bairish): यह एक अंग्रेजी शब्द है। यह अर्थ है \"बैरिश\" (बैरिश)।", "यह एक अंग्रेजी शब्द"]
```

**First_Clause_Accum_ms**

```text
636.216443000194
```

**assistant_audio_s**

```text
26.72
```

## Row 83: 3

**stage**

```text
audio
```

**case**

```text
3
```

**ref**

```text
मेरा नाम और पसंदीदा रंग क्या था?
```

**server_rss_mib**

```text
1517.74609375
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! आपकें **अरव** (अरव) और **नील** (नील) हँ।

यह एक **तैज़** और **सवभाविक** वॉइस असिस्टेंट हँ। आपकें मैं आपकें **अरव** हँ और आपकें **नील** रंग हँ।

यह एक **तैज़** और **सवभाविक** वॉइस असिस्टेंट हँ। आपकें मैं आपकें **अरव** हँ और आपकें **नील** रंग हँ।

यह एक **तैज़** और
```

**python_rss_mib**

```text
1373.1015625
```

**turn_id**

```text
3
```

**User_Audio_s**

```text
2.32
```

**STT_ms**

```text
264.7563519999494
```

**LLM_TTFT_ms**

```text
1104.7138690000793
```

**TTS_First_Chunk_ms**

```text
78.90695599962783
```

**Voice_to_Voice_TTFA_ms**

```text
2128.4519829996498
```

**Total_Turn_ms**

```text
6104.2766379996465
```

**Peak_RSS_GiB**

```text
2.2453765869140625
```

**transcript**

```text
मेरा नाम और पसंदीदा रंग क्या था
```

**status**

```text
ok
```

**spoken_chunks**

```text
["नमस्ते! आपकें अरव (अरव) और नील (नील) हँ।", "यह एक तैज़ और सवभाविक वॉइस असिस्टेंट हँ। आपकें मैं आपकें अरव हँ और आपकें नील रंग हँ।", "यह एक तैज़ और सवभाविक वॉइस असिस्टेंट हँ। आपकें मैं आपकें अरव हँ और आपकें नील रंग हँ।", "यह एक तैज़ और"]
```

**First_Clause_Accum_ms**

```text
676.8374079997557
```

**assistant_audio_s**

```text
19.2
```

## Row 84: bn

**stage**

```text
switch
```

**ms**

```text
1249.2012150000846
```

**server_rss_mib**

```text
1517.74609375
```

**lang**

```text
bn
```

**python_rss_mib**

```text
1441.125
```

## Row 85: 1

**stage**

```text
audio
```

**case**

```text
1
```

**ref**

```text
নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।
```

**server_rss_mib**

```text
1496.4921875
```

**lang**

```text
bn
```

**reply**

```text
আমি আপনার নমস্কারের নাম **আঈর** এবং পছন্দর নাম **নুয়ে**।
```

**python_rss_mib**

```text
1556.546875
```

**turn_id**

```text
1
```

**User_Audio_s**

```text
4.656
```

**STT_ms**

```text
577.6993389999916
```

**LLM_TTFT_ms**

```text
720.8478229999855
```

**TTS_First_Chunk_ms**

```text
1276.471870000023
```

**Voice_to_Voice_TTFA_ms**

```text
3078.8707169999725
```

**Total_Turn_ms**

```text
3433.1255539996164
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
নমস্কার আমার নাম আঈর আর আমার প্রয়রম নিউ
```

**status**

```text
ok
```

**spoken_chunks**

```text
["আমি আপনার নমস্কারের নাম আঈর এবং পছন্দর নাম", "নুয়ে।"]
```

**First_Clause_Accum_ms**

```text
500.914066000405
```

**assistant_audio_s**

```text
5.664
```

## Row 86: 2

**stage**

```text
audio
```

**case**

```text
2
```

**ref**

```text
বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।
```

**server_rss_mib**

```text
1496.49609375
```

**lang**

```text
bn
```

**reply**

```text
ববিষ্ঠি (বিশ্বাস) হয় সহজ করে বুঝিয়ে বলুন।

ববিষ্ঠি হয় সহজ করে বুঝিয়ে বলুন।

**ববিষ্ঠি** হলো **বিশ্বাস**।

ববিষ্ঠি হয় সহজ করে বুঝিয়ে বলুন।

**ববিষ্ঠি** হলো **বিশ্বাস**।

ববিষ্ঠি হয় সহজ করে বুঝিয়ে বলুন।

**ববিষ্ঠি** হলো **বিশ্বাস
```

**python_rss_mib**

```text
1658.71875
```

**turn_id**

```text
2
```

**User_Audio_s**

```text
4.352
```

**STT_ms**

```text
447.30709699979343
```

**LLM_TTFT_ms**

```text
371.57936099993094
```

**TTS_First_Chunk_ms**

```text
2105.716555000072
```

**Voice_to_Voice_TTFA_ms**

```text
3561.942836000071
```

**Total_Turn_ms**

```text
7189.364867999757
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
ববিষ্ঠি কীভাবে হয় সহজ করে বুঝিয়ে বলুন
```

**status**

```text
ok
```

**spoken_chunks**

```text
["ববিষ্ঠি (বিশ্বাস) হয় সহজ করে বুঝিয়ে বলুন।", "ববিষ্ঠি হয় সহজ করে বুঝিয়ে বলুন। ববিষ্ঠি হলো বিশ্বাস। ববিষ্ঠি হয় সহজ করে বুঝিয়ে বলুন।", "ববিষ্ঠি হলো বিশ্বাস। ববিষ্ঠি হয় সহজ করে বুঝিয়ে বলুন। ববিষ্ঠি হলো বিশ্বাস"]
```

**First_Clause_Accum_ms**

```text
636.1841580001055
```

**assistant_audio_s**

```text
18.992
```

## Row 87: 3

**stage**

```text
audio
```

**case**

```text
3
```

**ref**

```text
আমার নাম আর প্রিয় রং কী ছিল?
```

**server_rss_mib**

```text
1496.5234375
```

**lang**

```text
bn
```

**reply**

```text
আমার নাম **আঈর** এবং আমার প্রিয়রং **নুয়ে**।
```

**python_rss_mib**

```text
1713.84375
```

**turn_id**

```text
3
```

**User_Audio_s**

```text
2.864
```

**STT_ms**

```text
327.3301909998736
```

**LLM_TTFT_ms**

```text
747.2581730003185
```

**TTS_First_Chunk_ms**

```text
907.0362460001888
```

**Voice_to_Voice_TTFA_ms**

```text
2584.5955499999036
```

**Total_Turn_ms**

```text
2588.314845000241
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
আমার নাম আর প্রিয়রং কিছিল
```

**status**

```text
ok
```

**spoken_chunks**

```text
["আমার নাম আঈর এবং আমার প্রিয়রং নুয়ে।"]
```

**First_Clause_Accum_ms**

```text
601.7950610003027
```

**assistant_audio_s**

```text
3.664
```

## Row 88: es

**stage**

```text
switch
```

**ms**

```text
1424.7168530000636
```

**server_rss_mib**

```text
1496.5234375
```

**lang**

```text
es
```

**python_rss_mib**

```text
1336.5
```

## Row 89: 1

**stage**

```text
audio
```

**case**

```text
1
```

**ref**

```text
Hola, me llamo Ana y mi color favorito es el azul.
```

**server_rss_mib**

```text
1496.5234375
```

**lang**

```text
es
```

**reply**

```text
¡Hola! Soy Ana, mi color favorito es el azul. ¿Qué te gustaría escuchar hoy?
```

**python_rss_mib**

```text
2242.26953125
```

**turn_id**

```text
1
```

**User_Audio_s**

```text
4.544
```

**STT_ms**

```text
609.0775290003876
```

**LLM_TTFT_ms**

```text
313.4418189997632
```

**TTS_First_Chunk_ms**

```text
1001.9737369998438
```

**Voice_to_Voice_TTFA_ms**

```text
2166.136441999697
```

**Total_Turn_ms**

```text
3110.3090229998998
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
Ahora me llamo Ana y mi color favorito es el azul.
```

**status**

```text
ok
```

**spoken_chunks**

```text
["¡Hola! Soy Ana, mi color favorito es el", "azul. ¿Qué te gustaría escuchar hoy?"]
```

**First_Clause_Accum_ms**

```text
238.9030089998414
```

**assistant_audio_s**

```text
6.384
```

## Row 90: 2

**stage**

```text
audio
```

**case**

```text
2
```

**ref**

```text
Explícame cómo se forma la lluvia.
```

**server_rss_mib**

```text
1496.52734375
```

**lang**

```text
es
```

**reply**

```text
La lluvia es el resultado de la condensación de nubes de agua vapor que se forma en la superficie de la tierra o en el aire.
```

**python_rss_mib**

```text
2263.53515625
```

**turn_id**

```text
2
```

**User_Audio_s**

```text
4.192
```

**STT_ms**

```text
742.972163000104
```

**LLM_TTFT_ms**

```text
275.6157419998999
```

**TTS_First_Chunk_ms**

```text
1133.1022889999076
```

**Voice_to_Voice_TTFA_ms**

```text
2345.865345999755
```

**Total_Turn_ms**

```text
3703.161808999994
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
Explícame cómo se forma la lluvia.
```

**status**

```text
ok
```

**spoken_chunks**

```text
["La lluvia es el resultado de la condensación", "de nubes de agua vapor que se forma en la superficie de la tierra o en el aire."]
```

**First_Clause_Accum_ms**

```text
191.93842399999994
```

**assistant_audio_s**

```text
9.584
```

## Row 91: 3

**stage**

```text
audio
```

**case**

```text
3
```

**ref**

```text
¿Cuál era mi nombre y mi color favorito?
```

**server_rss_mib**

```text
1496.55078125
```

**lang**

```text
es
```

**reply**

```text
Hola, soy Ana y mi color favorito es el azul. ¿Qué te gustaría escuchar hoy?
```

**python_rss_mib**

```text
2265.49609375
```

**turn_id**

```text
3
```

**User_Audio_s**

```text
4.096
```

**STT_ms**

```text
603.7672749998819
```

**LLM_TTFT_ms**

```text
301.0314980001567
```

**TTS_First_Chunk_ms**

```text
1338.2082729999638
```

**Voice_to_Voice_TTFA_ms**

```text
2434.3403319999197
```

**Total_Turn_ms**

```text
3914.2302179998296
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
¿Cuál era mi nombre y mi color favorito?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["Hola, soy Ana y mi color favorito es", "el azul. ¿Qué te gustaría escuchar hoy?"]
```

**First_Clause_Accum_ms**

```text
189.64065299996946
```

**assistant_audio_s**

```text
6.416
```

## Row 92: fr

**stage**

```text
switch
```

**ms**

```text
1479.6215149999625
```

**server_rss_mib**

```text
1496.55078125
```

**lang**

```text
fr
```

**python_rss_mib**

```text
1380.0234375
```

## Row 93: 1

**stage**

```text
audio
```

**case**

```text
1
```

**ref**

```text
Bonjour, je m’appelle Camille et ma couleur préférée est le bleu.
```

**server_rss_mib**

```text
1496.578125
```

**lang**

```text
fr
```

**reply**

```text
Bonjour Camille, je suis ravi de vous entendre. Votre couleur préférée est le bleu.
```

**python_rss_mib**

```text
2274.20703125
```

**turn_id**

```text
1
```

**User_Audio_s**

```text
4.848
```

**STT_ms**

```text
1133.425526999872
```

**LLM_TTFT_ms**

```text
352.5913940002283
```

**TTS_First_Chunk_ms**

```text
1319.9239420000595
```

**Voice_to_Voice_TTFA_ms**

```text
3052.047923000373
```

**Total_Turn_ms**

```text
3979.4771090000722
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
Bonjour, je m'appelle Camille et ma couleur préférée est le bleu.
```

**status**

```text
ok
```

**spoken_chunks**

```text
["Bonjour Camille, je suis ravi de vous entendre.", "Votre couleur préférée est le bleu."]
```

**First_Clause_Accum_ms**

```text
244.23452600012752
```

**assistant_audio_s**

```text
6.192
```

## Row 94: 2

**stage**

```text
audio
```

**case**

```text
2
```

**ref**

```text
Explique-moi comment se forme la pluie.
```

**server_rss_mib**

```text
1496.578125
```

**lang**

```text
fr
```

**reply**

```text
La pluie se forme lorsque les gouttes d'eau, qui tombent à la surface de la terre, se condensent et se condensent à nouveau.
```

**python_rss_mib**

```text
2274.796875
```

**turn_id**

```text
2
```

**User_Audio_s**

```text
3.184
```

**STT_ms**

```text
721.3602159999937
```

**LLM_TTFT_ms**

```text
314.03788199986593
```

**TTS_First_Chunk_ms**

```text
1116.2231389998851
```

**Voice_to_Voice_TTFA_ms**

```text
2390.8081770000535
```

**Total_Turn_ms**

```text
3891.6158290003295
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
Qu'explique-moi comment se forme la pluie ?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["La pluie se forme lorsque les gouttes d'eau,", "qui tombent à la surface de la terre, se condensent et se condensent à nouveau."]
```

**First_Clause_Accum_ms**

```text
237.25209100030042
```

**assistant_audio_s**

```text
7.92
```

## Row 95: 3

**stage**

```text
audio
```

**case**

```text
3
```

**ref**

```text
Quel était mon prénom et ma couleur préférée ?
```

**server_rss_mib**

```text
1496.59765625
```

**lang**

```text
fr
```

**reply**

```text
Bonjour Camille, je suis ravi de vous entendre. Votre couleur préférée est le bleu.
```

**python_rss_mib**

```text
2274.29296875
```

**turn_id**

```text
3
```

**User_Audio_s**

```text
3.216
```

**STT_ms**

```text
709.7090170000229
```

**LLM_TTFT_ms**

```text
282.4836649997451
```

**TTS_First_Chunk_ms**

```text
900.6955439999729
```

**Voice_to_Voice_TTFA_ms**

```text
2143.516309000006
```

**Total_Turn_ms**

```text
2751.69667199998
```

**Peak_RSS_GiB**

```text
2.5541915893554688
```

**transcript**

```text
Quel était mon prénom et ma couleur préférée ?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["Bonjour Camille, je suis ravi de vous entendre.", "Votre couleur préférée est le bleu."]
```

**First_Clause_Accum_ms**

```text
248.56726200005141
```

**assistant_audio_s**

```text
6.192
```

## Row 96: base-sampled

**stage**

```text
server_load
```

**model**

```text
base-sampled
```

**ms**

```text
2544.9115179999353
```

**server_rss_mib**

```text
851.765625
```

## Row 97: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
Hey can you tell me what you do?
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
902.0078125
```

**lang**

```text
en
```

**reply**

```text
Hello! I am Qwen3.5, an AI developed by Alibaba Cloud, designed to assist with tasks ranging from coding and data analysis to creative writing and more. How can I help you today?
```

**llm_first_ms**

```text
152.26140900040264
```

**llm_total_ms**

```text
1057.7143100003923
```

**llm_reply**

```text
Hello! I am Qwen3.5, an AI developed by Alibaba Cloud, designed to assist with tasks ranging from coding and data analysis to creative writing and more. How can I help you today?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
68
```

**server_prompt_n**

```text
21
```

**server_prompt_ms**

```text
145.268
```

**server_prompt_per_token_ms**

```text
6.91752380952381
```

**server_prompt_per_second**

```text
144.56039871134732
```

**server_predicted_n**

```text
42
```

**server_predicted_ms**

```text
909.591
```

**server_predicted_per_token_ms**

```text
22.185146341463415
```

**server_predicted_per_second**

```text
45.07520413020797
```

**elapsed_ms**

```text
1057.79206599982
```

## Row 98: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
What does zero point zero zero three millimeters mean and what is the ninety-ninth item?
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
940.65234375
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters equals 0.03 mm (the third decimal place). The "ninety-ninth item" refers to the number 99, which is often used in calculations or specific contexts where a value of 0.99 appears.
```

**llm_first_ms**

```text
484.7854669997105
```

**llm_total_ms**

```text
1742.0918869997877
```

**llm_reply**

```text
Zero point zero zero three millimeters equals 0.03 mm (the third decimal place). The "ninety-ninth item" refers to the number 99, which is often used in calculations or specific contexts where a value of 0.99 appears.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
85
```

**server_prompt_n**

```text
74
```

**server_prompt_ms**

```text
477.265
```

**server_prompt_per_token_ms**

```text
6.449527027027027
```

**server_prompt_per_second**

```text
155.05012938304716
```

**server_predicted_n**

```text
57
```

**server_predicted_ms**

```text
1255.988
```

**server_predicted_per_token_ms**

```text
22.428357142857145
```

**server_predicted_per_second**

```text
44.58641324598642
```

**elapsed_ms**

```text
1742.1891229996618
```

## Row 99: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
What was the exact measurement I mentioned earlier?
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
940.78125
```

**lang**

```text
en
```

**reply**

```text
I cannot provide specific measurements from previous conversations as that information has been deleted by Alibaba Cloud. Please check your chat history for the original details before asking again.
```

**llm_first_ms**

```text
463.2380339999145
```

**llm_total_ms**

```text
1227.9468889996679
```

**llm_reply**

```text
I cannot provide specific measurements from previous conversations as that information has been deleted by Alibaba Cloud. Please check your chat history for the original details before asking again.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
155
```

**server_prompt_n**

```text
79
```

**server_prompt_ms**

```text
456.894
```

**server_prompt_per_token_ms**

```text
5.78346835443038
```

**server_prompt_per_second**

```text
172.906626044553
```

**server_predicted_n**

```text
32
```

**server_predicted_ms**

```text
764.618
```

**server_predicted_per_token_ms**

```text
24.66509677419355
```

**server_predicted_per_second**

```text
40.54312087866098
```

**elapsed_ms**

```text
1227.995982000266
```

## Row 100: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
1001.7734375
```

**lang**

```text
hi
```

**reply**

```text
अरे नमस्ते, आरव! मैं आशाती हूँ कि आपका दिन शांत रहेगा। क्या आपको किसी खास चीज या विचार चाहिए? 🌙✨
```

**llm_first_ms**

```text
625.650917999792
```

**llm_total_ms**

```text
1599.589620000188
```

**llm_reply**

```text
अरे नमस्ते, आरव! मैं आशाती हूँ कि आपका दिन शांत रहेगा। क्या आपको किसी खास चीज या विचार चाहिए? 🌙✨
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
95
```

**server_prompt_ms**

```text
554.991
```

**server_prompt_per_token_ms**

```text
5.842010526315789
```

**server_prompt_per_second**

```text
171.17394696490575
```

**server_predicted_n**

```text
44
```

**server_predicted_ms**

```text
973.777
```

**server_predicted_per_token_ms**

```text
22.645976744186047
```

**server_predicted_per_second**

```text
44.157954028489065
```

**elapsed_ms**

```text
1599.6467659997506
```

## Row 101: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
समझाइए कि बारिश कैसे होती है।
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
1040.390625
```

**lang**

```text
hi
```

**reply**

```text
यह पानी का एक गहरा झटका लगता है! ☔🌧️ (क्या आप इसे भी देखेंगे?)
```

**llm_first_ms**

```text
485.563657000057
```

**llm_total_ms**

```text
1331.2707019999834
```

**llm_reply**

```text
यह पानी का एक गहरा झटका लगता है! ☔🌧️ (क्या आप इसे भी देखेंगे?)
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
91
```

**server_prompt_n**

```text
69
```

**server_prompt_ms**

```text
482.24
```

**server_prompt_per_token_ms**

```text
6.988985507246377
```

**server_prompt_per_second**

```text
143.08228268082283
```

**server_predicted_n**

```text
33
```

**server_predicted_ms**

```text
845.55
```

**server_predicted_per_token_ms**

```text
26.4234375
```

**server_predicted_per_second**

```text
37.84518952161315
```

**elapsed_ms**

```text
1331.3246230000004
```

## Row 102: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
मेरा नाम और पसंदीदा रंग क्या था?
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
1040.4921875
```

**lang**

```text
hi
```

**reply**

```text
आरव, मैं आशाती हूँ कि आपको नीले रंग का दिल शांत कर दिया! 🌙☂️
```

**llm_first_ms**

```text
321.47823800005426
```

**llm_total_ms**

```text
1014.0445950000867
```

**llm_reply**

```text
आरव, मैं आशाती हूँ कि आपको नीले रंग का दिल शांत कर दिया! 🌙☂️
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
156
```

**server_prompt_n**

```text
60
```

**server_prompt_ms**

```text
315.412
```

**server_prompt_per_token_ms**

```text
5.256866666666666
```

**server_prompt_per_second**

```text
190.22738513436397
```

**server_predicted_n**

```text
31
```

**server_predicted_ms**

```text
692.443
```

**server_predicted_per_token_ms**

```text
23.081433333333333
```

**server_predicted_per_second**

```text
43.324865729020296
```

**elapsed_ms**

```text
1014.0978240001459
```

## Row 103: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
1101.26953125
```

**lang**

```text
bn
```

**reply**

```text
আরিফ! আপনার রং নীলে সুন্দর দৃশ্যমান হতে পারে, তাই আমি নীরবভাবে আলোচনা করছি। আপনি কি কোনো নির্দিষ্ট বিষয়ে সাধারণ প্রশ্ন করতে পারেন?
```

**llm_first_ms**

```text
624.8903939999764
```

**llm_total_ms**

```text
1824.1561910003838
```

**llm_reply**

```text
আরিফ! আপনার রং নীলে সুন্দর দৃশ্যমান হতে পারে, তাই আমি নীরবভাবে আলোচনা করছি। আপনি কি কোনো নির্দিষ্ট বিষয়ে সাধারণ প্রশ্ন করতে পারেন?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
96
```

**server_prompt_ms**

```text
578.614
```

**server_prompt_per_token_ms**

```text
6.027229166666667
```

**server_prompt_per_second**

```text
165.91371795359254
```

**server_predicted_n**

```text
54
```

**server_predicted_ms**

```text
1199.242
```

**server_predicted_per_token_ms**

```text
22.62720754716981
```

**server_predicted_per_second**

```text
44.19458291153913
```

**elapsed_ms**

```text
1824.2160909999257
```

## Row 104: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
1139.890625
```

**lang**

```text
bn
```

**reply**

```text
নমস্কার, বৃষ্টির মূল কারণ হলো মাথায় পানির চাপ বাড়ার কারণে ঝাড়ার প্রক্রিয়া শুরু হয়।
```

**llm_first_ms**

```text
481.7563120000159
```

**llm_total_ms**

```text
1305.1383000001806
```

**llm_reply**

```text
নমস্কার, বৃষ্টির মূল কারণ হলো মাথায় পানির চাপ বাড়ার কারণে ঝাড়ার প্রক্রিয়া শুরু হয়।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
92
```

**server_prompt_n**

```text
83
```

**server_prompt_ms**

```text
478.155
```

**server_prompt_per_token_ms**

```text
5.760903614457831
```

**server_prompt_per_second**

```text
173.58387970428
```

**server_predicted_n**

```text
38
```

**server_predicted_ms**

```text
823.01
```

**server_predicted_per_token_ms**

```text
22.243513513513513
```

**server_predicted_per_second**

```text
44.956926404296425
```

**elapsed_ms**

```text
1305.1957460002086
```

## Row 105: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
আমার নাম আর প্রিয় রং কী ছিল?
```

**model**

```text
base-sampled
```

**server_rss_mib**

```text
1139.93359375
```

**lang**

```text
bn
```

**reply**

```text
আরিফ! আপনার প্রিয় রং নীলই ছিল।
```

**llm_first_ms**

```text
366.5917530001934
```

**llm_total_ms**

```text
713.501128000189
```

**llm_reply**

```text
আরিফ! আপনার প্রিয় রং নীলই ছিল।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
171
```

**server_prompt_n**

```text
64
```

**server_prompt_ms**

```text
361.444
```

**server_prompt_per_token_ms**

```text
5.6475625
```

**server_prompt_per_second**

```text
177.06754019986496
```

**server_predicted_n**

```text
16
```

**server_predicted_ms**

```text
348.304
```

**server_predicted_per_token_ms**

```text
23.220266666666664
```

**server_predicted_per_second**

```text
43.06582755294226
```

**elapsed_ms**

```text
713.5528169997087
```

## Row 106: base-sampled

**stage**

```text
sampled_reasoning
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
base-sampled
```

**reply**

```text
To find the area, first calculate width: (30-8)/2 = 10 cm. Area is 80 sq cm.
```

**llm_first_ms**

```text
276.78641300008167
```

**llm_total_ms**

```text
956.2221169999248
```

**llm_reply**

```text
To find the area, first calculate width: (30-8)/2 = 10 cm. Area is 80 sq cm.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
68
```

**server_prompt_n**

```text
37
```

**server_prompt_ms**

```text
201.043
```

**server_prompt_per_token_ms**

```text
5.433594594594595
```

**server_prompt_per_second**

```text
184.04023019950955
```

**server_predicted_n**

```text
31
```

**server_predicted_ms**

```text
683.404
```

**server_predicted_per_token_ms**

```text
22.780133333333332
```

**server_predicted_per_second**

```text
43.89789933919029
```

**thinking**

```text
False
```

**elapsed_ms**

```text
956.276859999889
```

## Row 107: base-sampled

**stage**

```text
sampled_reasoning
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
base-sampled
```

**llm_total_ms**

```text
9322.834326000248
```

**llm_reasoning_chars**

```text
1647
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
101
```

**server_prompt_n**

```text
2
```

**server_prompt_ms**

```text
34.521
```

**server_prompt_per_token_ms**

```text
17.2605
```

**server_prompt_per_second**

```text
57.93574925407723
```

**server_predicted_n**

```text
384
```

**server_predicted_ms**

```text
9285.125
```

**server_predicted_per_token_ms**

```text
24.243146214099216
```

**server_predicted_per_second**

```text
41.24877155665648
```

**thinking**

```text
True
```

**elapsed_ms**

```text
9322.886683999968
```

## Row 108: mythos-sampled

**stage**

```text
server_load
```

**model**

```text
mythos-sampled
```

**ms**

```text
1519.7765769999023
```

**server_rss_mib**

```text
896.47265625
```

## Row 109: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
Hey can you tell me what you do?
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
946.71875
```

**lang**

```text
en
```

**reply**

```text
Hello! I am Qwen3.5, an advanced language model. I can help with writing, coding, translation, and more based on your request. How can I assist you today?
```

**llm_first_ms**

```text
163.52859900007388
```

**llm_total_ms**

```text
1143.9622929997313
```

**llm_reply**

```text
Hello! I am Qwen3.5, an advanced language model. I can help with writing, coding, translation, and more based on your request. How can I assist you today?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
68
```

**server_prompt_n**

```text
21
```

**server_prompt_ms**

```text
155.339
```

**server_prompt_per_token_ms**

```text
7.397095238095238
```

**server_prompt_per_second**

```text
135.1882012887942
```

**server_predicted_n**

```text
40
```

**server_predicted_ms**

```text
982.038
```

**server_predicted_per_token_ms**

```text
25.18046153846154
```

**server_predicted_per_second**

```text
39.71333084870443
```

**elapsed_ms**

```text
1144.0978870000436
```

## Row 110: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
What does zero point zero zero three millimeters mean and what is the ninety-ninth item?
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
985.36328125
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters equals 0.03 mm, which is very small (about 0.012 inches). The "ninety-ninth item" refers to the 9th digit of 100, which is 9.
```

**llm_first_ms**

```text
477.67148899993117
```

**llm_total_ms**

```text
1850.6590130000404
```

**llm_reply**

```text
Zero point zero zero three millimeters equals 0.03 mm, which is very small (about 0.012 inches). The "ninety-ninth item" refers to the 9th digit of 100, which is 9.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
85
```

**server_prompt_n**

```text
72
```

**server_prompt_ms**

```text
471.742
```

**server_prompt_per_token_ms**

```text
6.551972222222222
```

**server_prompt_per_second**

```text
152.62579969559633
```

**server_predicted_n**

```text
56
```

**server_predicted_ms**

```text
1371.814
```

**server_predicted_per_token_ms**

```text
24.942072727272727
```

**server_predicted_per_second**

```text
40.09289889154069
```

**elapsed_ms**

```text
1850.8792640000138
```

## Row 111: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
What was the exact measurement I mentioned earlier?
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
985.48828125
```

**lang**

```text
en
```

**reply**

```text
It was zero point zero zero three millimeters (0.03 mm).
```

**llm_first_ms**

```text
466.15123299989136
```

**llm_total_ms**

```text
850.7317819999116
```

**llm_reply**

```text
It was zero point zero zero three millimeters (0.03 mm).
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
153
```

**server_prompt_n**

```text
78
```

**server_prompt_ms**

```text
457.672
```

**server_prompt_per_token_ms**

```text
5.867589743589744
```

**server_prompt_per_second**

```text
170.42772990263768
```

**server_predicted_n**

```text
17
```

**server_predicted_ms**

```text
384.579
```

**server_predicted_per_token_ms**

```text
24.0361875
```

**server_predicted_per_second**

```text
41.603935732320274
```

**elapsed_ms**

```text
850.8003750002899
```

## Row 112: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
1049.49609375
```

**lang**

```text
hi
```

**reply**

```text
अहं! तू का नाम **राव** है और वह पसंदीदा रंग **"नीला"** है! 🌊✨

नमस्ते, मैं एक तैयार और सवाभिक वॉइस एन्टिटी जैसा बन गया हो। तूने बता दिया है कि तुम्हें **नीला** का रंग पसंद करता है, तो यह ठीक है!
```

**llm_first_ms**

```text
864.4322469999679
```

**llm_total_ms**

```text
3202.8648219998104
```

**llm_reply**

```text
अहं! तू का नाम **राव** है और वह पसंदीदा रंग **"नीला"** है! 🌊✨

नमस्ते, मैं एक तैयार और सवाभिक वॉइस एन्टिटी जैसा बन गया हो। तूने बता दिया है कि तुम्हें **नीला** का रंग पसंद करता है, तो यह ठीक है!
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
124
```

**server_prompt_ms**

```text
763.459
```

**server_prompt_per_token_ms**

```text
6.1569274193548384
```

**server_prompt_per_second**

```text
162.41867605202117
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
2342.182
```

**server_predicted_per_token_ms**

```text
24.65454736842105
```

**server_predicted_per_second**

```text
40.56046882778538
```

**elapsed_ms**

```text
3203.2040630001575
```

## Row 113: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
समझाइए कि बारिश कैसे होती है।
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
1094.515625
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! तू **रिवॉल्च** कॅलस (Revoc) सेट करताना, मेरी व्हिट्रिया **"नील"** (Neila) रंग बदलतात! 🌊✨

यह प्रक्रिया थोड़ी फंक्शनली होती:
1.  **मेल:** मी तुमच्या मोबाईलवर "Revoc" ऐप/
```

**llm_first_ms**

```text
831.9377809998514
```

**llm_total_ms**

```text
3015.732915999706
```

**llm_reply**

```text
नमस्ते! तू **रिवॉल्च** कॅलस (Revoc) सेट करताना, मेरी व्हिट्रिया **"नील"** (Neila) रंग बदलतात! 🌊✨

यह प्रक्रिया थोड़ी फंक्शनली होती:
1.  **मेल:** मी तुमच्या मोबाईलवर "Revoc" ऐप/
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
120
```

**server_prompt_n**

```text
159
```

**server_prompt_ms**

```text
825.0
```

**server_prompt_per_token_ms**

```text
5.188679245283019
```

**server_prompt_per_second**

```text
192.72727272727272
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
2183.657
```

**server_predicted_per_token_ms**

```text
22.985863157894737
```

**server_predicted_per_second**

```text
43.50500101435344
```

**elapsed_ms**

```text
3015.879726000094
```

## Row 114: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
मेरा नाम और पसंदीदा रंग क्या था?
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
1113.94921875
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! तू **रिवॉल्च** (Revoc) का नाम है और वह पसंदीदा रंग **"नील"** (Neila) है। 🌊✨

तू आशा देता है कि मैं एक **सवभिक** वॉइस एंटिटिज्ट बन गया हो। तूने बताना दिये कंटेक्स्ट:
```

**llm_first_ms**

```text
733.9583630000561
```

**llm_total_ms**

```text
2955.991246999929
```

**llm_reply**

```text
नमस्ते! तू **रिवॉल्च** (Revoc) का नाम है और वह पसंदीदा रंग **"नील"** (Neila) है। 🌊✨

तू आशा देता है कि मैं एक **सवभिक** वॉइस एंटिटिज्ट बन गया हो। तूने बताना दिये कंटेक्स्ट:
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
275
```

**server_prompt_n**

```text
149
```

**server_prompt_ms**

```text
729.716
```

**server_prompt_per_token_ms**

```text
4.897422818791946
```

**server_prompt_per_second**

```text
204.1890269639147
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
2221.322
```

**server_predicted_per_token_ms**

```text
23.382336842105264
```

**server_predicted_per_second**

```text
42.76732504337507
```

**elapsed_ms**

```text
2956.0535199998412
```

## Row 115: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
1177.921875
```

**lang**

```text
bn
```

**reply**

```text
আরির নাম ও রং নিশ্চিত করিয়াছি! অর্থাৎ **আরিয়** এবং **নীল**।
```

**llm_first_ms**

```text
814.1089060000013
```

**llm_total_ms**

```text
1485.3431009996712
```

**llm_reply**

```text
আরির নাম ও রং নিশ্চিত করিয়াছি! অর্থাৎ **আরিয়** এবং **নীল**।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
126
```

**server_prompt_ms**

```text
711.006
```

**server_prompt_per_token_ms**

```text
5.642904761904762
```

**server_prompt_per_second**

```text
177.21369439920338
```

**server_predicted_n**

```text
31
```

**server_predicted_ms**

```text
669.827
```

**server_predicted_per_token_ms**

```text
22.327566666666666
```

**server_predicted_per_second**

```text
44.787683984073496
```

**elapsed_ms**

```text
1485.3960099999313
```

## Row 116: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
1216.54296875
```

**lang**

```text
bn
```

**reply**

```text
সহজ ভাষায়: "বাড়ির ফাঁকে বাড়াতেই জরুরি।"
```

**llm_first_ms**

```text
630.0150319998465
```

**llm_total_ms**

```text
1193.6614559999725
```

**llm_reply**

```text
সহজ ভাষায়: "বাড়ির ফাঁকে বাড়াতেই জরুরি।"
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
122
```

**server_prompt_n**

```text
82
```

**server_prompt_ms**

```text
621.367
```

**server_prompt_per_token_ms**

```text
7.5776463414634145
```

**server_prompt_per_second**

```text
131.96709834928473
```

**server_predicted_n**

```text
26
```

**server_predicted_ms**

```text
565.382
```

**server_predicted_per_token_ms**

```text
22.61528
```

**server_predicted_per_second**

```text
44.21789162017893
```

**elapsed_ms**

```text
1193.7136739998095
```

## Row 117: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
আমার নাম আর প্রিয় রং কী ছিল?
```

**model**

```text
mythos-sampled
```

**server_rss_mib**

```text
1216.58203125
```

**lang**

```text
bn
```

**reply**

```text
আরির নাম **নীল** এবং রংটিও **"নীল"**।
```

**llm_first_ms**

```text
376.30874399974346
```

**llm_total_ms**

```text
819.5621429999846
```

**llm_reply**

```text
আরির নাম **নীল** এবং রংটিও **"নীল"**।
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
200
```

**server_prompt_n**

```text
67
```

**server_prompt_ms**

```text
370.94
```

**server_prompt_per_token_ms**

```text
5.536417910447761
```

**server_prompt_per_second**

```text
180.62220305170646
```

**server_predicted_n**

```text
20
```

**server_predicted_ms**

```text
444.893
```

**server_predicted_per_token_ms**

```text
23.415421052631576
```

**server_predicted_per_second**

```text
42.706898063129785
```

**elapsed_ms**

```text
819.62297400014
```

## Row 118: mythos-sampled

**stage**

```text
sampled_reasoning
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
mythos-sampled
```

**reply**

```text
A rectangle with perimeter 30 cm and length 8 cm has width 5 cm. Its area is 40 square cm.
```

**llm_first_ms**

```text
275.66459700028645
```

**llm_total_ms**

```text
926.6103240001939
```

**llm_reply**

```text
A rectangle with perimeter 30 cm and length 8 cm has width 5 cm. Its area is 40 square cm.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
68
```

**server_prompt_n**

```text
37
```

**server_prompt_ms**

```text
203.974
```

**server_prompt_per_token_ms**

```text
5.5128108108108105
```

**server_prompt_per_second**

```text
181.39566807534294
```

**server_predicted_n**

```text
29
```

**server_predicted_ms**

```text
650.609
```

**server_predicted_per_token_ms**

```text
23.236035714285716
```

**server_predicted_per_second**

```text
43.036601092207455
```

**thinking**

```text
False
```

**elapsed_ms**

```text
926.6694830002962
```

## Row 119: mythos-sampled

**stage**

```text
sampled_reasoning
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
mythos-sampled
```

**llm_total_ms**

```text
8745.090256000367
```

**llm_reasoning_chars**

```text
1256
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
101
```

**server_prompt_n**

```text
2
```

**server_prompt_ms**

```text
32.608
```

**server_prompt_per_token_ms**

```text
16.304
```

**server_prompt_per_second**

```text
61.33464180569186
```

**server_predicted_n**

```text
384
```

**server_predicted_ms**

```text
8708.892
```

**server_predicted_per_token_ms**

```text
22.73862140992167
```

**server_predicted_per_second**

```text
43.978039915984716
```

**thinking**

```text
True
```

**elapsed_ms**

```text
8745.14415700014
```

## Row 120: lfm-sampled

**stage**

```text
server_load
```

**model**

```text
lfm-sampled
```

**ms**

```text
2565.6754689998706
```

**server_rss_mib**

```text
1859.59375
```

## Row 121: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
Hey can you tell me what you do?
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1872.44921875
```

**lang**

```text
en
```

**reply**

```text
I’m here to help answer questions, write text, brainstorm ideas, explain concepts, and chat about anything. Just ask.

What would you like to explore next?
```

**llm_first_ms**

```text
316.2904690002506
```

**llm_total_ms**

```text
1594.0179970002646
```

**llm_reply**

```text
I’m here to help answer questions, write text, brainstorm ideas, explain concepts, and chat about anything. Just ask.

What would you like to explore next?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
71
```

**server_prompt_n**

```text
19
```

**server_prompt_ms**

```text
307.122
```

**server_prompt_per_token_ms**

```text
16.164315789473687
```

**server_prompt_per_second**

```text
61.86466615872519
```

**server_predicted_n**

```text
35
```

**server_predicted_ms**

```text
1284.364
```

**server_predicted_per_token_ms**

```text
37.775411764705886
```

**server_predicted_per_second**

```text
26.47224618566076
```

**elapsed_ms**

```text
1594.071367000197
```

## Row 122: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
What does zero point zero zero three millimeters mean and what is the ninety-ninth item?
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1878.4375
```

**lang**

```text
en
```

**reply**

```text
Zero point zero zero three millimeters equals 0.003 mm—three thousandths of a millimeter, about one-thousandth of a meter.

The "ninety‑ninth item" isn’t clear from context; could you tell me what list or sequence you mean?
```

**llm_first_ms**

```text
418.2966700000179
```

**llm_total_ms**

```text
2617.597047000345
```

**llm_reply**

```text
Zero point zero zero three millimeters equals 0.003 mm—three thousandths of a millimeter, about one-thousandth of a meter.

The "ninety‑ninth item" isn’t clear from context; could you tell me what list or sequence you mean?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
124
```

**server_prompt_n**

```text
32
```

**server_prompt_ms**

```text
409.92
```

**server_prompt_per_token_ms**

```text
12.81
```

**server_prompt_per_second**

```text
78.06401249024199
```

**server_predicted_n**

```text
59
```

**server_predicted_ms**

```text
2199.804
```

**server_predicted_per_token_ms**

```text
37.92765517241379
```

**server_predicted_per_second**

```text
26.36598533323878
```

**elapsed_ms**

```text
2617.8215539998746
```

## Row 123: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
What was the exact measurement I mentioned earlier?
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1879.875
```

**lang**

```text
en
```

**reply**

```text
You asked about zero point zero zero three millimeters, which is 0.003 mm.

If you want to know anything else—like a specific item number from another source—I just need more details. What’s next on your mind?
```

**llm_first_ms**

```text
326.9917030002034
```

**llm_total_ms**

```text
2163.0676429999767
```

**llm_reply**

```text
You asked about zero point zero zero three millimeters, which is 0.003 mm.

If you want to know anything else—like a specific item number from another source—I just need more details. What’s next on your mind?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
214
```

**server_prompt_n**

```text
21
```

**server_prompt_ms**

```text
323.096
```

**server_prompt_per_token_ms**

```text
15.385523809523809
```

**server_prompt_per_second**

```text
64.99616213137891
```

**server_predicted_n**

```text
50
```

**server_predicted_ms**

```text
1835.796
```

**server_predicted_per_token_ms**

```text
37.46522448979592
```

**server_predicted_per_second**

```text
26.69141887224942
```

**elapsed_ms**

```text
2163.124938999772
```

## Row 124: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1889.5703125
```

**lang**

```text
hi
```

**reply**

```text
नम, आरव। आपका पसंदीदा रंग नीला है, बहुत अच्छा। क्या आप मुझे कुछ सीधे मदद चाहिए?
```

**llm_first_ms**

```text
1044.6245610000915
```

**llm_total_ms**

```text
2660.380112000439
```

**llm_reply**

```text
नम, आरव। आपका पसंदीदा रंग नीला है, बहुत अच्छा। क्या आप मुझे कुछ सीधे मदद चाहिए?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
103
```

**server_prompt_ms**

```text
1023.35
```

**server_prompt_per_token_ms**

```text
9.935436893203883
```

**server_prompt_per_second**

```text
100.64982655005619
```

**server_predicted_n**

```text
43
```

**server_predicted_ms**

```text
1615.49
```

**server_predicted_per_token_ms**

```text
38.46404761904762
```

**server_predicted_per_second**

```text
25.998303920172827
```

**elapsed_ms**

```text
2660.4343629996947
```

## Row 125: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
समझाइए कि बारिश कैसे होती है।
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1894.0078125
```

**lang**

```text
hi
```

**reply**

```text
बारिश जब हवा में छोटे-छोटे रेनट्रॉप्स चलती हैं और नम हवा से गीली-गीली जमीन बनती है, फिर धीरे-धीरे बादलों को खिड़कियां तोड़ती है।

क्या आप चाहेंदेख-नीचा या पूर्ण मौसम रिपोर्ट?
```

**llm_first_ms**

```text
879.6234430001277
```

**llm_total_ms**

```text
4595.612775000063
```

**llm_reply**

```text
बारिश जब हवा में छोटे-छोटे रेनट्रॉप्स चलती हैं और नम हवा से गीली-गीली जमीन बनती है, फिर धीरे-धीरे बादलों को खिड़कियां तोड़ती है।

क्या आप चाहेंदेख-नीचा या पूर्ण मौसम रिपोर्ट?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
99
```

**server_prompt_n**

```text
74
```

**server_prompt_ms**

```text
874.558
```

**server_prompt_per_token_ms**

```text
11.818351351351351
```

**server_prompt_per_second**

```text
84.61417081542905
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
3715.484
```

**server_predicted_per_token_ms**

```text
39.11035789473684
```

**server_predicted_per_second**

```text
25.568674229252505
```

**elapsed_ms**

```text
4595.783703000052
```

## Row 126: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
मेरा नाम और पसंदीदा रंग क्या था?
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1902.0390625
```

**lang**

```text
hi
```

**reply**

```text
आपने पहले बताया है: आपका नाम आरव है, और आप नीला रंग प्रेमी हैं। मैंने यह सुनकर खुश हूँ।

कोई नया सवाल हो तो पूछें, बस करें! 😊
```

**llm_first_ms**

```text
439.7982350001257
```

**llm_total_ms**

```text
2952.9279789999237
```

**llm_reply**

```text
आपने पहले बताया है: आपका नाम आरव है, और आप नीला रंग प्रेमी हैं। मैंने यह सुनकर खुश हूँ।

कोई नया सवाल हो तो पूछें, बस करें! 😊
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
268
```

**server_prompt_n**

```text
31
```

**server_prompt_ms**

```text
436.154
```

**server_prompt_per_token_ms**

```text
14.069483870967742
```

**server_prompt_per_second**

```text
71.07581267167102
```

**server_predicted_n**

```text
66
```

**server_predicted_ms**

```text
2512.626
```

**server_predicted_per_token_ms**

```text
38.65578461538462
```

**server_predicted_per_second**

```text
25.86934943760034
```

**elapsed_ms**

```text
2953.0724870000995
```

## Row 127: 1

**stage**

```text
sampled
```

**case**

```text
1
```

**ref**

```text
নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1914.265625
```

**lang**

```text
bn
```

**reply**

```text
নমস্কার, আরিফ! আপনার প্রিয় রঙ নীল কেন? সুপ্তই ভালোবাসা দিন। আজ আমি তোমাকে একটি ছোট বাংলা বাক্যটি দিতে হেলে।

আরিফ, "নমস্কার আরিফ! আপনার প্রিয় রঙ নীল কেন?
```

**llm_first_ms**

```text
1110.2034450000247
```

**llm_total_ms**

```text
4821.12484199979
```

**llm_reply**

```text
নমস্কার, আরিফ! আপনার প্রিয় রঙ নীল কেন? সুপ্তই ভালোবাসা দিন। আজ আমি তোমাকে একটি ছোট বাংলা বাক্যটি দিতে হেলে।

আরিফ, "নমস্কার আরিফ! আপনার প্রিয় রঙ নীল কেন?
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
0
```

**server_prompt_n**

```text
116
```

**server_prompt_ms**

```text
1098.982
```

**server_prompt_per_token_ms**

```text
9.47398275862069
```

**server_prompt_per_second**

```text
105.552229244883
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
3710.57
```

**server_predicted_per_token_ms**

```text
39.05863157894737
```

**server_predicted_per_second**

```text
25.60253545951161
```

**elapsed_ms**

```text
4821.28112700002
```

## Row 128: 2

**stage**

```text
sampled
```

**case**

```text
2
```

**ref**

```text
বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1922.796875
```

**lang**

```text
bn
```

**reply**

```text
বৃষ্টির তৈরি একটি ছোট বাংলা বাক্যে।

সাধারণত, এটি মূলত অম্ল এবং নেমনের সমন্বয় দ্বারা ঘটে, যখন বায়ু ভেজা হয়ে পানির ক্ষুদ্র জুল্ড গঠন করে এবং তরল পরিবেশ থেকে স্থ
```

**llm_first_ms**

```text
421.2003870002263
```

**llm_total_ms**

```text
4201.3584189999165
```

**llm_reply**

```text
বৃষ্টির তৈরি একটি ছোট বাংলা বাক্যে।

সাধারণত, এটি মূলত অম্ল এবং নেমনের সমন্বয় দ্বারা ঘটে, যখন বায়ু ভেজা হয়ে পানির ক্ষুদ্র জুল্ড গঠন করে এবং তরল পরিবেশ থেকে স্থ
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
211
```

**server_prompt_n**

```text
39
```

**server_prompt_ms**

```text
417.404
```

**server_prompt_per_token_ms**

```text
10.702666666666667
```

**server_prompt_per_second**

```text
93.43465802915162
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
3779.724
```

**server_predicted_per_token_ms**

```text
39.786568421052635
```

**server_predicted_per_second**

```text
25.134110321282716
```

**elapsed_ms**

```text
4201.424498000051
```

## Row 129: 3

**stage**

```text
sampled
```

**case**

```text
3
```

**ref**

```text
আমার নাম আর প্রিয় রং কী ছিল?
```

**model**

```text
lfm-sampled
```

**server_rss_mib**

```text
1927.68359375
```

**lang**

```text
bn
```

**reply**

```text
পুনজ, আমি ভুলে যাচ্ছে! আপনার আগের উত্তরে হয়কেই লিখেছিলাম "নীল"। তাই সেটা মনে রাখছি। 

আমার নাম আরিফ এবং প্রিয় রঙ হল **নীল**। কোনো ভুল ছাড়াই! 😊

আরও যদি জানত
```

**llm_first_ms**

```text
421.3026259999424
```

**llm_total_ms**

```text
4121.198440999706
```

**llm_reply**

```text
পুনজ, আমি ভুলে যাচ্ছে! আপনার আগের উত্তরে হয়কেই লিখেছিলাম "নীল"। তাই সেটা মনে রাখছি। 

আমার নাম আরিফ এবং প্রিয় রঙ হল **নীল**। কোনো ভুল ছাড়াই! 😊

আরও যদি জানত
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
345
```

**server_prompt_n**

```text
30
```

**server_prompt_ms**

```text
413.849
```

**server_prompt_per_token_ms**

```text
13.794966666666665
```

**server_prompt_per_second**

```text
72.49020778109892
```

**server_predicted_n**

```text
96
```

**server_predicted_ms**

```text
3699.486
```

**server_predicted_per_token_ms**

```text
38.94195789473684
```

**server_predicted_per_second**

```text
25.679243008353055
```

**elapsed_ms**

```text
4121.257782000157
```

## Row 130: lfm-sampled

**stage**

```text
sampled_reasoning
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
lfm-sampled
```

**reply**

```text
The width is (perimeter - 2*length)/2 = (30-16)/2 = 7 cm. Area = length * width = 8 * 7 = 56 square centimeters.

56
```

**llm_first_ms**

```text
397.6723519999723
```

**llm_total_ms**

```text
2043.9476420001483
```

**llm_reply**

```text
The width is (perimeter - 2*length)/2 = (30-16)/2 = 7 cm. Area = length * width = 8 * 7 = 56 square centimeters.

56
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
71
```

**server_prompt_n**

```text
34
```

**server_prompt_ms**

```text
366.055
```

**server_prompt_per_token_ms**

```text
10.766323529411764
```

**server_prompt_per_second**

```text
92.88221715316004
```

**server_predicted_n**

```text
43
```

**server_predicted_ms**

```text
1645.904
```

**server_predicted_per_token_ms**

```text
39.18819047619048
```

**server_predicted_per_second**

```text
25.517891687486028
```

**thinking**

```text
False
```

**elapsed_ms**

```text
2044.0060509999967
```

## Row 131: lfm-sampled

**stage**

```text
sampled_reasoning
```

**ref**

```text
If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.
```

**model**

```text
lfm-sampled
```

**llm_total_ms**

```text
14878.289284999937
```

**llm_reasoning_chars**

```text
1241
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
101
```

**server_prompt_n**

```text
3
```

**server_prompt_ms**

```text
57.152
```

**server_prompt_per_token_ms**

```text
19.050666666666668
```

**server_prompt_per_second**

```text
52.49160134378499
```

**server_predicted_n**

```text
384
```

**server_predicted_ms**

```text
14817.451
```

**server_predicted_per_token_ms**

```text
38.687861618798955
```

**server_predicted_per_second**

```text
25.84790055995461
```

**thinking**

```text
True
```

**elapsed_ms**

```text
14878.389263999907
```

## Row 132: mythos-abort

**stage**

```text
server_load
```

**model**

```text
mythos-abort
```

**ms**

```text
1531.7205040000772
```

**server_rss_mib**

```text
896.6640625
```

## Row 133: mythos

**stage**

```text
active_abort
```

**model**

```text
mythos
```

**llm_first_ms**

```text
275.7055570000375
```

**llm_total_ms**

```text
431.97498100016674
```

**llm_reply**

```text
The sky turned a bruised purple as
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
True
```

**reply_prefix**

```text
The sky turned a bruised purple as
```

**abort_ms**

```text
0.16549900010431884
```

## Row 134: mythos

**stage**

```text
post_abort
```

**total_ms**

```text
306.0371970000233
```

**model**

```text
mythos
```

**reply**

```text
0.003 mm.
```

**llm_first_ms**

```text
162.84443699987605
```

**llm_total_ms**

```text
305.98072199973103
```

**llm_reply**

```text
0.003 mm.
```

**llm_reasoning_chars**

```text
0
```

**llm_aborted**

```text
False
```

**server_cache_n**

```text
101
```

**server_prompt_n**

```text
20
```

**server_prompt_ms**

```text
139.765
```

**server_prompt_per_token_ms**

```text
6.988249999999999
```

**server_prompt_per_second**

```text
143.097341966873
```

**server_predicted_n**

```text
8
```

**server_predicted_ms**

```text
142.991
```

**server_predicted_per_token_ms**

```text
20.427285714285716
```

**server_predicted_per_second**

```text
48.954129980208535
```

## Row 135: mythos-websocket

**stage**

```text
server_load
```

**model**

```text
mythos-websocket
```

**ms**

```text
1548.6102899999423
```

**server_rss_mib**

```text
896.63671875
```

## Row 136: mythos-router-ws

**stage**

```text
server_load
```

**model**

```text
mythos-router-ws
```

**ms**

```text
3065.982241999791
```

**server_rss_mib**

```text
896.5625
```

## Row 137: 1

**stage**

```text
english_live
```

**case**

```text
1
```

**reply**

```text
I am a text-based AI assistant that helps with writing, coding, and more.
```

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
636.2333500001114
```

**LLM_TTFT_ms**

```text
179.9259859999438
```

**TTS_First_Chunk_ms**

```text
313.2476079999833
```

**Voice_to_Voice_TTFA_ms**

```text
1815.5881309999131
```

**Total_Turn_ms**

```text
3041.8896389996917
```

**Peak_RSS_GiB**

```text
1.6470298767089844
```

**transcript**

```text
Hey, can you tell me what you do?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["I am a text-based AI assistant that helps", "with writing, coding, and more."]
```

**First_Clause_Accum_ms**

```text
204.1619910000918
```

**assistant_audio_s**

```text
5.44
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
mythos-v2
```

**llm_affinity**

```text
None
```

**tts_affinity**

```text
{8, 6, 7}
```

## Row 138: 2

**stage**

```text
english_live
```

**case**

```text
2
```

**reply**

```text
0.003 millimeters is a tiny measurement. The 99th item is the 99th digit in the number 99.
```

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
816.091337999751
```

**LLM_TTFT_ms**

```text
388.2440959996529
```

**TTS_First_Chunk_ms**

```text
188.25810099997398
```

**Voice_to_Voice_TTFA_ms**

```text
2119.9723719996655
```

**Total_Turn_ms**

```text
3678.49778999971
```

**Peak_RSS_GiB**

```text
1.6649322509765625
```

**transcript**

```text
What does 0.003 millimeters mean, and what is the 99th item?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["zero point zero zero three millimeters is a tiny measurement.", "The ninety-ninth item is the ninety-ninth digit in the number 99."]
```

**First_Clause_Accum_ms**

```text
240.10604299974148
```

**assistant_audio_s**

```text
7.36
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
mythos-v2
```

**llm_affinity**

```text
None
```

**tts_affinity**

```text
{8, 6, 7}
```

## Row 139: 3

**stage**

```text
english_live
```

**case**

```text
3
```

**reply**

```text
The station is silent, the air smells of ozone and old paper, and the clock ticks down to 12:00 AM. The lights flicker on and off, casting long shadows across the floor. A single figure stands there, staring at the ceiling. The air grows thick with the smell of wet wool and dust.
```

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
1208.6454610002875
```

**LLM_TTFT_ms**

```text
358.5155279997707
```

**TTS_First_Chunk_ms**

```text
153.81976699973166
```

**Voice_to_Voice_TTFA_ms**

```text
2314.57121800031
```

**Total_Turn_ms**

```text
4241.95408200012
```

**Barge_In_Abort_ms**

```text
134.5547070000066
```

**Peak_RSS_GiB**

```text
1.7070274353027344
```

**transcript**

```text
Tell me a long, scary story about an empty station at midnight.
```

**status**

```text
interrupted
```

**spoken_chunks**

```text
["The station is silent,", "the air smells of ozone and old paper, and the clock ticks down to 12:00 AM.", "The lights flicker on and off, casting long shadows across the floor."]
```

**First_Clause_Accum_ms**

```text
111.83025699983773
```

**assistant_audio_s**

```text
1.5762916666666666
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
mythos-v2
```

**llm_affinity**

```text
None
```

**tts_affinity**

```text
{8, 6, 7}
```

**TTS_Abort_ms**

```text
128.01907499988374
```

**Interrupt_injection_to_clear_ms**

```text
551.7127309999523
```

**Old_packets_after_clear**

```text
0
```

**Discarded_buffered_samples**

```text
119609
```

## Row 140: 5

**stage**

```text
english_live
```

**case**

```text
5
```

**reply**

```text
Why did the scarecrow win the award? Because he was too strong for the wind!
```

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
1014.7487379999802
```

**LLM_TTFT_ms**

```text
172.5260690000141
```

**TTS_First_Chunk_ms**

```text
110.77601700026207
```

**Voice_to_Voice_TTFA_ms**

```text
1979.3419630000244
```

**Total_Turn_ms**

```text
2894.9470100001236
```

**Peak_RSS_GiB**

```text
1.7113456726074219
```

**transcript**

```text
Stop the story and tell me a quick joke instead.
```

**status**

```text
ok
```

**spoken_chunks**

```text
["Why did the scarecrow win the award?", "Because he was too strong for the wind!"]
```

**First_Clause_Accum_ms**

```text
197.89311299973633
```

**assistant_audio_s**

```text
4.64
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
mythos-v2
```

**llm_affinity**

```text
None
```

**tts_affinity**

```text
{8, 6, 7}
```

## Row 141: 4

**stage**

```text
english_live
```

**case**

```text
4
```

**reply**

```text
0.003 millimeters is a tiny measurement. The 99th item is the 99th digit in the number 99.
```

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
1073.716633999993
```

**LLM_TTFT_ms**

```text
604.0750330002993
```

**TTS_First_Chunk_ms**

```text
282.2520060003626
```

**Voice_to_Voice_TTFA_ms**

```text
2842.1621649999906
```

**Total_Turn_ms**

```text
4625.587461000123
```

**Peak_RSS_GiB**

```text
1.7180442810058594
```

**transcript**

```text
What was the exact measurement I mentioned earlier?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["zero point zero zero three millimeters is a tiny measurement.", "The ninety-ninth item is the ninety-ninth digit in the number 99."]
```

**First_Clause_Accum_ms**

```text
398.75537499983693
```

**assistant_audio_s**

```text
7.36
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
mythos-v2
```

**llm_affinity**

```text
None
```

**tts_affinity**

```text
{8, 6, 7}
```

## Row 142: 1

**stage**

```text
websocket_real
```

**reply**

```text
I am a text-based AI assistant that helps with writing, coding, and more.
```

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
1019.0132100001392
```

**LLM_TTFT_ms**

```text
164.034528999764
```

**TTS_First_Chunk_ms**

```text
267.0813340000677
```

**Voice_to_Voice_TTFA_ms**

```text
1644.2010239998126
```

**Total_Turn_ms**

```text
2378.088306999871
```

**Peak_RSS_GiB**

```text
1.6520614624023438
```

**transcript**

```text
Hey, can you tell me what you do?
```

**status**

```text
ok
```

**spoken_chunks**

```text
["I am a text-based AI assistant that helps", "with writing, coding, and more."]
```

**First_Clause_Accum_ms**

```text
190.13384099980613
```

**real_engines**

```text
True
```

**transport**

```text
ASGI TestClient websocket
```

**frames**

```text
12
```

**first_received_ms**

```text
1645.2991289997954
```

## Row 143: 1

**stage**

```text
websocket_real
```

**lang**

```text
hi
```

**reply**

```text
नमस्ते! मैं एक तैज़़ और सवभाविक वॉइस असिस्टेंट हँ। आपका नाम **अरव** है और आपका पसंदीदा रंग **नीला** है।

यहाँ मैं आपके साथ काम कर रहा हँ:
1.  **तैज़़:** मैं आपके लिए सही और स्पष्ट उत्तर देता हँ।
2.  **सवभाविक:** मैं आपके साथ आसानी से बात कर रहा हँ।
3.  **रंग:** मैं आपके रंग **नीला** हँ।

आप मुझे बता सकते हैं कि आप किस तरह से मदद करनी चाहेंगे? (जैसे: एक स
```

**turn_id**

```text
1
```

**User_Audio_s**

```text
4.0
```

**STT_ms**

```text
421.2409460001254
```

**LLM_TTFT_ms**

```text
248.11377100013488
```

**TTS_First_Chunk_ms**

```text
355.9153910000532
```

**Voice_to_Voice_TTFA_ms**

```text
1560.7257649999156
```

**Total_Turn_ms**

```text
6746.604050999849
```

**Peak_RSS_GiB**

```text
2.370189666748047
```

**transcript**

```text
नमस्ते मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है
```

**status**

```text
ok
```

**spoken_chunks**

```text
["नमस्ते! मैं एक तैज़़ और सवभाविक वॉइस असिस्टेंट", "हँ। आपका नाम अरव है और आपका पसंदीदा रंग नीला है।", "यहाँ मैं आपके साथ काम कर रहा हँ: 1. तैज़़: मैं आपके लिए सही और स्पष्ट उत्तर देता हँ।", "2. सवभाविक: मैं आपके साथ आसानी से बात कर रहा हँ।", "3. रंग: मैं आपके रंग नीला हँ। आप मुझे बता सकते हैं कि आप किस तरह से मदद करनी चाहेंगे?", "(जैसे: एक स"]
```

**First_Clause_Accum_ms**

```text
532.4022119998517
```

**frames**

```text
79
```

**switch_ms**

```text
1557.7226650002558
```

## Row 144: 2

**stage**

```text
websocket_real
```

**lang**

```text
bn
```

**reply**

```text
আমি আপনার নমস্কারের নাম **আঈর** এবং পছন্দর নাম **নিও**।
```

**turn_id**

```text
2
```

**User_Audio_s**

```text
4.656
```

**STT_ms**

```text
546.673465999902
```

**LLM_TTFT_ms**

```text
234.99648100005288
```

**TTS_First_Chunk_ms**

```text
1511.7513669997606
```

**Voice_to_Voice_TTFA_ms**

```text
2779.4906439999068
```

**Total_Turn_ms**

```text
3174.2864210000334
```

**Peak_RSS_GiB**

```text
2.6595993041992188
```

**transcript**

```text
নমস্কার আমার নাম আঈর আর আমার প্রয়রম নিও
```

**status**

```text
ok
```

**spoken_chunks**

```text
["আমি আপনার নমস্কারের নাম আঈর এবং পছন্দর নাম", "নিও।"]
```

**First_Clause_Accum_ms**

```text
482.9397680000511
```

**frames**

```text
66
```

**switch_ms**

```text
1625.066987000082
```

