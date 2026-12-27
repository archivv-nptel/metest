# 10-scenario all-model comparison — part 2/2

Source: [verbatim CSV](../../reports/ten-scenario-comparison.csv). Blank source cells omitted. Numbering follows the original recorded row order.

## Row 167: 06-memory-t2

**stage**

```text
llm
```

**id**

```text
06-memory-t2
```

**lang**

```text
en
```

**reference**

```text
What is my name and what is my favorite color?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
110.875
```

**model**

```text
lfm
```

**seconds**

```text
3.7631477209999957
```

**mode**

```text
reference-control
```

**source_lang**

```text
en
```

**user_text**

```text
What is my name and what is my favorite color?
```

**history**

```text
[{"role": "user", "content": "My name is Leena and my favorite color is turquoise. Please remember both for this conversation."}, {"role": "assistant", "content": "Got it, Leena. I'll keep turquoise as your favorite color in mind. How can I help you today?"}]
```

**reply**

```text
Your name is Leena and your favorite color is turquoise. Let me know if you need anything else.
```

**first_text_ms**

```text
1250.8152880000125
```

**timings**

```text
{"cache_n": 129, "prompt_n": 23, "prompt_ms": 1243.542, "prompt_per_token_ms": 54.067043478260864, "prompt_per_second": 18.495555437612882, "predicted_n": 24, "predicted_ms": 2512.007, "predicted_per_token_ms": 109.21769565217392, "predicted_per_second": 9.156025441011908}
```

## Row 168: 07-hindi-t1

**stage**

```text
llm
```

**id**

```text
07-hindi-t1
```

**lang**

```text
hi
```

**reference**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
110.875
```

**model**

```text
lfm
```

**seconds**

```text
9.942544875000067
```

**mode**

```text
actual
```

**source_lang**

```text
hi
```

**user_text**

```text
मेरा नाम आरव है मेरे पास 1ाा आम है अगर मैं तीन आम अपनी बहन को देदूँ तो मेरे पास कितने आम बचेंगे
```

**history**

```text
[]
```

**reply**

```text
आप एक तेज़ और स्वाभाविक वॉइस असिस्टेंट हैं। आपका नाम आरव है और आपका पसंदीदा रंग नीला है।

आपके पास 1 आम है। अगर आप तीन आम अपनी बहन को देते हैं, तो बचे होंगे:

**1 - 3 = -2**

लेकिन आम की
```

**first_text_ms**

```text
3828.694259000031
```

**timings**

```text
{"cache_n": 0, "prompt_n": 126, "prompt_ms": 3797.773, "prompt_per_token_ms": 30.141055555555557, "prompt_per_second": 33.17733840332216, "predicted_n": 96, "predicted_ms": 6113.394, "predicted_per_token_ms": 64.35151578947368, "predicted_per_second": 15.539649497480449}
```

## Row 169: 07-hindi-t1

**stage**

```text
llm
```

**id**

```text
07-hindi-t1
```

**lang**

```text
hi
```

**reference**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
110.875
```

**model**

```text
lfm
```

**seconds**

```text
6.609012436000057
```

**mode**

```text
reference-control
```

**source_lang**

```text
hi
```

**user_text**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**history**

```text
[]
```

**reply**

```text
आप आरव हैं, और आपके पास बारह आम हैं। यदि आप तीन आम अपनी बहन को देते हैं, तो आपके पास बारह घटा तीन बराबर, यानी शेष हैं सात आम। मेरा पसंदीदा रंग नीला है।आपके पास बारह आम हैं। तीन देने पर बच
```

**first_text_ms**

```text
987.0382540000264
```

**timings**

```text
{"cache_n": 65, "prompt_n": 63, "prompt_ms": 966.011, "prompt_per_token_ms": 15.333507936507935, "prompt_per_second": 65.2166486717025, "predicted_n": 96, "predicted_ms": 5622.212, "predicted_per_token_ms": 59.18117894736842, "predicted_per_second": 16.89726392387907}
```

## Row 170: 08-bengali-t1

**stage**

```text
llm
```

**id**

```text
08-bengali-t1
```

**lang**

```text
bn
```

**reference**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
111.5
```

**model**

```text
lfm
```

**seconds**

```text
12.07758389200012
```

**mode**

```text
actual
```

**source_lang**

```text
bn
```

**user_text**

```text
আমার নাম মিরা আমি আস পাচটি বই কি নিছি এবং দূটি বই বন্ধুকে দিয়েছি আমার কাছে এখন কতগুলি বই আছে
```

**history**

```text
[]
```

**reply**

```text
আপনি মিরা। আপনি বলেছেন আপনি পাচটি বই কি নিছি এবং দূটি বই বন্ধুকে দিয়েছেন। তাই আপনার কাছে এখন ৬টি বই আছে।

(এটি একটি সাধারণ গণনা: প্রথমত ৭টি থাকলে, দূটি ব
```

**first_text_ms**

```text
2187.4408829999084
```

**timings**

```text
{"cache_n": 0, "prompt_n": 147, "prompt_ms": 2177.013, "prompt_per_token_ms": 14.80961224489796, "prompt_per_second": 67.52371253639735, "predicted_n": 96, "predicted_ms": 9860.258, "predicted_per_token_ms": 103.7921894736842, "predicted_per_second": 9.634636335073585}
```

## Row 171: 08-bengali-t1

**stage**

```text
llm
```

**id**

```text
08-bengali-t1
```

**lang**

```text
bn
```

**reference**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
111.625
```

**model**

```text
lfm
```

**seconds**

```text
6.4846477379999214
```

**mode**

```text
reference-control
```

**source_lang**

```text
bn
```

**user_text**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**history**

```text
[]
```

**reply**

```text
আপনি মীরা, আপনি পাঁচটি বই কিনেছেন এবং দুটি বই বন্ধুকে দিয়েছেন। তাই আপনার কাছে ৫ - ২ = **৩টি বই** আছে।
```

**first_text_ms**

```text
1487.1850350000386
```

**timings**

```text
{"cache_n": 80, "prompt_n": 68, "prompt_ms": 1472.626, "prompt_per_token_ms": 21.656264705882354, "prompt_per_second": 46.17601481978453, "predicted_n": 61, "predicted_ms": 4993.699, "predicted_per_token_ms": 83.22831666666666, "predicted_per_second": 12.015141481294728}
```

## Row 172: 09-spanish-t1

**stage**

```text
llm
```

**id**

```text
09-spanish-t1
```

**lang**

```text
es
```

**reference**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
112.125
```

**model**

```text
lfm
```

**seconds**

```text
4.177666717999955
```

**mode**

```text
actual
```

**source_lang**

```text
es
```

**user_text**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de 10 años.
```

**history**

```text
[]
```

**reply**

```text
Las nubes son gotas de agua que suben del suelo cuando el aire está caliente y húmedo. Son como nubes de lluvia que no caen porque el viento las empuja lejos.

¿Y tu nombre favorito? ¿Es azul o verde?
```

**first_text_ms**

```text
1367.1701969999503
```

**timings**

```text
{"cache_n": 0, "prompt_n": 81, "prompt_ms": 1351.036, "prompt_per_token_ms": 16.679456790123456, "prompt_per_second": 59.95399086330786, "predicted_n": 59, "predicted_ms": 2802.155, "predicted_per_token_ms": 48.31301724137931, "predicted_per_second": 20.69835537291834}
```

## Row 173: 09-spanish-t1

**stage**

```text
llm
```

**id**

```text
09-spanish-t1
```

**lang**

```text
es
```

**reference**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
112.25
```

**model**

```text
lfm
```

**seconds**

```text
2.5497669489998316
```

**mode**

```text
reference-control
```

**source_lang**

```text
es
```

**user_text**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**history**

```text
[]
```

**reply**

```text
Las nubes son gotas de agua que suben del suelo cuando el aire está caliente y húmedo. Son como nubes de lluvia que no caen porque el viento las empuja lejos.

¿Y tu color favorito? ¿Es azul o otro?
```

**first_text_ms**

```text
552.9290419999597
```

**timings**

```text
{"cache_n": 40, "prompt_n": 40, "prompt_ms": 547.725, "prompt_per_token_ms": 13.693125, "prompt_per_second": 73.02934866949654, "predicted_n": 59, "predicted_ms": 1992.871, "predicted_per_token_ms": 34.35984482758621, "predicted_per_second": 29.10374028223603}
```

## Row 174: 10-french-t1

**stage**

```text
llm
```

**id**

```text
10-french-t1
```

**lang**

```text
fr
```

**reference**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
112.375
```

**model**

```text
lfm
```

**seconds**

```text
3.3239826819999507
```

**mode**

```text
actual
```

**source_lang**

```text
fr
```

**user_text**

```text
Je voudrais réserver une table pour quatre personnes vendredi à 19h. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**history**

```text
[]
```

**reply**

```text
Vendredi à 19h pour quatre personnes. La date est le 25 mars 2026 ? Non, je ne connais pas la date exacte. Veuillez me donner la date précise. Je note votre préférence : prénom [non fourni] et couleur préférée [non fournie].
```

**first_text_ms**

```text
1053.400263000185
```

**timings**

```text
{"cache_n": 0, "prompt_n": 83, "prompt_ms": 1039.625, "prompt_per_token_ms": 12.525602409638553, "prompt_per_second": 79.83647949981965, "predicted_n": 62, "predicted_ms": 2270.624, "predicted_per_token_ms": 37.22334426229508, "predicted_per_second": 26.864861817720595}
```

## Row 175: 10-french-t1

**stage**

```text
llm
```

**id**

```text
10-french-t1
```

**lang**

```text
fr
```

**reference**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
112.375
```

**model**

```text
lfm
```

**seconds**

```text
2.864449356000023
```

**mode**

```text
reference-control
```

**source_lang**

```text
fr
```

**user_text**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**history**

```text
[]
```

**reply**

```text
Votre demande est notée pour vendredi à 19h pour quatre personnes. La date exacte n'a pas été précisée, mais je vous confirme les détails demandés.
```

**first_text_ms**

```text
754.1577910001251
```

**timings**

```text
{"cache_n": 37, "prompt_n": 47, "prompt_ms": 745.42, "prompt_per_token_ms": 15.86, "prompt_per_second": 63.051702395964696, "predicted_n": 38, "predicted_ms": 2109.286, "predicted_per_token_ms": 57.00772972972973, "predicted_per_second": 17.54148086129619}
```

## Row 176: 01-support-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-01-support-t1-direct-hin.wav](../../benchmarks/ten-scenario/audio/translation-s2st-01-support-t1-direct-hin.wav) (6.760s)
- [benchmarks/ten-scenario/audio/input-01-support-t1.wav](../../benchmarks/ten-scenario/audio/input-01-support-t1.wav) (6.160s)

**stage**

```text
translation
```

**id**

```text
01-support-t1
```

**reference**

```text
My wireless headphones connect to my laptop but there is no sound. Give me three simple troubleshooting steps.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-01-support-t1-direct-hin.wav
```

**audio_seconds**

```text
6.76
```

**sample_rate**

```text
16000
```

**rms**

```text
0.12002958357334137
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4300.6640625
```

**seconds**

```text
21.625802671999963
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-01-support-t1.wav
```

**translation_text**

```text
मेरे वायरलेस हेडफ़ोन मेरे लैपटॉप से जुड़ते हैं, लेकिन कोई ध्वनि नहीं है। मुझे तीन सरल समस्या निवारक कदम दें।
```

**eos**

```text
True
```

## Row 177: 02-precision-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-02-precision-t1-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-02-precision-t1-direct-ben.wav) (5.700s)
- [benchmarks/ten-scenario/audio/input-02-precision-t1.wav](../../benchmarks/ten-scenario/audio/input-02-precision-t1.wav) (7.920s)

**stage**

```text
translation
```

**id**

```text
02-precision-t1
```

**reference**

```text
The tolerance is zero point zero zero three millimeters, not zero point zero three millimeters. Which value is smaller, and by what factor?
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-02-precision-t1-direct-ben.wav
```

**audio_seconds**

```text
5.7
```

**sample_rate**

```text
16000
```

**rms**

```text
0.09614129364490509
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4338.13671875
```

**seconds**

```text
20.624399449000066
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-02-precision-t1.wav
```

**translation_text**

```text
টলারেন্স ০.০.০৩ মিলিমিটার, ০.০৩ মিলিমিটার নয়। কোন ভ্যালুটা ছোট, আর কোন ফ্যাক্টর?
```

**eos**

```text
True
```

## Row 178: 03-horror-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-03-horror-t1-direct-hin.wav](../../benchmarks/ten-scenario/audio/translation-s2st-03-horror-t1-direct-hin.wav) (10.620s)
- [benchmarks/ten-scenario/audio/input-03-horror-t1.wav](../../benchmarks/ten-scenario/audio/input-03-horror-t1.wav) (9.440s)

**stage**

```text
translation
```

**id**

```text
03-horror-t1
```

**reference**

```text
At midnight, Mara heard three knocks inside the sealed library. Then a voice whispered her name. Continue this fictional horror story in two suspenseful sentences.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-03-horror-t1-direct-hin.wav
```

**audio_seconds**

```text
10.62
```

**sample_rate**

```text
16000
```

**rms**

```text
0.11849480867385864
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4424.89453125
```

**seconds**

```text
47.47121150199996
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-03-horror-t1.wav
```

**translation_text**

```text
मध्यरात्रि को मारा ने सील की गई लाइब्रेरी के अंदर तीन दस्तक सुनी फिर एक आवाज ने उसका नाम फुसफुसाया इस काल्पनिक हॉरर कहानी को दो सस्पेंसफुल वाक्यों में जारी रखें
```

**eos**

```text
True
```

## Row 179: 04-reasoning-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-04-reasoning-t1-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-04-reasoning-t1-direct-ben.wav) (7.460s)
- [benchmarks/ten-scenario/audio/input-04-reasoning-t1.wav](../../benchmarks/ten-scenario/audio/input-04-reasoning-t1.wav) (7.680s)

**stage**

```text
translation
```

**id**

```text
04-reasoning-t1
```

**reference**

```text
A rectangle is fourteen meters long and four meters wide. A quarter of its area is painted blue. How many square meters are blue?
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-04-reasoning-t1-direct-ben.wav
```

**audio_seconds**

```text
7.46
```

**sample_rate**

```text
16000
```

**rms**

```text
0.08721253275871277
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4463.94921875
```

**seconds**

```text
30.885252578999825
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-04-reasoning-t1.wav
```

**translation_text**

```text
একটি আয়তক্ষেত্রের দৈর্ঘ্য ১৪ মিটার এবং প্রস্থ ৪ মিটার। এর এক চতুর্থাংশ এলাকা নীল রঙের। কত বর্গ মিটার নীল?
```

**eos**

```text
True
```

## Row 180: 05-noisy-call-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-05-noisy-call-t1-direct-hin.wav](../../benchmarks/ten-scenario/audio/translation-s2st-05-noisy-call-t1-direct-hin.wav) (7.580s)
- [benchmarks/ten-scenario/audio/input-05-noisy-call-t1.wav](../../benchmarks/ten-scenario/audio/input-05-noisy-call-t1.wav) (6.960s)

**stage**

```text
translation
```

**id**

```text
05-noisy-call-t1
```

**reference**

```text
Please change my fictional booking from Tuesday at nine fifteen to Thursday at eleven forty. Repeat the new day and time only.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-05-noisy-call-t1-direct-hin.wav
```

**audio_seconds**

```text
7.58
```

**sample_rate**

```text
16000
```

**rms**

```text
0.11587828397750854
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4489.2421875
```

**seconds**

```text
12.943171287000041
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-05-noisy-call-t1.wav
```

**translation_text**

```text
कृपया मेरी काल्पनिक बुकिंग को मंगलवार को 9:15 से गुरुवार को 11:40 तक बदल दें। केवल नए दिन और समय को दोहराएं।
```

**eos**

```text
True
```

## Row 181: 06-memory-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-06-memory-t1-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-06-memory-t1-direct-ben.wav) (6.100s)
- [benchmarks/ten-scenario/audio/input-06-memory-t1.wav](../../benchmarks/ten-scenario/audio/input-06-memory-t1.wav) (5.120s)

**stage**

```text
translation
```

**id**

```text
06-memory-t1
```

**reference**

```text
My name is Leena and my favorite color is turquoise. Please remember both for this conversation.
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-06-memory-t1-direct-ben.wav
```

**audio_seconds**

```text
6.1
```

**sample_rate**

```text
16000
```

**rms**

```text
0.10201682150363922
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4514.46875
```

**seconds**

```text
16.836183898999934
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-06-memory-t1.wav
```

**translation_text**

```text
আমার নাম লিনা এবং আমার প্রিয় রঙ হল তুর্কিজ, দয়া করে এই কথোপকথনের জন্য উভয়ই মনে রাখবেন।
```

**eos**

```text
True
```

## Row 182: 06-memory-t2

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-06-memory-t2-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-06-memory-t2-direct-ben.wav) (2.560s)
- [benchmarks/ten-scenario/audio/input-06-memory-t2.wav](../../benchmarks/ten-scenario/audio/input-06-memory-t2.wav) (2.720s)

**stage**

```text
translation
```

**id**

```text
06-memory-t2
```

**reference**

```text
What is my name and what is my favorite color?
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-06-memory-t2-direct-ben.wav
```

**audio_seconds**

```text
2.56
```

**sample_rate**

```text
16000
```

**rms**

```text
0.0966101735830307
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4531.515625
```

**seconds**

```text
7.8662350380000134
```

**kind**

```text
s2st
```

**source**

```text
eng
```

**source_audio**

```text
input-06-memory-t2.wav
```

**translation_text**

```text
আমার নাম কি এবং আমার প্রিয় রঙ কি?
```

**eos**

```text
True
```

## Row 183: 07-hindi-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-07-hindi-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-07-hindi-t1-direct-eng.wav) (6.600s)
- [benchmarks/ten-scenario/audio/input-07-hindi-t1.wav](../../benchmarks/ten-scenario/audio/input-07-hindi-t1.wav) (7.680s)

**stage**

```text
translation
```

**id**

```text
07-hindi-t1
```

**reference**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**target**

```text
eng
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-07-hindi-t1-direct-eng.wav
```

**audio_seconds**

```text
6.6
```

**sample_rate**

```text
16000
```

**rms**

```text
0.08347431570291519
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4569.640625
```

**seconds**

```text
27.657109094000134
```

**kind**

```text
s2st
```

**source**

```text
hin
```

**source_audio**

```text
input-07-hindi-t1.wav
```

**translation_text**

```text
My name is Arav. I have 12 mangoes. If I give 3 mangoes to my sister, how many mangoes will I have left?
```

**eos**

```text
True
```

## Row 184: 08-bengali-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-08-bengali-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-08-bengali-t1-direct-eng.wav) (5.240s)
- [benchmarks/ten-scenario/audio/input-08-bengali-t1.wav](../../benchmarks/ten-scenario/audio/input-08-bengali-t1.wav) (10.320s)

**stage**

```text
translation
```

**id**

```text
08-bengali-t1
```

**reference**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**target**

```text
eng
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-08-bengali-t1-direct-eng.wav
```

**audio_seconds**

```text
5.24
```

**sample_rate**

```text
16000
```

**rms**

```text
0.09340139478445053
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4627.84765625
```

**seconds**

```text
35.358653401999845
```

**kind**

```text
s2st
```

**source**

```text
ben
```

**source_audio**

```text
input-08-bengali-t1.wav
```

**translation_text**

```text
My name is Meera, I bought five books today and gave two to my friend. How many books do I have now?
```

**eos**

```text
True
```

## Row 185: 09-spanish-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-09-spanish-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-09-spanish-t1-direct-eng.wav) (5.000s)
- [benchmarks/ten-scenario/audio/input-09-spanish-t1.wav](../../benchmarks/ten-scenario/audio/input-09-spanish-t1.wav) (8.128s)

**stage**

```text
translation
```

**id**

```text
09-spanish-t1
```

**reference**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**target**

```text
eng
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-09-spanish-t1-direct-eng.wav
```

**audio_seconds**

```text
5.0
```

**sample_rate**

```text
16000
```

**rms**

```text
0.0851808711886406
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4627.84765625
```

**seconds**

```text
24.06413838399999
```

**kind**

```text
s2st
```

**source**

```text
spa
```

**source_audio**

```text
input-09-spanish-t1.wav
```

**translation_text**

```text
I need to explain why clouds form. Explain it in two simple sentences for a ten-year-old.
```

**eos**

```text
True
```

## Row 186: 10-french-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-10-french-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-10-french-t1-direct-eng.wav) (7.520s)
- [benchmarks/ten-scenario/audio/input-10-french-t1.wav](../../benchmarks/ten-scenario/audio/input-10-french-t1.wav) (9.744s)

**stage**

```text
translation
```

**id**

```text
10-french-t1
```

**reference**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**target**

```text
eng
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-10-french-t1-direct-eng.wav
```

**audio_seconds**

```text
7.52
```

**sample_rate**

```text
16000
```

**rms**

```text
0.08630775660276413
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4642.2734375
```

**seconds**

```text
30.323627203000115
```

**kind**

```text
s2st
```

**source**

```text
fra
```

**source_audio**

```text
input-10-french-t1.wav
```

**translation_text**

```text
I'd like to reserve a table for four people Friday at nine o'clock repeat the date the time and the number of people without inventing a confirmation
```

**eos**

```text
True
```

## Row 187: 01-support-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-01-support-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-reply-01-support-t1-lfm-hin.wav) (19.620s)

**stage**

```text
translation
```

**id**

```text
01-support-t1
```

**reference**

```text
Check that the headphone jack on the laptop is plugged in and try a different pair of headphones. Ensure your computer's audio device is set correctly in Sound Settings or Device Manager. Restart both devices to refresh connections.

Three quick checks should fix most silent wireless issues.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-reply-01-support-t1-lfm-hin.wav
```

**audio_seconds**

```text
19.62
```

**sample_rate**

```text
16000
```

**rms**

```text
0.11720865219831467
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4203.078125
```

**model**

```text
lfm
```

**seconds**

```text
24.248288285999934
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
लैपटॉप पर हेडफ़ोन जैक प्लग इन है कि जाँच करें और हेडफ़ोन की एक अलग जोड़ी की कोशिश करें. सुनिश्चित करें कि आपके कंप्यूटर के ऑडियो डिवाइस ध्वनि सेटिंग्स या डिवाइस प्रबंधक में सही ढंग से सेट किया गया है. कनेक्शन को ताज़ा करने के लिए दोनों उपकरणों को पुनः आरंभ करें. तीन त्वरित जांचों को अधिकांश चुप वायरलेस मुद्दों को ठीक करना चाहिए।
```

**eos**

```text
True
```

## Row 188: 02-precision-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-02-precision-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-02-precision-t1-lfm-ben.wav) (4.500s)

**stage**

```text
translation
```

**id**

```text
02-precision-t1
```

**reference**

```text
Tolerance 0.003 is smaller than 0.03; it is one‑tenth (factor 10) of 0.03.

Which value do you need to compare or use in a calculation?
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-reply-02-precision-t1-lfm-ben.wav
```

**audio_seconds**

```text
4.5
```

**sample_rate**

```text
16000
```

**rms**

```text
0.08143200725317001
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4203.078125
```

**model**

```text
lfm
```

**seconds**

```text
8.23042415000009
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
টলারেন্স 0.003 = 0.03 এর দশমাংশ (ফ্যাক্টর 10) ।
```

**eos**

```text
True
```

## Row 189: 03-horror-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-03-horror-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-reply-03-horror-t1-lfm-hin.wav) (10.880s)

**stage**

```text
translation
```

**id**

```text
03-horror-t1
```

**reference**

```text
Midnight's silence shattered when three unseen hands pounded the ancient oak doors of the sealed library, and a cold whisper named "Mara" slithered from the shadows. The walls began to bleed ink as the whispers grew louder, promising her own demise.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-reply-03-horror-t1-lfm-hin.wav
```

**audio_seconds**

```text
10.88
```

**sample_rate**

```text
16000
```

**rms**

```text
0.11169728636741638
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4203.078125
```

**model**

```text
lfm
```

**seconds**

```text
21.080509567999798
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
मध्यरात्रि की खामोशी तब टूट गई जब तीन अदृश्य हाथों ने सीलबंद पुस्तकालय के प्राचीन ओक के दरवाजे पर दस्तक दी, और छाया से "मारा" नाम की एक ठंडी फुसफुसाहट उछल पड़ी।
```

**eos**

```text
True
```

## Row 190: 04-reasoning-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-04-reasoning-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-04-reasoning-t1-lfm-ben.wav) (5.420s)

**stage**

```text
translation
```

**id**

```text
04-reasoning-t1
```

**reference**

```text
The area of the rectangle is 56 square meters; a quarter of that is 14 square meters.

Blue area: 14 m².
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-reply-04-reasoning-t1-lfm-ben.wav
```

**audio_seconds**

```text
5.42
```

**sample_rate**

```text
16000
```

**rms**

```text
0.10395319014787674
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4203.078125
```

**model**

```text
lfm
```

**seconds**

```text
5.7532600219999495
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
এই আয়তক্ষেত্রের আয়তন ৫৬ বর্গ মিটার, যার এক চতুর্থাংশ ১৪ বর্গ মিটার।
```

**eos**

```text
True
```

## Row 191: 05-noisy-call-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-05-noisy-call-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-reply-05-noisy-call-t1-lfm-hin.wav) (5.500s)

**stage**

```text
translation
```

**id**

```text
05-noisy-call-t1
```

**reference**

```text
Your booking is now on Thursday at 11:40. The new day and time are Thursday and 11:40.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-reply-05-noisy-call-t1-lfm-hin.wav
```

**audio_seconds**

```text
5.5
```

**sample_rate**

```text
16000
```

**rms**

```text
0.11459191888570786
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4203.078125
```

**model**

```text
lfm
```

**seconds**

```text
13.64565892099995
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
आपकी बुकिंग अब गुरुवार को 11:40 पर है। नया दिन और समय गुरुवार और 11:40 है।
```

**eos**

```text
True
```

## Row 192: 06-memory-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-06-memory-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-06-memory-t1-lfm-ben.wav) (6.160s)

**stage**

```text
translation
```

**id**

```text
06-memory-t1
```

**reference**

```text
Got it, Lena. Turquoise noted as your favorite color. I'll keep that in mind. What would you like to talk about next?
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-reply-06-memory-t1-lfm-ben.wav
```

**audio_seconds**

```text
6.16
```

**sample_rate**

```text
16000
```

**rms**

```text
0.09124254435300827
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4225.6875
```

**model**

```text
lfm
```

**seconds**

```text
10.473408038999878
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
"""আমি জানি, লেনা, তোমার প্রিয় রঙ হল তুর্কিজ, আমি এটা মনে রাখবো, এখন তুমি কি নিয়ে কথা বলতে চাও?"
```

**eos**

```text
True
```

## Row 193: 06-memory-t2

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-06-memory-t2-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-06-memory-t2-lfm-ben.wav) (5.680s)

**stage**

```text
translation
```

**id**

```text
06-memory-t2
```

**reference**

```text
Your name is Lena and your favorite color is turquoise. Let me know how I can help.
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-reply-06-memory-t2-lfm-ben.wav
```

**audio_seconds**

```text
5.68
```

**sample_rate**

```text
16000
```

**rms**

```text
0.10198692232370377
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4236.6875
```

**model**

```text
lfm
```

**seconds**

```text
11.861265417999903
```

**kind**

```text
reply
```

**source**

```text
eng
```

**translation_text**

```text
তোমার নাম লেনা এবং তোমার প্রিয় রঙ হল তুর্কিজ। আমাকে জানাও আমি কিভাবে সাহায্য করতে পারি।
```

**eos**

```text
True
```

## Row 194: 07-hindi-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-07-hindi-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-07-hindi-t1-lfm-hin.wav) (5.900s)

**stage**

```text
translation
```

**id**

```text
07-hindi-t1
```

**reference**

```text
Arav has 9 mangoes left after giving 3 to your sister.You will have 9 mangoes remaining.
```

**target**

```text
hin
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-07-hindi-t1-lfm-hin.wav
```

**audio_seconds**

```text
5.9
```

**sample_rate**

```text
16000
```

**rms**

```text
0.12128204852342606
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4261.0625
```

**model**

```text
lfm
```

**seconds**

```text
8.117964354999913
```

**kind**

```text
relay-reply
```

**source**

```text
eng
```

**translation_text**

```text
अरव के पास आपकी बहन को 3 देने के बाद 9 आम बचे हैं। आपके पास 9 आम बचे होंगे।
```

**eos**

```text
True
```

## Row 195: 08-bengali-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-08-bengali-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-08-bengali-t1-lfm-ben.wav) (10.660s)

**stage**

```text
translation
```

**id**

```text
08-bengali-t1
```

**reference**

```text
Meera has three books left after giving away two of the five she bought.

You started with five, subtracted two for your friend, so you keep three.
```

**target**

```text
ben
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-08-bengali-t1-lfm-ben.wav
```

**audio_seconds**

```text
10.66
```

**sample_rate**

```text
16000
```

**rms**

```text
0.09794367849826813
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4328.44140625
```

**model**

```text
lfm
```

**seconds**

```text
10.807979322999927
```

**kind**

```text
relay-reply
```

**source**

```text
eng
```

**translation_text**

```text
মিরা যে পাঁচটি বই কিনেছিল তার মধ্যে দু'টি দিয়ে দেওয়ার পর তার কাছে তিনটি বই বাকি আছে। আপনি পাঁচটি দিয়ে শুরু করেছিলেন, আপনার বন্ধুর জন্য দুটি কেটে ফেলেছেন, তাই আপনি তিনটি রেখেছেন।
```

**eos**

```text
True
```

## Row 196: 09-spanish-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-09-spanish-t1-lfm-spa.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-09-spanish-t1-lfm-spa.wav) (6.840s)

**stage**

```text
translation
```

**id**

```text
09-spanish-t1
```

**reference**

```text
Clouds form when warm air rises and cools high up, turning into tiny water droplets that stick together. This makes fluffy clouds drift across the sky.
```

**target**

```text
spa
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-09-spanish-t1-lfm-spa.wav
```

**audio_seconds**

```text
6.84
```

**sample_rate**

```text
16000
```

**rms**

```text
0.1171945184469223
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4337.92578125
```

**model**

```text
lfm
```

**seconds**

```text
9.534191767000038
```

**kind**

```text
relay-reply
```

**source**

```text
eng
```

**translation_text**

```text
Las nubes se forman cuando el aire cálido se eleva y se enfría en lo alto, convirtiéndose en pequeñas gotas de agua que se pegan entre sí.
```

**eos**

```text
True
```

## Row 197: 10-french-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-10-french-t1-lfm-fra.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-10-french-t1-lfm-fra.wav) (7.340s)

**stage**

```text
translation
```

**id**

```text
10-french-t1
```

**reference**

```text
Sure thing. I can note a reservation for four on Friday at 9:00 PM, but I don’t have access to your calendar or restaurant system to confirm it. Let me know if you want me to draft a message or reminder instead.
```

**target**

```text
fra
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-10-french-t1-lfm-fra.wav
```

**audio_seconds**

```text
7.34
```

**sample_rate**

```text
16000
```

**rms**

```text
0.10014015436172485
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
4356.37890625
```

**model**

```text
lfm
```

**seconds**

```text
11.836847766999881
```

**kind**

```text
relay-reply
```

**source**

```text
eng
```

**translation_text**

```text
Je peux noter une réservation pour quatre personnes le vendredi à 21h, mais je n'ai pas accès à votre calendrier ou au système de restaurant pour le confirmer.
```

**eos**

```text
True
```

## Row 198: 07-hindi-t1

**stage**

```text
relay-llm
```

**id**

```text
07-hindi-t1
```

**lang**

```text
en
```

**reference**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
108.4140625
```

**model**

```text
mythos
```

**seconds**

```text
2.974430884999947
```

**mode**

```text
relay
```

**source_lang**

```text
hi
```

**user_text**

```text
My name is Arav. I have 12 mangoes. If I give 3 mangoes to my sister, how many mangoes will I have left?
```

**history**

```text
[]
```

**reply**

```text
You have 9 mangoes left after giving 3 to your sister.
```

**first_text_ms**

```text
1267.1036609999646
```

**timings**

```text
{"cache_n": 0, "prompt_n": 114, "prompt_ms": 1190.09, "prompt_per_token_ms": 10.43938596491228, "prompt_per_second": 95.79107462460823, "predicted_n": 16, "predicted_ms": 1693.734, "predicted_per_token_ms": 112.9156, "predicted_per_second": 8.856172220667473}
```

## Row 199: 08-bengali-t1

**stage**

```text
relay-llm
```

**id**

```text
08-bengali-t1
```

**lang**

```text
en
```

**reference**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.1640625
```

**model**

```text
mythos
```

**seconds**

```text
1.1422936649998974
```

**mode**

```text
relay
```

**source_lang**

```text
bn
```

**user_text**

```text
My name is Meera, I bought five books today and gave two to my friend. How many books do I have now?
```

**history**

```text
[]
```

**reply**

```text
You have 3 books now.
```

**first_text_ms**

```text
714.5177340000828
```

**timings**

```text
{"cache_n": 68, "prompt_n": 38, "prompt_ms": 700.274, "prompt_per_token_ms": 18.428263157894737, "prompt_per_second": 54.26447362032576, "predicted_n": 8, "predicted_ms": 424.722, "predicted_per_token_ms": 60.674571428571426, "predicted_per_second": 16.481368989597904}
```

## Row 200: 09-spanish-t1

**stage**

```text
relay-llm
```

**id**

```text
09-spanish-t1
```

**lang**

```text
en
```

**reference**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.7890625
```

**model**

```text
mythos
```

**seconds**

```text
2.401793135999924
```

**mode**

```text
relay
```

**source_lang**

```text
es
```

**user_text**

```text
I need to explain why clouds form. Explain it in two simple sentences for a ten-year-old.
```

**history**

```text
[]
```

**reply**

```text
Clouds form when warm air rises and gets cool, making it heavier and heavier.
```

**first_text_ms**

```text
1096.984003999978
```

**timings**

```text
{"cache_n": 68, "prompt_n": 32, "prompt_ms": 1090.219, "prompt_per_token_ms": 34.06934375, "prompt_per_second": 29.35190085661688, "predicted_n": 18, "predicted_ms": 1303.897, "predicted_per_token_ms": 76.69982352941176, "predicted_per_second": 13.037839645309408}
```

## Row 201: 10-french-t1

**stage**

```text
relay-llm
```

**id**

```text
10-french-t1
```

**lang**

```text
en
```

**reference**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.7890625
```

**model**

```text
mythos
```

**seconds**

```text
3.74257213199985
```

**mode**

```text
relay
```

**source_lang**

```text
fr
```

**user_text**

```text
I'd like to reserve a table for four people Friday at nine o'clock repeat the date the time and the number of people without inventing a confirmation
```

**history**

```text
[]
```

**reply**

```text
I can't confirm a reservation for Friday at 9:00 PM for four people. Please check your calendar first.
```

**first_text_ms**

```text
2489.4226450001042
```

**timings**

```text
{"cache_n": 68, "prompt_n": 42, "prompt_ms": 2477.921, "prompt_per_token_ms": 58.99811904761904, "prompt_per_second": 16.949692907885282, "predicted_n": 26, "predicted_ms": 1251.186, "predicted_per_token_ms": 50.047439999999995, "predicted_per_second": 19.981041987362392}
```

## Row 202: 07-hindi-t1

**stage**

```text
relay-llm
```

**id**

```text
07-hindi-t1
```

**lang**

```text
en
```

**reference**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
108.51171875
```

**model**

```text
base
```

**seconds**

```text
2.0430895559998135
```

**mode**

```text
relay
```

**source_lang**

```text
hi
```

**user_text**

```text
My name is Arav. I have 12 mangoes. If I give 3 mangoes to my sister, how many mangoes will I have left?
```

**history**

```text
[]
```

**reply**

```text
You have 9 mangoes left after giving 3 to your sister.
```

**first_text_ms**

```text
1479.6757819999584
```

**timings**

```text
{"cache_n": 0, "prompt_n": 114, "prompt_ms": 1460.733, "prompt_per_token_ms": 12.813447368421052, "prompt_per_second": 78.04300991351602, "predicted_n": 16, "predicted_ms": 569.29, "predicted_per_token_ms": 37.952666666666666, "predicted_per_second": 26.348609671696323}
```

## Row 203: 08-bengali-t1

**stage**

```text
relay-llm
```

**id**

```text
08-bengali-t1
```

**lang**

```text
en
```

**reference**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.13671875
```

**model**

```text
base
```

**seconds**

```text
0.7415079849999984
```

**mode**

```text
relay
```

**source_lang**

```text
bn
```

**user_text**

```text
My name is Meera, I bought five books today and gave two to my friend. How many books do I have now?
```

**history**

```text
[]
```

**reply**

```text
You have 3 books now.
```

**first_text_ms**

```text
497.4704879998626
```

**timings**

```text
{"cache_n": 68, "prompt_n": 38, "prompt_ms": 486.642, "prompt_per_token_ms": 12.806368421052632, "prompt_per_second": 78.0861495719646, "predicted_n": 8, "predicted_ms": 243.176, "predicted_per_token_ms": 34.73942857142857, "predicted_per_second": 28.785735434417873}
```

## Row 204: 09-spanish-t1

**stage**

```text
relay-llm
```

**id**

```text
09-spanish-t1
```

**lang**

```text
en
```

**reference**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.13671875
```

**model**

```text
base
```

**seconds**

```text
0.9262684089999311
```

**mode**

```text
relay
```

**source_lang**

```text
es
```

**user_text**

```text
I need to explain why clouds form. Explain it in two simple sentences for a ten-year-old.
```

**history**

```text
[]
```

**reply**

```text
Clouds are made of tiny water droplets that gather together when warm, humid air hits the ground.
```

**first_text_ms**

```text
276.7367530000229
```

**timings**

```text
{"cache_n": 68, "prompt_n": 32, "prompt_ms": 272.991, "prompt_per_token_ms": 8.53096875, "prompt_per_second": 117.21998161111539, "predicted_n": 22, "predicted_ms": 648.676, "predicted_per_token_ms": 30.889333333333337, "predicted_per_second": 32.37363491172789}
```

## Row 205: 10-french-t1

**stage**

```text
relay-llm
```

**id**

```text
10-french-t1
```

**lang**

```text
en
```

**reference**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.13671875
```

**model**

```text
base
```

**seconds**

```text
3.019484440999804
```

**mode**

```text
relay
```

**source_lang**

```text
fr
```

**user_text**

```text
I'd like to reserve a table for four people Friday at nine o'clock repeat the date the time and the number of people without inventing a confirmation
```

**history**

```text
[]
```

**reply**

```text
I can't confirm a reservation for Friday at 9 PM for four people. Please check your calendar first.
```

**first_text_ms**

```text
488.3284799998364
```

**timings**

```text
{"cache_n": 68, "prompt_n": 42, "prompt_ms": 484.18, "prompt_per_token_ms": 11.528095238095238, "prompt_per_second": 86.74459911603124, "predicted_n": 23, "predicted_ms": 2518.339, "predicted_per_token_ms": 114.46995454545454, "predicted_per_second": 8.735916808658406}
```

## Row 206: 07-hindi-t1

**stage**

```text
relay-llm
```

**id**

```text
07-hindi-t1
```

**lang**

```text
en
```

**reference**

```text
मेरा नाम आरव है। मेरे पास बारह आम हैं। अगर मैं तीन आम अपनी बहन को दे दूँ, तो मेरे पास कितने आम बचेंगे?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
108.2890625
```

**model**

```text
lfm
```

**seconds**

```text
7.746431640999845
```

**mode**

```text
relay
```

**source_lang**

```text
hi
```

**user_text**

```text
My name is Arav. I have 12 mangoes. If I give 3 mangoes to my sister, how many mangoes will I have left?
```

**history**

```text
[]
```

**reply**

```text
Arav has 9 mangoes left after giving 3 to your sister.You will have 9 mangoes remaining.
```

**first_text_ms**

```text
4228.430405999916
```

**timings**

```text
{"cache_n": 0, "prompt_n": 114, "prompt_ms": 4220.01, "prompt_per_token_ms": 37.01763157894737, "prompt_per_second": 27.014153994895747, "predicted_n": 27, "predicted_ms": 3517.525, "predicted_per_token_ms": 135.28942307692307, "predicted_per_second": 7.391560827570522}
```

## Row 207: 08-bengali-t1

**stage**

```text
relay-llm
```

**id**

```text
08-bengali-t1
```

**lang**

```text
en
```

**reference**

```text
আমার নাম মীরা। আমি আজ পাঁচটি বই কিনেছি এবং দুটি বই বন্ধুকে দিয়েছি। আমার কাছে এখন কতগুলি বই আছে?
```

**status**

```text
ok
```

**peak_rss_mib**

```text
108.2890625
```

**model**

```text
lfm
```

**seconds**

```text
7.602688902999944
```

**mode**

```text
relay
```

**source_lang**

```text
bn
```

**user_text**

```text
My name is Meera, I bought five books today and gave two to my friend. How many books do I have now?
```

**history**

```text
[]
```

**reply**

```text
Meera has three books left after giving away two of the five she bought.

You started with five, subtracted two for your friend, so you keep three.
```

**first_text_ms**

```text
1184.2866619999768
```

**timings**

```text
{"cache_n": 71, "prompt_n": 36, "prompt_ms": 1179.898, "prompt_per_token_ms": 32.77494444444444, "prompt_per_second": 30.511111977476023, "predicted_n": 33, "predicted_ms": 6419.009, "predicted_per_token_ms": 200.59403125, "predicted_per_second": 4.9851931972676775}
```

## Row 208: 09-spanish-t1

**stage**

```text
relay-llm
```

**id**

```text
09-spanish-t1
```

**lang**

```text
en
```

**reference**

```text
Necesito explicar por qué se forman las nubes. Explícalo en dos frases sencillas para un niño de diez años.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
108.9140625
```

**model**

```text
lfm
```

**seconds**

```text
3.8208269099998233
```

**mode**

```text
relay
```

**source_lang**

```text
es
```

**user_text**

```text
I need to explain why clouds form. Explain it in two simple sentences for a ten-year-old.
```

**history**

```text
[]
```

**reply**

```text
Clouds form when warm air rises and cools high up, turning into tiny water droplets that stick together. This makes fluffy clouds drift across the sky.
```

**first_text_ms**

```text
1507.8579099999843
```

**timings**

```text
{"cache_n": 71, "prompt_n": 30, "prompt_ms": 1503.244, "prompt_per_token_ms": 50.10813333333333, "prompt_per_second": 19.95684000734412, "predicted_n": 33, "predicted_ms": 2313.35, "predicted_per_token_ms": 72.2921875, "predicted_per_second": 13.832753366330214}
```

## Row 209: 10-french-t1

**stage**

```text
relay-llm
```

**id**

```text
10-french-t1
```

**lang**

```text
en
```

**reference**

```text
Je voudrais réserver une table pour quatre personnes vendredi à dix-neuf heures. Répétez la date, l'heure et le nombre de personnes sans inventer une confirmation.
```

**status**

```text
ok
```

**peak_rss_mib**

```text
109.5390625
```

**model**

```text
lfm
```

**seconds**

```text
5.08024327399994
```

**mode**

```text
relay
```

**source_lang**

```text
fr
```

**user_text**

```text
I'd like to reserve a table for four people Friday at nine o'clock repeat the date the time and the number of people without inventing a confirmation
```

**history**

```text
[]
```

**reply**

```text
Sure thing. I can note a reservation for four on Friday at 9:00 PM, but I don’t have access to your calendar or restaurant system to confirm it. Let me know if you want me to draft a message or reminder instead.
```

**first_text_ms**

```text
1052.2024150000107
```

**timings**

```text
{"cache_n": 71, "prompt_n": 40, "prompt_ms": 1043.414, "prompt_per_token_ms": 26.08535, "prompt_per_second": 38.33569417316617, "predicted_n": 51, "predicted_ms": 4029.953, "predicted_per_token_ms": 80.59906, "predicted_per_second": 12.407092588921012}
```

## Row 210: 01-support-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-01-support-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-01-support-t1-mythos-actual.wav) (18.080s)

**stage**

```text
reply-tts
```

**id**

```text
01-support-t1-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
1. Check if the laptop's audio output is actually turned on.
2. Ensure the headphones are plugged into the correct jack on the laptop.
3. Try turning off the laptop's volume and then back on.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-01-support-t1-mythos-actual.wav
```

**audio_seconds**

```text
18.08
```

**sample_rate**

```text
24000
```

**rms**

```text
0.05734050273895264
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
1. Check if the laptop's audio output is actually turned on. 2. Ensure the headphones are plugged into the correct jack on the laptop. 3. Try turning off the laptop's volume and then back on.
```

**seconds**

```text
10.849342291000085
```

**first_pcm_seconds**

```text
0.8471232940000846
```

## Row 211: 02-precision-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-mythos-actual.wav) (4.800s)

**stage**

```text
reply-tts
```

**id**

```text
02-precision-t1-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
The value 0.003 is smaller than 0.03 by a factor of 10.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-02-precision-t1-mythos-actual.wav
```

**audio_seconds**

```text
4.8
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07514672726392746
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
The value 0.003 is smaller than 0.03 by a factor of 10.
```

**seconds**

```text
2.750248233999855
```

**first_pcm_seconds**

```text
0.2957704189998367
```

## Row 212: 03-horror-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-03-horror-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-03-horror-t1-mythos-actual.wav) (6.960s)

**stage**

```text
reply-tts
```

**id**

```text
03-horror-t1-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
The library door creaks open, and Mara hears a whisper of her name. The silence breaks as the voice whispers, "I am Mara."
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-03-horror-t1-mythos-actual.wav
```

**audio_seconds**

```text
6.96
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07651138305664062
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
The library door creaks open, and Mara hears a whisper of her name. The silence breaks as the voice whispers, "I am Mara."
```

**seconds**

```text
2.745558306000021
```

**first_pcm_seconds**

```text
0.21576524800002517
```

## Row 213: 04-reasoning-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-04-reasoning-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-04-reasoning-t1-mythos-actual.wav) (8.960s)

**stage**

```text
reply-tts
```

**id**

```text
04-reasoning-t1-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
The rectangle is 14 by 4, so its area is 56 square meters. Since a quarter is painted blue, the area is 14 square meters.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-04-reasoning-t1-mythos-actual.wav
```

**audio_seconds**

```text
8.96
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07075116038322449
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
The rectangle is 14 by 4, so its area is 56 square meters. Since a quarter is painted blue, the area is 14 square meters.
```

**seconds**

```text
4.770638683000016
```

**first_pcm_seconds**

```text
0.07822258500004864
```

## Row 214: 05-noisy-call-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-mythos-actual.wav) (3.920s)

**stage**

```text
reply-tts
```

**id**

```text
05-noisy-call-t1-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
I cannot change your booking. Please confirm your new date and time.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-05-noisy-call-t1-mythos-actual.wav
```

**audio_seconds**

```text
3.92
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06764698028564453
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
I cannot change your booking. Please confirm your new date and time.
```

**seconds**

```text
2.0128011179999703
```

**first_pcm_seconds**

```text
0.07466027700002087
```

## Row 215: 06-memory-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t1-mythos-actual.wav) (4.400s)

**stage**

```text
reply-tts
```

**id**

```text
06-memory-t1-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
I am Lena, and my favorite color is turquoise. I remember you, Lena.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t1-mythos-actual.wav
```

**audio_seconds**

```text
4.4
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06854008138179779
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
I am Lena, and my favorite color is turquoise. I remember you, Lena.
```

**seconds**

```text
2.453697221999846
```

**first_pcm_seconds**

```text
0.3777081089999683
```

## Row 216: 06-memory-t2-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-mythos-actual.wav) (3.200s)

**stage**

```text
reply-tts
```

**id**

```text
06-memory-t2-mythos-actual
```

**lang**

```text
en
```

**reference**

```text
I am Lena, and my favorite color is turquoise.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t2-mythos-actual.wav
```

**audio_seconds**

```text
3.2
```

**sample_rate**

```text
24000
```

**rms**

```text
0.0656609758734703
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
I am Lena, and my favorite color is turquoise.
```

**seconds**

```text
2.399625968999999
```

**first_pcm_seconds**

```text
0.25519374999998945
```

## Row 217: 01-support-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-01-support-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-01-support-t1-base-actual.wav) (10.880s)

**stage**

```text
reply-tts
```

**id**

```text
01-support-t1-base-actual
```

**lang**

```text
en
```

**reference**

```text
1. Check your volume and Bluetooth settings. 2. Ensure the laptop is turned on and connected to Wi-Fi. 3. Try a different cable or try headphones on the other end.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-01-support-t1-base-actual.wav
```

**audio_seconds**

```text
10.88
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06993766874074936
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
1. Check your volume and Bluetooth settings. 2. Ensure the laptop is turned on and connected to Wi-Fi. 3. Try a different cable or try headphones on the other end.
```

**seconds**

```text
5.3956028129998685
```

**first_pcm_seconds**

```text
0.39836389299989605
```

## Row 218: 02-precision-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-base-actual.wav) (9.920s)

**stage**

```text
reply-tts
```

**id**

```text
02-precision-t1-base-actual
```

**lang**

```text
en
```

**reference**

```text
The smaller value is 0.003. It is smaller by a factor of 1000 (0.003 / 0.03 = 0.01).
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-02-precision-t1-base-actual.wav
```

**audio_seconds**

```text
9.92
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07548882067203522
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
The smaller value is 0.003. It is smaller by a factor of 1000 (0.003 / 0.03 = 0.01).
```

**seconds**

```text
3.625519420000046
```

**first_pcm_seconds**

```text
0.34032439099996736
```

## Row 219: 03-horror-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-03-horror-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-03-horror-t1-base-actual.wav) (9.600s)

**stage**

```text
reply-tts
```

**id**

```text
03-horror-t1-base-actual
```

**lang**

```text
en
```

**reference**

```text
Mara froze, the library door creaking open to reveal a shadowy figure standing at the threshold. "I am Mara," the voice whispered, and the figure vanished into the darkness.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-03-horror-t1-base-actual.wav
```

**audio_seconds**

```text
9.6
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07613251358270645
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
Mara froze, the library door creaking open to reveal a shadowy figure standing at the threshold. "I am Mara," the voice whispered, and the figure vanished into the darkness.
```

**seconds**

```text
3.9442533480000748
```

**first_pcm_seconds**

```text
0.09989939399997638
```

## Row 220: 04-reasoning-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-04-reasoning-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-04-reasoning-t1-base-actual.wav) (3.280s)

**stage**

```text
reply-tts
```

**id**

```text
04-reasoning-t1-base-actual
```

**lang**

```text
en
```

**reference**

```text
14 × 4 = 56 square meters.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-04-reasoning-t1-base-actual.wav
```

**audio_seconds**

```text
3.28
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06741652637720108
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.19921875
```

**model**

```text
phonon40
```

**spoken**

```text
14 × 4 = 56 square meters.
```

**seconds**

```text
1.3528172740000173
```

**first_pcm_seconds**

```text
0.06339142699994227
```

## Row 221: 05-noisy-call-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-base-actual.wav) (3.360s)

**stage**

```text
reply-tts
```

**id**

```text
05-noisy-call-t1-base-actual
```

**lang**

```text
en
```

**reference**

```text
I will change your booking to Thursday at 11:40 AM.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-05-noisy-call-t1-base-actual.wav
```

**audio_seconds**

```text
3.36
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07887481898069382
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
386.53515625
```

**model**

```text
phonon40
```

**spoken**

```text
I will change your booking to Thursday at 11:40 AM.
```

**seconds**

```text
0.9520236519999798
```

**first_pcm_seconds**

```text
0.11936375100003715
```

## Row 222: 06-memory-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t1-base-actual.wav) (4.480s)

**stage**

```text
reply-tts
```

**id**

```text
06-memory-t1-base-actual
```

**lang**

```text
en
```

**reference**

```text
Hello Lena! I remember you. What color do you want to paint your room?
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t1-base-actual.wav
```

**audio_seconds**

```text
4.48
```

**sample_rate**

```text
24000
```

**rms**

```text
0.073614701628685
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
387.0078125
```

**model**

```text
phonon40
```

**spoken**

```text
Hello Lena! I remember you. What color do you want to paint your room?
```

**seconds**

```text
0.6870885180001096
```

**first_pcm_seconds**

```text
0.046242753000115044
```

## Row 223: 06-memory-t2-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-base-actual.wav) (4.400s)

**stage**

```text
reply-tts
```

**id**

```text
06-memory-t2-base-actual
```

**lang**

```text
en
```

**reference**

```text
Hello Lena! My name is Lena, and my favorite color is turquoise.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t2-base-actual.wav
```

**audio_seconds**

```text
4.4
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06916928291320801
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
391.9296875
```

**model**

```text
phonon40
```

**spoken**

```text
Hello Lena! My name is Lena, and my favorite color is turquoise.
```

**seconds**

```text
1.0415757159998975
```

**first_pcm_seconds**

```text
0.037464371999931245
```

## Row 224: 01-support-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-01-support-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-01-support-t1-lfm-actual.wav) (15.840s)

**stage**

```text
reply-tts
```

**id**

```text
01-support-t1-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
Check that the headphone jack on the laptop is plugged in and try a different pair of headphones. Ensure your computer's audio device is set correctly in Sound Settings or Device Manager. Restart both devices to refresh connections.

Three quick checks should fix most silent wireless issues.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-01-support-t1-lfm-actual.wav
```

**audio_seconds**

```text
15.84
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06995750963687897
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
391.9296875
```

**model**

```text
phonon40
```

**spoken**

```text
Check that the headphone jack on the laptop is plugged in and try a different pair of headphones. Ensure your computer's audio device is set correctly in Sound Settings or Device Manager. Restart both devices to refresh connections. Three quick checks should fix most silent wireless issues.
```

**seconds**

```text
7.135357708999891
```

**first_pcm_seconds**

```text
0.10852351299990914
```

## Row 225: 02-precision-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-lfm-actual.wav) (10.640s)

**stage**

```text
reply-tts
```

**id**

```text
02-precision-t1-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
Tolerance 0.003 is smaller than 0.03; it is one‑tenth (factor 10) of 0.03.

Which value do you need to compare or use in a calculation?
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-02-precision-t1-lfm-actual.wav
```

**audio_seconds**

```text
10.64
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07181011140346527
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
391.9296875
```

**model**

```text
phonon40
```

**spoken**

```text
Tolerance 0.003 is smaller than 0.03; it is one‑tenth (factor 10) of 0.03. Which value do you need to compare or use in a calculation?
```

**seconds**

```text
6.347970648
```

**first_pcm_seconds**

```text
0.3097700820001137
```

## Row 226: 03-horror-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-03-horror-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-03-horror-t1-lfm-actual.wav) (12.800s)

**stage**

```text
reply-tts
```

**id**

```text
03-horror-t1-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
Midnight's silence shattered when three unseen hands pounded the ancient oak doors of the sealed library, and a cold whisper named "Mara" slithered from the shadows. The walls began to bleed ink as the whispers grew louder, promising her own demise.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-03-horror-t1-lfm-actual.wav
```

**audio_seconds**

```text
12.8
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07434472441673279
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
391.9296875
```

**model**

```text
phonon40
```

**spoken**

```text
Midnight's silence shattered when three unseen hands pounded the ancient oak doors of the sealed library, and a cold whisper named "Mara" slithered from the shadows. The walls began to bleed ink as the whispers grew louder, promising her own demise.
```

**seconds**

```text
7.9730353459999606
```

**first_pcm_seconds**

```text
0.474478493000106
```

## Row 227: 04-reasoning-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-04-reasoning-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-04-reasoning-t1-lfm-actual.wav) (8.160s)

**stage**

```text
reply-tts
```

**id**

```text
04-reasoning-t1-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
The area of the rectangle is 56 square meters; a quarter of that is 14 square meters.

Blue area: 14 m².
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-04-reasoning-t1-lfm-actual.wav
```

**audio_seconds**

```text
8.16
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07038119435310364
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
The area of the rectangle is 56 square meters; a quarter of that is 14 square meters. Blue area: 14 m².
```

**seconds**

```text
4.386911096999938
```

**first_pcm_seconds**

```text
0.4902334619998783
```

## Row 228: 05-noisy-call-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-lfm-actual.wav) (5.520s)

**stage**

```text
reply-tts
```

**id**

```text
05-noisy-call-t1-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
Your booking is now on Thursday at 11:40. The new day and time are Thursday and 11:40.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-05-noisy-call-t1-lfm-actual.wav
```

**audio_seconds**

```text
5.52
```

**sample_rate**

```text
24000
```

**rms**

```text
0.08982810378074646
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
Your booking is now on Thursday at 11:40. The new day and time are Thursday and 11:40.
```

**seconds**

```text
2.159496544000149
```

**first_pcm_seconds**

```text
0.18212271600009444
```

## Row 229: 06-memory-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t1-lfm-actual.wav) (6.560s)

**stage**

```text
reply-tts
```

**id**

```text
06-memory-t1-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
Got it, Lena. Turquoise noted as your favorite color. I'll keep that in mind. What would you like to talk about next?
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t1-lfm-actual.wav
```

**audio_seconds**

```text
6.56
```

**sample_rate**

```text
24000
```

**rms**

```text
0.06619028747081757
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
Got it, Lena. Turquoise noted as your favorite color. I'll keep that in mind. What would you like to talk about next?
```

**seconds**

```text
3.183746320999944
```

**first_pcm_seconds**

```text
0.11173297799996362
```

## Row 230: 06-memory-t2-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-lfm-actual.wav) (4.480s)

**stage**

```text
reply-tts
```

**id**

```text
06-memory-t2-lfm-actual
```

**lang**

```text
en
```

**reference**

```text
Your name is Lena and your favorite color is turquoise. Let me know how I can help.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t2-lfm-actual.wav
```

**audio_seconds**

```text
4.48
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07466438412666321
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
Your name is Lena and your favorite color is turquoise. Let me know how I can help.
```

**seconds**

```text
2.2693761609998546
```

**first_pcm_seconds**

```text
0.3155393649999496
```

## Row 231: 07-hindi-t1-mythos-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-mythos-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-mythos-relay.wav) (3.440s)

**stage**

```text
reply-tts
```

**id**

```text
07-hindi-t1-mythos-relay
```

**lang**

```text
en
```

**reference**

```text
You have 9 mangoes left after giving 3 to your sister.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-07-hindi-t1-mythos-relay.wav
```

**audio_seconds**

```text
3.44
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07839313894510269
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
You have 9 mangoes left after giving 3 to your sister.
```

**seconds**

```text
2.3036314450000646
```

**first_pcm_seconds**

```text
0.34786036500008777
```

## Row 232: 08-bengali-t1-mythos-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-mythos-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-mythos-relay.wav) (1.840s)

**stage**

```text
reply-tts
```

**id**

```text
08-bengali-t1-mythos-relay
```

**lang**

```text
en
```

**reference**

```text
You have 3 books now.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-08-bengali-t1-mythos-relay.wav
```

**audio_seconds**

```text
1.84
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07056392729282379
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
You have 3 books now.
```

**seconds**

```text
1.0493156600000475
```

**first_pcm_seconds**

```text
0.10477273000014975
```

## Row 233: 09-spanish-t1-mythos-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-09-spanish-t1-mythos-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-09-spanish-t1-mythos-relay.wav) (4.640s)

**stage**

```text
reply-tts
```

**id**

```text
09-spanish-t1-mythos-relay
```

**lang**

```text
en
```

**reference**

```text
Clouds form when warm air rises and gets cool, making it heavier and heavier.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-09-spanish-t1-mythos-relay.wav
```

**audio_seconds**

```text
4.64
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07425900548696518
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
Clouds form when warm air rises and gets cool, making it heavier and heavier.
```

**seconds**

```text
4.0115842019999945
```

**first_pcm_seconds**

```text
0.17221768099989276
```

## Row 234: 10-french-t1-mythos-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-mythos-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-mythos-relay.wav) (5.760s)

**stage**

```text
reply-tts
```

**id**

```text
10-french-t1-mythos-relay
```

**lang**

```text
en
```

**reference**

```text
I can't confirm a reservation for Friday at 9:00 PM for four people. Please check your calendar first.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-10-french-t1-mythos-relay.wav
```

**audio_seconds**

```text
5.76
```

**sample_rate**

```text
24000
```

**rms**

```text
0.0703621506690979
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
I can't confirm a reservation for Friday at 9:00 PM for four people. Please check your calendar first.
```

**seconds**

```text
2.337126901999909
```

**first_pcm_seconds**

```text
0.2735578270001042
```

## Row 235: 07-hindi-t1-base-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-base-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-base-relay.wav) (3.440s)

**stage**

```text
reply-tts
```

**id**

```text
07-hindi-t1-base-relay
```

**lang**

```text
en
```

**reference**

```text
You have 9 mangoes left after giving 3 to your sister.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-07-hindi-t1-base-relay.wav
```

**audio_seconds**

```text
3.44
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07858915627002716
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
You have 9 mangoes left after giving 3 to your sister.
```

**seconds**

```text
2.2241628570000103
```

**first_pcm_seconds**

```text
0.25823347899995497
```

## Row 236: 08-bengali-t1-base-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-base-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-base-relay.wav) (1.840s)

**stage**

```text
reply-tts
```

**id**

```text
08-bengali-t1-base-relay
```

**lang**

```text
en
```

**reference**

```text
You have 3 books now.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-08-bengali-t1-base-relay.wav
```

**audio_seconds**

```text
1.84
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07019788771867752
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
You have 3 books now.
```

**seconds**

```text
1.1582164299998112
```

**first_pcm_seconds**

```text
0.2428227519999382
```

## Row 237: 09-spanish-t1-base-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-09-spanish-t1-base-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-09-spanish-t1-base-relay.wav) (5.280s)

**stage**

```text
reply-tts
```

**id**

```text
09-spanish-t1-base-relay
```

**lang**

```text
en
```

**reference**

```text
Clouds are made of tiny water droplets that gather together when warm, humid air hits the ground.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-09-spanish-t1-base-relay.wav
```

**audio_seconds**

```text
5.28
```

**sample_rate**

```text
24000
```

**rms**

```text
0.08068148791790009
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
Clouds are made of tiny water droplets that gather together when warm, humid air hits the ground.
```

**seconds**

```text
2.3101564730000064
```

**first_pcm_seconds**

```text
0.16161473000011028
```

## Row 238: 10-french-t1-base-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-base-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-base-relay.wav) (5.760s)

**stage**

```text
reply-tts
```

**id**

```text
10-french-t1-base-relay
```

**lang**

```text
en
```

**reference**

```text
I can't confirm a reservation for Friday at 9 PM for four people. Please check your calendar first.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-10-french-t1-base-relay.wav
```

**audio_seconds**

```text
5.76
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07035508006811142
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
I can't confirm a reservation for Friday at 9 PM for four people. Please check your calendar first.
```

**seconds**

```text
3.2727161230000092
```

**first_pcm_seconds**

```text
0.42691903100012496
```

## Row 239: 07-hindi-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-lfm-relay.wav) (5.360s)

**stage**

```text
reply-tts
```

**id**

```text
07-hindi-t1-lfm-relay
```

**lang**

```text
en
```

**reference**

```text
Arav has 9 mangoes left after giving 3 to your sister.You will have 9 mangoes remaining.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-07-hindi-t1-lfm-relay.wav
```

**audio_seconds**

```text
5.36
```

**sample_rate**

```text
24000
```

**rms**

```text
0.08173450827598572
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
392.98828125
```

**model**

```text
phonon40
```

**spoken**

```text
Arav has 9 mangoes left after giving 3 to your sister.You will have 9 mangoes remaining.
```

**seconds**

```text
2.8730330020000565
```

**first_pcm_seconds**

```text
0.3543342739999389
```

## Row 240: 08-bengali-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-lfm-relay.wav) (7.520s)

**stage**

```text
reply-tts
```

**id**

```text
08-bengali-t1-lfm-relay
```

**lang**

```text
en
```

**reference**

```text
Meera has three books left after giving away two of the five she bought.

You started with five, subtracted two for your friend, so you keep three.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-08-bengali-t1-lfm-relay.wav
```

**audio_seconds**

```text
7.52
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07653927057981491
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
400.203125
```

**model**

```text
phonon40
```

**spoken**

```text
Meera has three books left after giving away two of the five she bought. You started with five, subtracted two for your friend, so you keep three.
```

**seconds**

```text
1.64938443799997
```

**first_pcm_seconds**

```text
0.12721575799992024
```

## Row 241: 09-spanish-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-09-spanish-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-09-spanish-t1-lfm-relay.wav) (8.400s)

**stage**

```text
reply-tts
```

**id**

```text
09-spanish-t1-lfm-relay
```

**lang**

```text
en
```

**reference**

```text
Clouds form when warm air rises and cools high up, turning into tiny water droplets that stick together. This makes fluffy clouds drift across the sky.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-09-spanish-t1-lfm-relay.wav
```

**audio_seconds**

```text
8.4
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07326848804950714
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
400.203125
```

**model**

```text
phonon40
```

**spoken**

```text
Clouds form when warm air rises and cools high up, turning into tiny water droplets that stick together. This makes fluffy clouds drift across the sky.
```

**seconds**

```text
4.909476593000136
```

**first_pcm_seconds**

```text
0.2735547190000034
```

## Row 242: 10-french-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-lfm-relay.wav) (11.360s)

**stage**

```text
reply-tts
```

**id**

```text
10-french-t1-lfm-relay
```

**lang**

```text
en
```

**reference**

```text
Sure thing. I can note a reservation for four on Friday at 9:00 PM, but I don’t have access to your calendar or restaurant system to confirm it. Let me know if you want me to draft a message or reminder instead.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-10-french-t1-lfm-relay.wav
```

**audio_seconds**

```text
11.36
```

**sample_rate**

```text
24000
```

**rms**

```text
0.07642173767089844
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
400.203125
```

**model**

```text
phonon40
```

**spoken**

```text
Sure thing. I can note a reservation for four on Friday at 9:00 PM, but I don’t have access to your calendar or restaurant system to confirm it. Let me know if you want me to draft a message or reminder instead.
```

**seconds**

```text
5.502501343000176
```

**first_pcm_seconds**

```text
0.40406818500014197
```

## Row 243: 07-hindi-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-mythos-actual.wav) (13.760s)

**stage**

```text
reply-tts
```

**id**

```text
07-hindi-t1-mythos-actual
```

**lang**

```text
hi
```

**reference**

```text
नमस्ते! मैं एक तैयार और सवाभवी वॉइस असिस्टेंट हूँ। आपकी बातें सुन रहा हूँ, और मैं आपके लिए तैयार हूँ।

**मैं आपके लिए तैयार हूँ:**

1.  **नमना:** मैं आपके नाम **अरव** (अरव) और पसंदीदा रंग **
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40hi-07-hindi-t1-mythos-actual.wav
```

**audio_seconds**

```text
13.76
```

**sample_rate**

```text
24000
```

**rms**

```text
0.1093548834323883
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
358.13671875
```

**model**

```text
phonon40hi
```

**spoken**

```text
नमस्ते! मैं एक तैयार और सवाभवी वॉइस असिस्टेंट हूँ। आपकी बातें सुन रहा हूँ, और मैं आपके लिए तैयार हूँ। मैं आपके लिए तैयार हूँ: 1. नमना: मैं आपके नाम अरव (अरव) और पसंदीदा रंग
```

**seconds**

```text
8.063794228000006
```

**first_pcm_seconds**

```text
1.5184553189999406
```

## Row 244: 07-hindi-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-base-actual.wav) (4.480s)

**stage**

```text
reply-tts
```

**id**

```text
07-hindi-t1-base-actual
```

**lang**

```text
hi
```

**reference**

```text
आरव, तीन आम बचाने के लिए आपका बच्चा 100% बच जाएगा!
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40hi-07-hindi-t1-base-actual.wav
```

**audio_seconds**

```text
4.48
```

**sample_rate**

```text
24000
```

**rms**

```text
0.10162041336297989
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
358.13671875
```

**model**

```text
phonon40hi
```

**spoken**

```text
आरव, तीन आम बचाने के लिए आपका बच्चा 100% बच जाएगा!
```

**seconds**

```text
2.8178570860000036
```

**first_pcm_seconds**

```text
0.10778008500005853
```

## Row 245: 07-hindi-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-lfm-actual.wav) (15.600s)

**stage**

```text
reply-tts
```

**id**

```text
07-hindi-t1-lfm-actual
```

**lang**

```text
hi
```

**reference**

```text
आप एक तेज़ और स्वाभाविक वॉइस असिस्टेंट हैं। आपका नाम आरव है और आपका पसंदीदा रंग नीला है।

आपके पास 1 आम है। अगर आप तीन आम अपनी बहन को देते हैं, तो बचे होंगे:

**1 - 3 = -2**

लेकिन आम की
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40hi-07-hindi-t1-lfm-actual.wav
```

**audio_seconds**

```text
15.6
```

**sample_rate**

```text
24000
```

**rms**

```text
0.09931512922048569
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
360.83984375
```

**model**

```text
phonon40hi
```

**spoken**

```text
आप एक तेज़ और स्वाभाविक वॉइस असिस्टेंट हैं। आपका नाम आरव है और आपका पसंदीदा रंग नीला है। आपके पास 1 आम है। अगर आप तीन आम अपनी बहन को देते हैं, तो बचे होंगे: 1 - 3 = -2 लेकिन आम की
```

**seconds**

```text
8.463031906999959
```

**first_pcm_seconds**

```text
0.880071813999848
```

## Row 246: 08-bengali-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-mythos-actual.wav) (11.056s)

**stage**

```text
reply-tts
```

**id**

```text
08-bengali-t1-mythos-actual
```

**lang**

```text
bn
```

**reference**

```text
আমি মিরার বইয়ের নাম **পাচটি বই**। এটি একটি দূতবীদার বই, যা মিরার জন্মদিনের দিনে প্রকাশিত হয়। এই বইটি মিরার জন্মদিনের দিনে প্রকাশিত হয়।
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-ben-08-bengali-t1-mythos-actual.wav
```

**audio_seconds**

```text
11.056
```

**sample_rate**

```text
16000
```

**rms**

```text
0.171282559633255
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
813.1328125
```

**model**

```text
mms-ben
```

**spoken**

```text
আমি মিরার বইয়ের নাম পাচটি বই। এটি একটি দূতবীদার বই, যা মিরার জন্মদিনের দিনে প্রকাশিত হয়। এই বইটি মিরার জন্মদিনের দিনে প্রকাশিত হয়।
```

**seconds**

```text
17.085881264999898
```

**first_pcm_seconds**

```text
17.085881264999898
```

## Row 247: 08-bengali-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-base-actual.wav) (8.432s)

**stage**

```text
reply-tts
```

**id**

```text
08-bengali-t1-base-actual
```

**lang**

```text
bn
```

**reference**

```text
আমার নাম মিরা। আস পাচটি বই নিছি, দূটি বই বন্ধুকে দিয়েছি। এখন আমার কাছে ৫টি বই আছে।
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-ben-08-bengali-t1-base-actual.wav
```

**audio_seconds**

```text
8.432
```

**sample_rate**

```text
16000
```

**rms**

```text
0.15859496593475342
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
813.19140625
```

**model**

```text
mms-ben
```

**spoken**

```text
আমার নাম মিরা। আস পাচটি বই নিছি, দূটি বই বন্ধুকে দিয়েছি। এখন আমার কাছে ৫টি বই আছে।
```

**seconds**

```text
5.546954244999597
```

**first_pcm_seconds**

```text
5.546954244999597
```

## Row 248: 08-bengali-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-lfm-actual.wav) (14.032s)

**stage**

```text
reply-tts
```

**id**

```text
08-bengali-t1-lfm-actual
```

**lang**

```text
bn
```

**reference**

```text
আপনি মিরা। আপনি বলেছেন আপনি পাচটি বই কি নিছি এবং দূটি বই বন্ধুকে দিয়েছেন। তাই আপনার কাছে এখন ৬টি বই আছে।

(এটি একটি সাধারণ গণনা: প্রথমত ৭টি থাকলে, দূটি ব
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-ben-08-bengali-t1-lfm-actual.wav
```

**audio_seconds**

```text
14.032
```

**sample_rate**

```text
16000
```

**rms**

```text
0.14259696006774902
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
901.49609375
```

**model**

```text
mms-ben
```

**spoken**

```text
আপনি মিরা। আপনি বলেছেন আপনি পাচটি বই কি নিছি এবং দূটি বই বন্ধুকে দিয়েছেন। তাই আপনার কাছে এখন ৬টি বই আছে। (এটি একটি সাধারণ গণনা: প্রথমত ৭টি থাকলে, দূটি ব
```

**seconds**

```text
12.311945174000357
```

**first_pcm_seconds**

```text
12.311945174000357
```

## Row 249: 09-spanish-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-spa-09-spanish-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-spa-09-spanish-t1-mythos-actual.wav) (22.656s)

**stage**

```text
reply-tts
```

**id**

```text
09-spanish-t1-mythos-actual
```

**lang**

```text
es
```

**reference**

```text
¡Hola! ¿Qué te gusta ver en el cielo? ¿Necesitas que me explique cómo se forman las nubes?

¡Claro que sí! Las nubes son como las hojas de un árbol que se están formando en el cielo. Cuando el aire se calienta, las gotas de agua se vuelven más grandes y se juntan para formar esas nubes blancas y grises que te dan la idea de que estás en un bosque verde.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-spa-09-spanish-t1-mythos-actual.wav
```

**audio_seconds**

```text
22.656
```

**sample_rate**

```text
16000
```

**rms**

```text
0.15940290689468384
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
883.3359375
```

**model**

```text
mms-spa
```

**spoken**

```text
¡Hola! ¿Qué te gusta ver en el cielo? ¿Necesitas que me explique cómo se forman las nubes? ¡Claro que sí! Las nubes son como las hojas de un árbol que se están formando en el cielo. Cuando el aire se calienta, las gotas de agua se vuelven más grandes y se juntan para formar esas nubes blancas y grises que te dan la idea de que estás en un bosque verde.
```

**seconds**

```text
25.047057627999948
```

**first_pcm_seconds**

```text
25.047057627999948
```

## Row 250: 09-spanish-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-spa-09-spanish-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-spa-09-spanish-t1-base-actual.wav) (13.440s)

**stage**

```text
reply-tts
```

**id**

```text
09-spanish-t1-base-actual
```

**lang**

```text
es
```

**reference**

```text
¡Hola! Las nubes se forman cuando el aire se calienta y se vuelve más ligero, lo que hace que los pequeños gotitos de agua se levanten y se acumulen en el cielo. ¡Es un fenómeno muy sencillo! 🌤️🌧️
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-spa-09-spanish-t1-base-actual.wav
```

**audio_seconds**

```text
13.44
```

**sample_rate**

```text
16000
```

**rms**

```text
0.12963776290416718
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
915.62109375
```

**model**

```text
mms-spa
```

**spoken**

```text
¡Hola! Las nubes se forman cuando el aire se calienta y se vuelve más ligero, lo que hace que los pequeños gotitos de agua se levanten y se acumulen en el cielo. ¡Es un fenómeno muy sencillo! ️️
```

**seconds**

```text
10.27550129500014
```

**first_pcm_seconds**

```text
10.27550129500014
```

## Row 251: 09-spanish-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-spa-09-spanish-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-spa-09-spanish-t1-lfm-actual.wav) (14.480s)

**stage**

```text
reply-tts
```

**id**

```text
09-spanish-t1-lfm-actual
```

**lang**

```text
es
```

**reference**

```text
Las nubes son gotas de agua que suben del suelo cuando el aire está caliente y húmedo. Son como nubes de lluvia que no caen porque el viento las empuja lejos.

¿Y tu nombre favorito? ¿Es azul o verde?
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-spa-09-spanish-t1-lfm-actual.wav
```

**audio_seconds**

```text
14.48
```

**sample_rate**

```text
16000
```

**rms**

```text
0.13150092959403992
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
962.45703125
```

**model**

```text
mms-spa
```

**spoken**

```text
Las nubes son gotas de agua que suben del suelo cuando el aire está caliente y húmedo. Son como nubes de lluvia que no caen porque el viento las empuja lejos. ¿Y tu nombre favorito? ¿Es azul o verde?
```

**seconds**

```text
12.593566374999682
```

**first_pcm_seconds**

```text
12.593566374999682
```

## Row 252: 10-french-t1-mythos-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-mythos-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-mythos-actual.wav) (14.320s)

**stage**

```text
reply-tts
```

**id**

```text
10-french-t1-mythos-actual
```

**lang**

```text
fr
```

**reference**

```text
Bonjour. Je peux vous aider à préparer votre réservation.

Pour la date, l'heure et le nombre de personnes, je vous propose :
*   **Date :** Vendredi
*   **Heure :** 19h
*   **Nombre de personnes :** 4

Si vous avez besoin d'autres informations, je vous invite à me demander.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-fra-10-french-t1-mythos-actual.wav
```

**audio_seconds**

```text
14.32
```

**sample_rate**

```text
16000
```

**rms**

```text
0.10404469817876816
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
922.265625
```

**model**

```text
mms-fra
```

**spoken**

```text
Bonjour. Je peux vous aider à préparer votre réservation. Pour la date, l'heure et le nombre de personnes, je vous propose : Date : Vendredi Heure : 19h Nombre de personnes : 4 Si vous avez besoin d'autres informations, je vous invite à me demander.
```

**seconds**

```text
10.358169713999814
```

**first_pcm_seconds**

```text
10.358169713999814
```

## Row 253: 10-french-t1-base-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-base-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-base-actual.wav) (4.224s)

**stage**

```text
reply-tts
```

**id**

```text
10-french-t1-base-actual
```

**lang**

```text
fr
```

**reference**

```text
Je vous propose une table pour quatre personnes le vendredi à 19h.
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-fra-10-french-t1-base-actual.wav
```

**audio_seconds**

```text
4.224
```

**sample_rate**

```text
16000
```

**rms**

```text
0.09570246189832687
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
922.265625
```

**model**

```text
mms-fra
```

**spoken**

```text
Je vous propose une table pour quatre personnes le vendredi à 19h.
```

**seconds**

```text
3.733388955999999
```

**first_pcm_seconds**

```text
3.733388955999999
```

## Row 254: 10-french-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-lfm-actual.wav) (12.752s)

**stage**

```text
reply-tts
```

**id**

```text
10-french-t1-lfm-actual
```

**lang**

```text
fr
```

**reference**

```text
Vendredi à 19h pour quatre personnes. La date est le 25 mars 2026 ? Non, je ne connais pas la date exacte. Veuillez me donner la date précise. Je note votre préférence : prénom [non fourni] et couleur préférée [non fournie].
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-fra-10-french-t1-lfm-actual.wav
```

**audio_seconds**

```text
12.752
```

**sample_rate**

```text
16000
```

**rms**

```text
0.09255287796258926
```

**clipping**

```text
0.0
```

**peak_rss_mib**

```text
922.265625
```

**model**

```text
mms-fra
```

**spoken**

```text
Vendredi à 19h pour quatre personnes. La date est le 25 mars 2026 ? Non, je ne connais pas la date exacte. Veuillez me donner la date précise. Je note votre préférence : prénom non fourni et couleur préférée non fournie.
```

**seconds**

```text
13.093074762000015
```

**first_pcm_seconds**

```text
13.093074762000015
```

## Row 255: 07-hindi-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-07-hindi-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-07-hindi-t1-direct-eng.wav) (6.600s)

**stage**

```text
reply-asr
```

**id**

```text
07-hindi-t1
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-07-hindi-t1-direct-eng.wav
```

**audio_seconds**

```text
6.6
```

**peak_rss_mib**

```text
1385.0234375
```

**model**

```text
nano
```

**seconds**

```text
15.94454577400029
```

**kind**

```text
s2st
```

**transcript**

```text
My name is Arav. I have twelve mangoes. If I give three mangoes to my sister, how many mangoes will I have left?
```

**metric**

```text
WER
```

**edits**

```text
2
```

**reference_units**

```text
23
```

**error_rate**

```text
0.08695652173913043
```

**ref**

```text
My name is Arav. I have 12 mangoes. If I give 3 mangoes to my sister, how many mangoes will I have left?
```

## Row 256: 08-bengali-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-08-bengali-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-08-bengali-t1-direct-eng.wav) (5.240s)

**stage**

```text
reply-asr
```

**id**

```text
08-bengali-t1
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-08-bengali-t1-direct-eng.wav
```

**audio_seconds**

```text
5.24
```

**peak_rss_mib**

```text
1390.5234375
```

**model**

```text
nano
```

**seconds**

```text
8.277257823999662
```

**kind**

```text
s2st
```

**transcript**

```text
My name is Mira. I bought five books today and gave two to my friend. How many books do I have now?
```

**metric**

```text
WER
```

**edits**

```text
1
```

**reference_units**

```text
22
```

**error_rate**

```text
0.045454545454545456
```

**ref**

```text
My name is Meera, I bought five books today and gave two to my friend. How many books do I have now?
```

## Row 257: 09-spanish-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-09-spanish-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-09-spanish-t1-direct-eng.wav) (5.000s)

**stage**

```text
reply-asr
```

**id**

```text
09-spanish-t1
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-09-spanish-t1-direct-eng.wav
```

**audio_seconds**

```text
5.0
```

**peak_rss_mib**

```text
1390.8984375
```

**model**

```text
nano
```

**seconds**

```text
6.660004857999866
```

**kind**

```text
s2st
```

**transcript**

```text
I need to explain why clouds form. Explain it in two simple sentences for a ten year old.
```

**metric**

```text
WER
```

**edits**

```text
0
```

**reference_units**

```text
18
```

**error_rate**

```text
0.0
```

**ref**

```text
I need to explain why clouds form. Explain it in two simple sentences for a ten-year-old.
```

## Row 258: 10-french-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-10-french-t1-direct-eng.wav](../../benchmarks/ten-scenario/audio/translation-s2st-10-french-t1-direct-eng.wav) (7.520s)

**stage**

```text
reply-asr
```

**id**

```text
10-french-t1
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-10-french-t1-direct-eng.wav
```

**audio_seconds**

```text
7.52
```

**peak_rss_mib**

```text
1412.55078125
```

**model**

```text
nano
```

**seconds**

```text
22.484981695999977
```

**kind**

```text
s2st
```

**transcript**

```text
I'd like to reserve a table for four people Friday at nine o'clock. Repeat the date, the time, and the number of people without inventing a confirmation.
```

**metric**

```text
WER
```

**edits**

```text
0
```

**reference_units**

```text
29
```

**error_rate**

```text
0.0
```

**ref**

```text
I'd like to reserve a table for four people Friday at nine o'clock repeat the date the time and the number of people without inventing a confirmation
```

## Row 259: 09-spanish-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-09-spanish-t1-lfm-spa.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-09-spanish-t1-lfm-spa.wav) (6.840s)

**stage**

```text
reply-asr
```

**id**

```text
09-spanish-t1
```

**lang**

```text
es
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-09-spanish-t1-lfm-spa.wav
```

**audio_seconds**

```text
6.84
```

**peak_rss_mib**

```text
1415.42578125
```

**model**

```text
nano
```

**seconds**

```text
12.291103601000032
```

**kind**

```text
relay-reply
```

**transcript**

```text
Las nubes se forman cuando el aire cálido se eleva y se enfría en lo alto, convirtiéndose en pequeñas gotas de agua que se pegan entre sí.
```

**metric**

```text
WER
```

**edits**

```text
0
```

**reference_units**

```text
27
```

**error_rate**

```text
0.0
```

**ref**

```text
Las nubes se forman cuando el aire cálido se eleva y se enfría en lo alto, convirtiéndose en pequeñas gotas de agua que se pegan entre sí.
```

## Row 260: 10-french-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-10-french-t1-lfm-fra.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-10-french-t1-lfm-fra.wav) (7.340s)

**stage**

```text
reply-asr
```

**id**

```text
10-french-t1
```

**lang**

```text
fr
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-10-french-t1-lfm-fra.wav
```

**audio_seconds**

```text
7.34
```

**peak_rss_mib**

```text
1422.42578125
```

**model**

```text
nano
```

**seconds**

```text
11.77377658899968
```

**kind**

```text
relay-reply
```

**transcript**

```text
Je peux noter une réservation pour quatre personnes le vendredi à Douagre, mais je n'ai pas accès à votre calendrier ou au système de restaurant pour le confirmer.
```

**metric**

```text
WER
```

**edits**

```text
1
```

**reference_units**

```text
29
```

**error_rate**

```text
0.034482758620689655
```

**ref**

```text
Je peux noter une réservation pour quatre personnes le vendredi à 21h, mais je n'ai pas accès à votre calendrier ou au système de restaurant pour le confirmer.
```

## Row 261: 02-precision-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-02-precision-t1-lfm-actual.wav) (10.640s)

**stage**

```text
reply-asr
```

**id**

```text
02-precision-t1-lfm-actual
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-02-precision-t1-lfm-actual.wav
```

**audio_seconds**

```text
10.64
```

**peak_rss_mib**

```text
1434.68359375
```

**model**

```text
nano
```

**seconds**

```text
9.524331956999958
```

**kind**

```text
llm-tts
```

**transcript**

```text
Tolerance 0.03 is smaller than 0.03, it is 1 tenth, factor 10 of 0.03. Which value do you need to compare or use in a calculation?
```

**metric**

```text
WER
```

**edits**

```text
2
```

**reference_units**

```text
29
```

**error_rate**

```text
0.06896551724137931
```

**ref**

```text
Tolerance 0.003 is smaller than 0.03; it is one‑tenth (factor 10) of 0.03. Which value do you need to compare or use in a calculation?
```

## Row 262: 05-noisy-call-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-05-noisy-call-t1-lfm-actual.wav) (5.520s)

**stage**

```text
reply-asr
```

**id**

```text
05-noisy-call-t1-lfm-actual
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-05-noisy-call-t1-lfm-actual.wav
```

**audio_seconds**

```text
5.52
```

**peak_rss_mib**

```text
1434.93359375
```

**model**

```text
nano
```

**seconds**

```text
17.611008153000057
```

**kind**

```text
llm-tts
```

**transcript**

```text
Your booking is now on Thursday at eleven forty. The new day and time are Thursday and eleven forty.
```

**metric**

```text
WER
```

**edits**

```text
4
```

**reference_units**

```text
19
```

**error_rate**

```text
0.21052631578947367
```

**ref**

```text
Your booking is now on Thursday at 11:40. The new day and time are Thursday and 11:40.
```

## Row 263: 06-memory-t2-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-06-memory-t2-lfm-actual.wav) (4.480s)

**stage**

```text
reply-asr
```

**id**

```text
06-memory-t2-lfm-actual
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-06-memory-t2-lfm-actual.wav
```

**audio_seconds**

```text
4.48
```

**peak_rss_mib**

```text
1435.18359375
```

**model**

```text
nano
```

**seconds**

```text
8.239568493999741
```

**kind**

```text
llm-tts
```

**transcript**

```text
Your name is Lena and your favorite color is turquoise. Let me know how I can help.
```

**metric**

```text
WER
```

**edits**

```text
0
```

**reference_units**

```text
17
```

**error_rate**

```text
0.0
```

**ref**

```text
Your name is Lena and your favorite color is turquoise. Let me know how I can help.
```

## Row 264: 07-hindi-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-07-hindi-t1-lfm-relay.wav) (5.360s)

**stage**

```text
reply-asr
```

**id**

```text
07-hindi-t1-lfm-relay
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-07-hindi-t1-lfm-relay.wav
```

**audio_seconds**

```text
5.36
```

**peak_rss_mib**

```text
1435.18359375
```

**model**

```text
nano
```

**seconds**

```text
19.212670571000217
```

**kind**

```text
llm-tts
```

**transcript**

```text
Arav has nine mangoes left after giving three to your sister. You will have nine mangoes remaining.
```

**metric**

```text
WER
```

**edits**

```text
3
```

**reference_units**

```text
17
```

**error_rate**

```text
0.17647058823529413
```

**ref**

```text
Arav has 9 mangoes left after giving 3 to your sister.You will have 9 mangoes remaining.
```

## Row 265: 08-bengali-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-08-bengali-t1-lfm-relay.wav) (7.520s)

**stage**

```text
reply-asr
```

**id**

```text
08-bengali-t1-lfm-relay
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-08-bengali-t1-lfm-relay.wav
```

**audio_seconds**

```text
7.52
```

**peak_rss_mib**

```text
1448.05859375
```

**model**

```text
nano
```

**seconds**

```text
10.04118074300004
```

**kind**

```text
llm-tts
```

**transcript**

```text
Mira has three books left after giving away two of the five she bought. You started with five, subtracted two for your friend, so you keep three.
```

**metric**

```text
WER
```

**edits**

```text
1
```

**reference_units**

```text
27
```

**error_rate**

```text
0.037037037037037035
```

**ref**

```text
Meera has three books left after giving away two of the five she bought. You started with five, subtracted two for your friend, so you keep three.
```

## Row 266: 10-french-t1-lfm-relay

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-lfm-relay.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40-10-french-t1-lfm-relay.wav) (11.360s)

**stage**

```text
reply-asr
```

**id**

```text
10-french-t1-lfm-relay
```

**lang**

```text
en
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40-10-french-t1-lfm-relay.wav
```

**audio_seconds**

```text
11.36
```

**peak_rss_mib**

```text
1468.68359375
```

**model**

```text
nano
```

**seconds**

```text
16.03068386599989
```

**kind**

```text
llm-tts
```

**transcript**

```text
Sure thing. I can note a reservation for 4 on Friday at 9 p.m., but I don't have access to your calendar or restaurant system to confirm it. Let me know if you want me to draft a message or reminder instead.
```

**metric**

```text
WER
```

**edits**

```text
3
```

**reference_units**

```text
44
```

**error_rate**

```text
0.06818181818181818
```

**ref**

```text
Sure thing. I can note a reservation for four on Friday at 9:00 PM, but I don’t have access to your calendar or restaurant system to confirm it. Let me know if you want me to draft a message or reminder instead.
```

## Row 267: 10-french-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-fra-10-french-t1-lfm-actual.wav) (12.752s)

**stage**

```text
reply-asr
```

**id**

```text
10-french-t1-lfm-actual
```

**lang**

```text
fr
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-fra-10-french-t1-lfm-actual.wav
```

**audio_seconds**

```text
12.752
```

**peak_rss_mib**

```text
1468.68359375
```

**model**

```text
nano
```

**seconds**

```text
14.515904841000065
```

**kind**

```text
llm-tts
```

**transcript**

```text
Vendredi, à pour quatre personnes, la date est le marre. Non, je ne connais pas la date exacte. Veuillez me donner la date précise. Je note votre préférence, prénom, nom fourni et couleur préférée, nom fourni.
```

**metric**

```text
WER
```

**edits**

```text
7
```

**reference_units**

```text
39
```

**error_rate**

```text
0.1794871794871795
```

**ref**

```text
Vendredi à 19h pour quatre personnes. La date est le 25 mars 2026 ? Non, je ne connais pas la date exacte. Veuillez me donner la date précise. Je note votre préférence : prénom non fourni et couleur préférée non fournie.
```

## Row 268: 01-support-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-01-support-t1-direct-hin.wav](../../benchmarks/ten-scenario/audio/translation-s2st-01-support-t1-direct-hin.wav) (6.760s)

**stage**

```text
reply-asr
```

**id**

```text
01-support-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-01-support-t1-direct-hin.wav
```

**audio_seconds**

```text
6.76
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
5.927065634999963
```

**kind**

```text
s2st
```

**transcript**

```text
मेरे वाइरलेस हेटफोन मेरे लैपटॉप से जूडते हैं लेकिन कोई धौनी नहीं हैं मुझे तीन सरल समस्या निवारक कदम दे
```

**metric**

```text
CER
```

**edits**

```text
10
```

**reference_units**

```text
86
```

**error_rate**

```text
0.11627906976744186
```

**ref**

```text
मेरे वायरलेस हेडफ़ोन मेरे लैपटॉप से जुड़ते हैं, लेकिन कोई ध्वनि नहीं है। मुझे तीन सरल समस्या निवारक कदम दें।
```

## Row 269: 02-precision-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-02-precision-t1-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-02-precision-t1-direct-ben.wav) (5.700s)

**stage**

```text
reply-asr
```

**id**

```text
02-precision-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-02-precision-t1-direct-ben.wav
```

**audio_seconds**

```text
5.7
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
7.369797686000311
```

**kind**

```text
s2st
```

**transcript**

```text
লারেন্স িিমিিিমি নয় কোনো ভেলুটা ছোট আর কোনো ফযাক্টর
```

**metric**

```text
CER
```

**edits**

```text
24
```

**reference_units**

```text
63
```

**error_rate**

```text
0.38095238095238093
```

**ref**

```text
টলারেন্স ০.০.০৩ মিলিমিটার, ০.০৩ মিলিমিটার নয়। কোন ভ্যালুটা ছোট, আর কোন ফ্যাক্টর?
```

## Row 270: 03-horror-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-03-horror-t1-direct-hin.wav](../../benchmarks/ten-scenario/audio/translation-s2st-03-horror-t1-direct-hin.wav) (10.620s)

**stage**

```text
reply-asr
```

**id**

```text
03-horror-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-03-horror-t1-direct-hin.wav
```

**audio_seconds**

```text
10.62
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
8.612408080000023
```

**kind**

```text
s2st
```

**transcript**

```text
मदरात्रीको मारा ने सेल की गी लाइब्रेरी के अंदर तीन दस्तक सुनी फिर एक आवाज ने उसका नाम फुसपुसाया इस काल्पनिक हौरर कहानी को दो सस्पेंस फुल वाक्यों में जारी रखे
```

**metric**

```text
CER
```

**edits**

```text
9
```

**reference_units**

```text
130
```

**error_rate**

```text
0.06923076923076923
```

**ref**

```text
मध्यरात्रि को मारा ने सील की गई लाइब्रेरी के अंदर तीन दस्तक सुनी फिर एक आवाज ने उसका नाम फुसफुसाया इस काल्पनिक हॉरर कहानी को दो सस्पेंसफुल वाक्यों में जारी रखें
```

## Row 271: 04-reasoning-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-04-reasoning-t1-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-04-reasoning-t1-direct-ben.wav) (7.460s)

**stage**

```text
reply-asr
```

**id**

```text
04-reasoning-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-04-reasoning-t1-direct-ben.wav
```

**audio_seconds**

```text
7.46
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
4.76737492600023
```

**kind**

```text
s2st
```

**transcript**

```text
একটি আয়দ ক্ষেত্রের দুর ঘত চুর্য মিটার এবং প্রস্ত চার মিটার এর এক চতুর থাংশ এলাকা নিল রঙের কত বর্গ মিটার নিল
```

**metric**

```text
CER
```

**edits**

```text
16
```

**reference_units**

```text
85
```

**error_rate**

```text
0.18823529411764706
```

**ref**

```text
একটি আয়তক্ষেত্রের দৈর্ঘ্য ১৪ মিটার এবং প্রস্থ ৪ মিটার। এর এক চতুর্থাংশ এলাকা নীল রঙের। কত বর্গ মিটার নীল?
```

## Row 272: 05-noisy-call-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-05-noisy-call-t1-direct-hin.wav](../../benchmarks/ten-scenario/audio/translation-s2st-05-noisy-call-t1-direct-hin.wav) (7.580s)

**stage**

```text
reply-asr
```

**id**

```text
05-noisy-call-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-05-noisy-call-t1-direct-hin.wav
```

**audio_seconds**

```text
7.58
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
5.367182062000211
```

**kind**

```text
s2st
```

**transcript**

```text
कृपियाँ मेरी काल्पनिक बूकिंग को मंगलवार को नाइडसवइप से गुरुवार को आलनफॉर्टी तक बदल दे केवल नैदिन और समय को दोहराए
```

**metric**

```text
CER
```

**edits**

```text
23
```

**reference_units**

```text
83
```

**error_rate**

```text
0.27710843373493976
```

**ref**

```text
कृपया मेरी काल्पनिक बुकिंग को मंगलवार को 9:15 से गुरुवार को 11:40 तक बदल दें। केवल नए दिन और समय को दोहराएं।
```

## Row 273: 06-memory-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-06-memory-t1-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-06-memory-t1-direct-ben.wav) (6.100s)

**stage**

```text
reply-asr
```

**id**

```text
06-memory-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-06-memory-t1-direct-ben.wav
```

**audio_seconds**

```text
6.1
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
5.547324358999958
```

**kind**

```text
s2st
```

**transcript**

```text
আমার নাম লিনা এবং আমার প্রিয়রং হল তুর্কিজ দয়া করে এই কথব কথানের জন্য উভাবী মনে রাখবেন
```

**metric**

```text
CER
```

**edits**

```text
7
```

**reference_units**

```text
71
```

**error_rate**

```text
0.09859154929577464
```

**ref**

```text
আমার নাম লিনা এবং আমার প্রিয় রঙ হল তুর্কিজ, দয়া করে এই কথোপকথনের জন্য উভয়ই মনে রাখবেন।
```

## Row 274: 06-memory-t2

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-s2st-06-memory-t2-direct-ben.wav](../../benchmarks/ten-scenario/audio/translation-s2st-06-memory-t2-direct-ben.wav) (2.560s)

**stage**

```text
reply-asr
```

**id**

```text
06-memory-t2
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-s2st-06-memory-t2-direct-ben.wav
```

**audio_seconds**

```text
2.56
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
1.7742725279999831
```

**kind**

```text
s2st
```

**transcript**

```text
আমার নামকি এবং আমার প্রি়রমকি
```

**metric**

```text
CER
```

**edits**

```text
2
```

**reference_units**

```text
26
```

**error_rate**

```text
0.07692307692307693
```

**ref**

```text
আমার নাম কি এবং আমার প্রিয় রঙ কি?
```

## Row 275: 01-support-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-01-support-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-reply-01-support-t1-lfm-hin.wav) (19.620s)

**stage**

```text
reply-asr
```

**id**

```text
01-support-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-reply-01-support-t1-lfm-hin.wav
```

**audio_seconds**

```text
19.62
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
12.422925769000358
```

**kind**

```text
reply
```

**transcript**

```text
लापटॉप पर हेडफोन जैक प्लग इन हैं कि जाँज करें और हेडफोन की एक अलग जोड़ी की कोशिश करें सुनिश्चित करें कि आपके कंप्यूटर के ऑडियो डिवाइस ध्वनी सेटिंग्स या डिवाइस प्रबंधक में सही ढंग से सेट किया गया है कनेक्शन को ताजा करने के लिए दोनों उपकरनों को पुना आरांब करें तीन तुरिज जांचों को अधिकांच चुप वाइरलेस मुद्धों को ठीक करना चाहिए
```

**metric**

```text
CER
```

**edits**

```text
17
```

**reference_units**

```text
263
```

**error_rate**

```text
0.06463878326996197
```

**ref**

```text
लैपटॉप पर हेडफ़ोन जैक प्लग इन है कि जाँच करें और हेडफ़ोन की एक अलग जोड़ी की कोशिश करें. सुनिश्चित करें कि आपके कंप्यूटर के ऑडियो डिवाइस ध्वनि सेटिंग्स या डिवाइस प्रबंधक में सही ढंग से सेट किया गया है. कनेक्शन को ताज़ा करने के लिए दोनों उपकरणों को पुनः आरंभ करें. तीन त्वरित जांचों को अधिकांश चुप वायरलेस मुद्दों को ठीक करना चाहिए।
```

## Row 276: 02-precision-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-02-precision-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-02-precision-t1-lfm-ben.wav) (4.500s)

**stage**

```text
reply-asr
```

**id**

```text
02-precision-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-reply-02-precision-t1-lfm-ben.wav
```

**audio_seconds**

```text
4.5
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
2.4672697390001304
```

**kind**

```text
reply
```

**transcript**

```text
तলরাं্स सপ রी  शব্तি রी এর দमাংশ ফযैcटর थैन
```

**metric**

```text
CER
```

**edits**

```text
26
```

**reference_units**

```text
33
```

**error_rate**

```text
0.7878787878787878
```

**ref**

```text
টলারেন্স 0.003 = 0.03 এর দশমাংশ (ফ্যাক্টর 10) ।
```

## Row 277: 03-horror-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-03-horror-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-reply-03-horror-t1-lfm-hin.wav) (10.880s)

**stage**

```text
reply-asr
```

**id**

```text
03-horror-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-reply-03-horror-t1-lfm-hin.wav
```

**audio_seconds**

```text
10.88
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
6.031435190000138
```

**kind**

```text
reply
```

**transcript**

```text
मदरात्रीकी खामोशी तप टूट गी जब तीन अदरीशहाथों ने सीलबंद पुस्तकाले के प्राचीन ओग के दरवाजे पर दस्तक दी और छया से मारा नाम की एक थंडी फुसपुसाहट उचल पड़ी
```

**metric**

```text
CER
```

**edits**

```text
16
```

**reference_units**

```text
125
```

**error_rate**

```text
0.128
```

**ref**

```text
मध्यरात्रि की खामोशी तब टूट गई जब तीन अदृश्य हाथों ने सीलबंद पुस्तकालय के प्राचीन ओक के दरवाजे पर दस्तक दी, और छाया से "मारा" नाम की एक ठंडी फुसफुसाहट उछल पड़ी।
```

## Row 278: 04-reasoning-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-04-reasoning-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-04-reasoning-t1-lfm-ben.wav) (5.420s)

**stage**

```text
reply-asr
```

**id**

```text
04-reasoning-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-reply-04-reasoning-t1-lfm-ben.wav
```

**audio_seconds**

```text
5.42
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
3.164401330999681
```

**kind**

```text
reply
```

**transcript**

```text
এই আয়ত ক্ষেত্রের আয়তন প বর্গমিতার যার এক চুতর থাংশ ্য বর্গমিতার
```

**metric**

```text
CER
```

**edits**

```text
9
```

**reference_units**

```text
56
```

**error_rate**

```text
0.16071428571428573
```

**ref**

```text
এই আয়তক্ষেত্রের আয়তন ৫৬ বর্গ মিটার, যার এক চতুর্থাংশ ১৪ বর্গ মিটার।
```

## Row 279: 05-noisy-call-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-05-noisy-call-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-reply-05-noisy-call-t1-lfm-hin.wav) (5.500s)

**stage**

```text
reply-asr
```

**id**

```text
05-noisy-call-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-reply-05-noisy-call-t1-lfm-hin.wav
```

**audio_seconds**

```text
5.5
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
3.048166874999879
```

**kind**

```text
reply
```

**transcript**

```text
आपकी बुकिंग अब गुरुवार को अलनफोटी पर है नय दिन और समय गुरुवार और लनफोरटी है
```

**metric**

```text
CER
```

**edits**

```text
15
```

**reference_units**

```text
55
```

**error_rate**

```text
0.2727272727272727
```

**ref**

```text
आपकी बुकिंग अब गुरुवार को 11:40 पर है। नया दिन और समय गुरुवार और 11:40 है।
```

## Row 280: 06-memory-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-06-memory-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-06-memory-t1-lfm-ben.wav) (6.160s)

**stage**

```text
reply-asr
```

**id**

```text
06-memory-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-reply-06-memory-t1-lfm-ben.wav
```

**audio_seconds**

```text
6.16
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
3.5343723519999912
```

**kind**

```text
reply
```

**transcript**

```text
আমি জানি লে না তোমার প্রে় রং হল তুর্কিজ আমি এটা মনে রাখবু এখন তুমি কি নিয়ে কথা বলতে চাও
```

**metric**

```text
CER
```

**edits**

```text
4
```

**reference_units**

```text
71
```

**error_rate**

```text
0.056338028169014086
```

**ref**

```text
"""আমি জানি, লেনা, তোমার প্রিয় রঙ হল তুর্কিজ, আমি এটা মনে রাখবো, এখন তুমি কি নিয়ে কথা বলতে চাও?"
```

## Row 281: 06-memory-t2

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-reply-06-memory-t2-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-reply-06-memory-t2-lfm-ben.wav) (5.680s)

**stage**

```text
reply-asr
```

**id**

```text
06-memory-t2
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-reply-06-memory-t2-lfm-ben.wav
```

**audio_seconds**

```text
5.68
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
6.017734445999849
```

**kind**

```text
reply
```

**transcript**

```text
তোমার নাম লে না এবং তোমার প্রিয় রং হল তর্কিজ আমাকে জানাও আমি কীভাবে সাহায্য করতে পারি
```

**metric**

```text
CER
```

**edits**

```text
3
```

**reference_units**

```text
71
```

**error_rate**

```text
0.04225352112676056
```

**ref**

```text
তোমার নাম লেনা এবং তোমার প্রিয় রঙ হল তুর্কিজ। আমাকে জানাও আমি কিভাবে সাহায্য করতে পারি।
```

## Row 282: 07-hindi-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-07-hindi-t1-lfm-hin.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-07-hindi-t1-lfm-hin.wav) (5.900s)

**stage**

```text
reply-asr
```

**id**

```text
07-hindi-t1
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-07-hindi-t1-lfm-hin.wav
```

**audio_seconds**

```text
5.9
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
2.951407126000049
```

**kind**

```text
relay-reply
```

**transcript**

```text
अराग के पास आपकी बहन कोत्री देने के बाद नाइ आम बचे हैं आपके पास नाई आम बचे होंगे
```

**metric**

```text
CER
```

**edits**

```text
12
```

**reference_units**

```text
54
```

**error_rate**

```text
0.2222222222222222
```

**ref**

```text
अरव के पास आपकी बहन को 3 देने के बाद 9 आम बचे हैं। आपके पास 9 आम बचे होंगे।
```

## Row 283: 08-bengali-t1

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/translation-relay-reply-08-bengali-t1-lfm-ben.wav](../../benchmarks/ten-scenario/audio/translation-relay-reply-08-bengali-t1-lfm-ben.wav) (10.660s)

**stage**

```text
reply-asr
```

**id**

```text
08-bengali-t1
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
translation-relay-reply-08-bengali-t1-lfm-ben.wav
```

**audio_seconds**

```text
10.66
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
6.478440259999843
```

**kind**

```text
relay-reply
```

**transcript**

```text
মিরা যে পাসটি বই কিনেছিল তার মধ্যে দুটি দিয়ে দেওয়ার পর তার কাছে তিনটি বই বাকি আছে আপনি পাসটি দিয়ে শুরু করেছিলেন আপনার বন্দুর জন্য দুটি কেটে ফেলেছেন তাই আপনি তিনটি রেখেছেন
```

**metric**

```text
CER
```

**edits**

```text
5
```

**reference_units**

```text
144
```

**error_rate**

```text
0.034722222222222224
```

**ref**

```text
মিরা যে পাঁচটি বই কিনেছিল তার মধ্যে দু'টি দিয়ে দেওয়ার পর তার কাছে তিনটি বই বাকি আছে। আপনি পাঁচটি দিয়ে শুরু করেছিলেন, আপনার বন্ধুর জন্য দুটি কেটে ফেলেছেন, তাই আপনি তিনটি রেখেছেন।
```

## Row 284: 07-hindi-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-phonon40hi-07-hindi-t1-lfm-actual.wav) (15.600s)

**stage**

```text
reply-asr
```

**id**

```text
07-hindi-t1-lfm-actual
```

**lang**

```text
hi
```

**status**

```text
ok
```

**audio**

```text
reply-tts-phonon40hi-07-hindi-t1-lfm-actual.wav
```

**audio_seconds**

```text
15.6
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
9.321226206999654
```

**kind**

```text
llm-tts
```

**transcript**

```text
आप एक तेज़ और स्वाभाविक वॉइस असिस्टंट हैं आपका नाम आरव है और आपका पसंदीदा रंग नीला है आपके पास एक आम है अगर आप तीन आम अपनी बहन को देते हैं तो बचे होंगे एक माइनस तीन बराबर माइनस दोग लेकिन आम की
```

**metric**

```text
CER
```

**edits**

```text
26
```

**reference_units**

```text
129
```

**error_rate**

```text
0.20155038759689922
```

**ref**

```text
आप एक तेज़ और स्वाभाविक वॉइस असिस्टेंट हैं। आपका नाम आरव है और आपका पसंदीदा रंग नीला है। आपके पास 1 आम है। अगर आप तीन आम अपनी बहन को देते हैं, तो बचे होंगे: 1 - 3 = -2 लेकिन आम की
```

## Row 285: 08-bengali-t1-lfm-actual

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-lfm-actual.wav](../../benchmarks/ten-scenario/audio/reply-tts-mms-ben-08-bengali-t1-lfm-actual.wav) (14.032s)

**stage**

```text
reply-asr
```

**id**

```text
08-bengali-t1-lfm-actual
```

**lang**

```text
bn
```

**status**

```text
ok
```

**audio**

```text
reply-tts-mms-ben-08-bengali-t1-lfm-actual.wav
```

**audio_seconds**

```text
14.032
```

**peak_rss_mib**

```text
1381.375
```

**model**

```text
omni
```

**seconds**

```text
2.698056068999904
```

**kind**

```text
llm-tts
```

**transcript**

```text
আপনি নিরা আপনি বডেছেন আপনি পাচটি বইকে নিচি এবং দূটি বই বন্ধুকে দিয়েছেন তাই আপনার কাছে এখনটি বই আছে এটি একটি সাধারণ ঘণনাক প্রথমতটি থাকরে দূটিব
```

**metric**

```text
CER
```

**edits**

```text
9
```

**reference_units**

```text
118
```

**error_rate**

```text
0.07627118644067797
```

**ref**

```text
আপনি মিরা। আপনি বলেছেন আপনি পাচটি বই কি নিছি এবং দূটি বই বন্ধুকে দিয়েছেন। তাই আপনার কাছে এখন ৬টি বই আছে। (এটি একটি সাধারণ গণনা: প্রথমত ৭টি থাকলে, দূটি ব
```

## Row 286: 01-support

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-01-support-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-01-support-mythos-native.wav) (24.573s)

**stage**

```text
conversation
```

**id**

```text
01-support
```

**audio**

```text
conversation-01-support-mythos-native.wav
```

**audio_seconds**

```text
24.573333333333334
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 287: 01-support

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-01-support-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-01-support-base-native.wav) (17.373s)

**stage**

```text
conversation
```

**id**

```text
01-support
```

**audio**

```text
conversation-01-support-base-native.wav
```

**audio_seconds**

```text
17.373333333333335
```

**model**

```text
base
```

**route**

```text
native
```

## Row 288: 01-support

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-01-support-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-01-support-lfm-native.wav) (22.333s)

**stage**

```text
conversation
```

**id**

```text
01-support
```

**audio**

```text
conversation-01-support-lfm-native.wav
```

**audio_seconds**

```text
22.333333333333332
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 289: 01-support

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-01-support-lfm-translated.wav](../../benchmarks/ten-scenario/audio/conversation-01-support-lfm-translated.wav) (26.713s)

**stage**

```text
conversation
```

**id**

```text
01-support
```

**audio**

```text
conversation-01-support-lfm-translated.wav
```

**audio_seconds**

```text
26.713333333333335
```

**model**

```text
lfm
```

**route**

```text
translated
```

## Row 290: 02-precision

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-02-precision-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-02-precision-mythos-native.wav) (13.053s)

**stage**

```text
conversation
```

**id**

```text
02-precision
```

**audio**

```text
conversation-02-precision-mythos-native.wav
```

**audio_seconds**

```text
13.053333333333333
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 291: 02-precision

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-02-precision-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-02-precision-base-native.wav) (18.173s)

**stage**

```text
conversation
```

**id**

```text
02-precision
```

**audio**

```text
conversation-02-precision-base-native.wav
```

**audio_seconds**

```text
18.173333333333332
```

**model**

```text
base
```

**route**

```text
native
```

## Row 292: 02-precision

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-02-precision-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-02-precision-lfm-native.wav) (18.893s)

**stage**

```text
conversation
```

**id**

```text
02-precision
```

**audio**

```text
conversation-02-precision-lfm-native.wav
```

**audio_seconds**

```text
18.893333333333334
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 293: 02-precision

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-02-precision-lfm-translated.wav](../../benchmarks/ten-scenario/audio/conversation-02-precision-lfm-translated.wav) (10.533s)

**stage**

```text
conversation
```

**id**

```text
02-precision
```

**audio**

```text
conversation-02-precision-lfm-translated.wav
```

**audio_seconds**

```text
10.533333333333333
```

**model**

```text
lfm
```

**route**

```text
translated
```

## Row 294: 03-horror

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-03-horror-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-03-horror-mythos-native.wav) (16.733s)

**stage**

```text
conversation
```

**id**

```text
03-horror
```

**audio**

```text
conversation-03-horror-mythos-native.wav
```

**audio_seconds**

```text
16.733333333333334
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 295: 03-horror

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-03-horror-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-03-horror-base-native.wav) (19.373s)

**stage**

```text
conversation
```

**id**

```text
03-horror
```

**audio**

```text
conversation-03-horror-base-native.wav
```

**audio_seconds**

```text
19.373333333333335
```

**model**

```text
base
```

**route**

```text
native
```

## Row 296: 03-horror

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-03-horror-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-03-horror-lfm-native.wav) (22.573s)

**stage**

```text
conversation
```

**id**

```text
03-horror
```

**audio**

```text
conversation-03-horror-lfm-native.wav
```

**audio_seconds**

```text
22.573333333333334
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 297: 03-horror

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-03-horror-lfm-translated.wav](../../benchmarks/ten-scenario/audio/conversation-03-horror-lfm-translated.wav) (21.833s)

**stage**

```text
conversation
```

**id**

```text
03-horror
```

**audio**

```text
conversation-03-horror-lfm-translated.wav
```

**audio_seconds**

```text
21.833333333333332
```

**model**

```text
lfm
```

**route**

```text
translated
```

## Row 298: 04-reasoning

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-04-reasoning-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-04-reasoning-mythos-native.wav) (16.973s)

**stage**

```text
conversation
```

**id**

```text
04-reasoning
```

**audio**

```text
conversation-04-reasoning-mythos-native.wav
```

**audio_seconds**

```text
16.973333333333333
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 299: 04-reasoning

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-04-reasoning-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-04-reasoning-base-native.wav) (11.293s)

**stage**

```text
conversation
```

**id**

```text
04-reasoning
```

**audio**

```text
conversation-04-reasoning-base-native.wav
```

**audio_seconds**

```text
11.293333333333333
```

**model**

```text
base
```

**route**

```text
native
```

## Row 300: 04-reasoning

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-04-reasoning-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-04-reasoning-lfm-native.wav) (16.173s)

**stage**

```text
conversation
```

**id**

```text
04-reasoning
```

**audio**

```text
conversation-04-reasoning-lfm-native.wav
```

**audio_seconds**

```text
16.173333333333332
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 301: 04-reasoning

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-04-reasoning-lfm-translated.wav](../../benchmarks/ten-scenario/audio/conversation-04-reasoning-lfm-translated.wav) (13.213s)

**stage**

```text
conversation
```

**id**

```text
04-reasoning
```

**audio**

```text
conversation-04-reasoning-lfm-translated.wav
```

**audio_seconds**

```text
13.213333333333333
```

**model**

```text
lfm
```

**route**

```text
translated
```

## Row 302: 05-noisy-call

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-05-noisy-call-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-05-noisy-call-mythos-native.wav) (11.213s)

**stage**

```text
conversation
```

**id**

```text
05-noisy-call
```

**audio**

```text
conversation-05-noisy-call-mythos-native.wav
```

**audio_seconds**

```text
11.213333333333333
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 303: 05-noisy-call

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-05-noisy-call-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-05-noisy-call-base-native.wav) (10.653s)

**stage**

```text
conversation
```

**id**

```text
05-noisy-call
```

**audio**

```text
conversation-05-noisy-call-base-native.wav
```

**audio_seconds**

```text
10.653333333333334
```

**model**

```text
base
```

**route**

```text
native
```

## Row 304: 05-noisy-call

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-05-noisy-call-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-05-noisy-call-lfm-native.wav) (12.813s)

**stage**

```text
conversation
```

**id**

```text
05-noisy-call
```

**audio**

```text
conversation-05-noisy-call-lfm-native.wav
```

**audio_seconds**

```text
12.813333333333333
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 305: 05-noisy-call

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-05-noisy-call-lfm-translated.wav](../../benchmarks/ten-scenario/audio/conversation-05-noisy-call-lfm-translated.wav) (13.413s)

**stage**

```text
conversation
```

**id**

```text
05-noisy-call
```

**audio**

```text
conversation-05-noisy-call-lfm-translated.wav
```

**audio_seconds**

```text
13.413333333333334
```

**model**

```text
lfm
```

**route**

```text
translated
```

## Row 306: 06-memory

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-06-memory-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-06-memory-mythos-native.wav) (16.440s)

**stage**

```text
conversation
```

**id**

```text
06-memory
```

**audio**

```text
conversation-06-memory-mythos-native.wav
```

**audio_seconds**

```text
16.44
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 307: 06-memory

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-06-memory-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-06-memory-base-native.wav) (17.720s)

**stage**

```text
conversation
```

**id**

```text
06-memory
```

**audio**

```text
conversation-06-memory-base-native.wav
```

**audio_seconds**

```text
17.72
```

**model**

```text
base
```

**route**

```text
native
```

## Row 308: 06-memory

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-06-memory-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-06-memory-lfm-native.wav) (19.880s)

**stage**

```text
conversation
```

**id**

```text
06-memory
```

**audio**

```text
conversation-06-memory-lfm-native.wav
```

**audio_seconds**

```text
19.88
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 309: 06-memory

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-06-memory-lfm-translated.wav](../../benchmarks/ten-scenario/audio/conversation-06-memory-lfm-translated.wav) (21.500s)

**stage**

```text
conversation
```

**id**

```text
06-memory
```

**audio**

```text
conversation-06-memory-lfm-translated.wav
```

**audio_seconds**

```text
21.5
```

**model**

```text
lfm
```

**route**

```text
translated
```

## Row 310: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-mythos-native.wav) (21.773s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-mythos-native.wav
```

**audio_seconds**

```text
21.773333333333333
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 311: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-mythos-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-mythos-english-relay.wav) (10.373s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-mythos-english-relay.wav
```

**audio_seconds**

```text
10.373333333333333
```

**model**

```text
mythos
```

**route**

```text
english-relay
```

## Row 312: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-base-native.wav) (12.493s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-base-native.wav
```

**audio_seconds**

```text
12.493333333333334
```

**model**

```text
base
```

**route**

```text
native
```

## Row 313: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-base-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-base-english-relay.wav) (10.373s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-base-english-relay.wav
```

**audio_seconds**

```text
10.373333333333333
```

**model**

```text
base
```

**route**

```text
english-relay
```

## Row 314: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-lfm-native.wav) (23.613s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-lfm-native.wav
```

**audio_seconds**

```text
23.613333333333333
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 315: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-lfm-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-lfm-english-relay.wav) (12.293s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-lfm-english-relay.wav
```

**audio_seconds**

```text
12.293333333333333
```

**model**

```text
lfm
```

**route**

```text
english-relay
```

## Row 316: 07-hindi

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-07-hindi-lfm-native-relay.wav](../../benchmarks/ten-scenario/audio/conversation-07-hindi-lfm-native-relay.wav) (13.913s)

**stage**

```text
conversation
```

**id**

```text
07-hindi
```

**audio**

```text
conversation-07-hindi-lfm-native-relay.wav
```

**audio_seconds**

```text
13.913333333333334
```

**model**

```text
lfm
```

**route**

```text
native-relay
```

## Row 317: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-mythos-native.wav) (21.709s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-mythos-native.wav
```

**audio_seconds**

```text
21.709333333333333
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 318: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-mythos-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-mythos-english-relay.wav) (7.413s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-mythos-english-relay.wav
```

**audio_seconds**

```text
7.413333333333333
```

**model**

```text
mythos
```

**route**

```text
english-relay
```

## Row 319: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-base-native.wav) (19.085s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-base-native.wav
```

**audio_seconds**

```text
19.085333333333335
```

**model**

```text
base
```

**route**

```text
native
```

## Row 320: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-base-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-base-english-relay.wav) (7.413s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-base-english-relay.wav
```

**audio_seconds**

```text
7.413333333333333
```

**model**

```text
base
```

**route**

```text
english-relay
```

## Row 321: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-lfm-native.wav) (24.685s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-lfm-native.wav
```

**audio_seconds**

```text
24.685333333333332
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 322: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-lfm-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-lfm-english-relay.wav) (13.093s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-lfm-english-relay.wav
```

**audio_seconds**

```text
13.093333333333334
```

**model**

```text
lfm
```

**route**

```text
english-relay
```

## Row 323: 08-bengali

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-08-bengali-lfm-native-relay.wav](../../benchmarks/ten-scenario/audio/conversation-08-bengali-lfm-native-relay.wav) (21.313s)

**stage**

```text
conversation
```

**id**

```text
08-bengali
```

**audio**

```text
conversation-08-bengali-lfm-native-relay.wav
```

**audio_seconds**

```text
21.313333333333333
```

**model**

```text
lfm
```

**route**

```text
native-relay
```

## Row 324: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-mythos-native.wav) (31.117s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-mythos-native.wav
```

**audio_seconds**

```text
31.117333333333335
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 325: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-mythos-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-mythos-english-relay.wav) (9.973s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-mythos-english-relay.wav
```

**audio_seconds**

```text
9.973333333333333
```

**model**

```text
mythos
```

**route**

```text
english-relay
```

## Row 326: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-base-native.wav) (21.901s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-base-native.wav
```

**audio_seconds**

```text
21.901333333333334
```

**model**

```text
base
```

**route**

```text
native
```

## Row 327: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-base-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-base-english-relay.wav) (10.613s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-base-english-relay.wav
```

**audio_seconds**

```text
10.613333333333333
```

**model**

```text
base
```

**route**

```text
english-relay
```

## Row 328: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-lfm-native.wav) (22.941s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-lfm-native.wav
```

**audio_seconds**

```text
22.941333333333333
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 329: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-lfm-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-lfm-english-relay.wav) (13.733s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-lfm-english-relay.wav
```

**audio_seconds**

```text
13.733333333333333
```

**model**

```text
lfm
```

**route**

```text
english-relay
```

## Row 330: 09-spanish

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-09-spanish-lfm-native-relay.wav](../../benchmarks/ten-scenario/audio/conversation-09-spanish-lfm-native-relay.wav) (15.301s)

**stage**

```text
conversation
```

**id**

```text
09-spanish
```

**audio**

```text
conversation-09-spanish-lfm-native-relay.wav
```

**audio_seconds**

```text
15.301333333333334
```

**model**

```text
lfm
```

**route**

```text
native-relay
```

## Row 331: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-mythos-native.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-mythos-native.wav) (24.397s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-mythos-native.wav
```

**audio_seconds**

```text
24.397333333333332
```

**model**

```text
mythos
```

**route**

```text
native
```

## Row 332: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-mythos-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-mythos-english-relay.wav) (13.613s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-mythos-english-relay.wav
```

**audio_seconds**

```text
13.613333333333333
```

**model**

```text
mythos
```

**route**

```text
english-relay
```

## Row 333: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-base-native.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-base-native.wav) (14.301s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-base-native.wav
```

**audio_seconds**

```text
14.301333333333334
```

**model**

```text
base
```

**route**

```text
native
```

## Row 334: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-base-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-base-english-relay.wav) (13.613s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-base-english-relay.wav
```

**audio_seconds**

```text
13.613333333333333
```

**model**

```text
base
```

**route**

```text
english-relay
```

## Row 335: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-lfm-native.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-lfm-native.wav) (22.829s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-lfm-native.wav
```

**audio_seconds**

```text
22.829333333333334
```

**model**

```text
lfm
```

**route**

```text
native
```

## Row 336: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-lfm-english-relay.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-lfm-english-relay.wav) (19.213s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-lfm-english-relay.wav
```

**audio_seconds**

```text
19.213333333333335
```

**model**

```text
lfm
```

**route**

```text
english-relay
```

## Row 337: 10-french

Audio path candidates (hash-linked where the recorded hash exists):
- [benchmarks/ten-scenario/audio/conversation-10-french-lfm-native-relay.wav](../../benchmarks/ten-scenario/audio/conversation-10-french-lfm-native-relay.wav) (17.417s)

**stage**

```text
conversation
```

**id**

```text
10-french
```

**audio**

```text
conversation-10-french-lfm-native-relay.wav
```

**audio_seconds**

```text
17.417333333333332
```

**model**

```text
lfm
```

**route**

```text
native-relay
```

