# English, Hindi and Bengali speech translation tests

Three original two-minute conversations with 4 exchanges each. Every raw model output is preserved in the evidence. If a direct translation emits the wrong script, the conversation montage uses a successfully generated English-pivot or text-to-speech fallback when available. No model text is silently replaced with an authored translation. User prompts and fictional scenario facts were authored by Dot; actual Mythos answers, Seamless speech and Cohere/Omni readbacks were generated locally. No real transactions or live microphone. The two-minute durations are edited montages, not inference performance. Cohere Nano does NOT support Hindi/Bengali natively; for those direct ASR/readbacks we use OmniASR. English relay uses Cohere Nano. Native LLM comparisons use direct OmniASR transcripts; answers are diagnostic text, not used in the main recordings.

## Science tutoring and exact decimals

Audio 01-english-hindi-science-2min.wav: exact 120.000 seconds. Natural 143.02s, tempo 1.192x. Four exchanges. Selected audio IDs and approximate timestamps are recorded in the metadata and below. Voice source: English and Hindi Phonon 40M; Bengali MMS-TTS; English reply Phonon 40M Maeve; translated audio from Seamless.

Montage selection: 0.0s 01-english-hindi-science-1-source, 7.1s 01-english-hindi-science-1-direct, 14.8s 01-english-hindi-science-1-reply-en, 26.1s 01-english-hindi-science-1-reply-hi, 38.2s 01-english-hindi-science-2-source, 45.7s 01-english-hindi-science-2-direct, 53.6s 01-english-hindi-science-2-reply-en, 60.1s 01-english-hindi-science-2-reply-hi-fallback, 64.2s 01-english-hindi-science-3-source, 69.5s 01-english-hindi-science-3-direct, 77.1s 01-english-hindi-science-3-reply-en, 84.4s 01-english-hindi-science-3-reply-hi, 92.9s 01-english-hindi-science-4-source, 99.5s 01-english-hindi-science-4-direct, 108.0s 01-english-hindi-science-4-reply-en, 114.5s 01-english-hindi-science-4-reply-hi

### Exchange 1
Intended source: Hello, my name is Riya. Why is it winter in the northern hemisphere when the southern hemisphere is experiencing summer? Explain it as if I am a beginner.

Reference English / expected content: Hello, my name is Riya. Why is it winter in the northern hemisphere when the southern hemisphere is experiencing summer? Explain it as if I am a beginner.

**source** (Phonon40M-en-Easton; 1.144s)

Hello, my name is Riya. Why is it winter in the northern hemisphere when the southern hemisphere is experiencing summer? Explain it as if I am a beginner.

Raw audio duration: 8.080s

**source-asr** (Cohere Nano BF16; 1.054s)

Hello, my name is Rhea. Why is it winter in the Northern Hemisphere when the Southern Hemisphere is experiencing summer? Explain it as if I am a beginner.

**direct** (SeamlessM4T-v2-Large-BF16; 6.939s)

हैलो मेरा नाम रिया है क्यों उत्तरी गोलार्ध में सर्दी है जब दक्षिणी गोलार्ध गर्मियों का अनुभव कर रहा है इसे समझाओ जैसे मैं एक नौसिखिया हूँ

Raw audio duration: 8.700s

**direct-asr** (OmniASR CTC 300M BF16; 1.258s)

हैलो मेरा नाम रिया है क्यों उत्तरी गोलार्द में सर्दी है जब दक्षणी गोलार्द गर्मियों का अनुभव कर रहा है इसे समझाओं जैसे मैं एक नौसिखिया हूँ

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.005s)

The Earth spins on its axis, so different parts of the planet get different amounts of sunlight. The Northern Hemisphere is tilted toward the sun, making it summer. The Southern Hemisphere is tilted away, making it winter.

Actual LLM input: Hello, my name is Rhea. Why is it winter in the Northern Hemisphere when the Southern Hemisphere is experiencing summer? Explain it as if I am a beginner.

**reply-en** (Phonon40M-en-Maeve; 2.467s)

The Earth spins on its axis, so different parts of the planet get different amounts of sunlight. The Northern Hemisphere is tilted toward the sun, making it summer. The Southern Hemisphere is tilted away, making it winter.

Raw audio duration: 13.120s

**reply-hi** (SeamlessM4T-v2-Large-BF16; 12.797s)

पृथ्वी अपने अक्ष पर घूमती है इसलिए ग्रह के अलग अलग भागों को अलग अलग मात्रा में सूर्य प्रकाश मिलता है उत्तरी गोलार्ध सूर्य की ओर झुका हुआ है जिससे यह ग्रीष्मकाल होता है दक्षिणी गोलार्ध दूर झुका हुआ होता है जिससे यह शीतकाल होता है

Raw audio duration: 14.040s

**reply-en-asr** (Cohere Nano BF16; 1.587s)

The Earth spins on its axis, so different parts of the planet get different amounts of sunlight. The northern hemisphere is tilted toward the Sun, making it summer. The southern hemisphere is tilted away, making it winter.

**reply-hi-asr** (OmniASR CTC 300M BF16; 1.431s)

पृथ्वी अपने अक्ष पर घूमती है इसलिए ग्रह के अलग-अलग भागों को अलग अलग मात्रा में सूरी प्रकाश मिलता है उत्तरी गोलार्द सूरी की और जुका हुआ है जिससे यह गृश्म काल होता है दक्षिनी गोलार्द दूर जुका हुआ होता है जिससे यह सितकाल होता है

### Exchange 2
Intended source: My science notes show two measurements, zero point zero zero three millimeters and zero point zero three millimeters. Which one is smaller, and by what factor?

Reference English / expected content: Compare 0.003 millimeters and 0.03 millimeters; the first is ten times smaller.

**source** (Phonon40M-en-Easton; 1.037s)

My science notes show two measurements, zero point zero zero three millimeters and zero point zero three millimeters. Which one is smaller, and by what factor?

Raw audio duration: 8.560s

**source-asr** (Cohere Nano BF16; 0.830s)

My science notes show two measurements 0.003 millimeters and 0.03 millimeters. Which one is smaller, and by what factor?

**direct** (SeamlessM4T-v2-Large-BF16; 7.047s)

मेरे विज्ञान नोट्स में दो माप दिखाए गए हैं, शून्य बिंदु शून्य बिंदु तीन मिलीमीटर और शून्य बिंदु शून्य तीन मिलीमीटर, कौन सा छोटा है और किस कारक से?

Raw audio duration: 8.960s

**direct-asr** (OmniASR CTC 300M BF16; 1.004s)

मेरे विज्ञान नोट्स में दो माप दिखाए गए हैं शुने बिंधू सून बिंधू तीन मिलीमीटर और सुने बिंधू सुन तीन मिलीमीटर कौन सा छोटा है और किस कारक से

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 1.400s)

0.003 millimeters is smaller. It is 10 times smaller than 0.03 millimeters.

Actual LLM input: My science notes show two measurements 0.003 millimeters and 0.03 millimeters. Which one is smaller, and by what factor?

**reply-en** (Phonon40M-en-Maeve; 1.399s)

zero point zero zero three millimeters is smaller. It is 10 times smaller than zero point zero three millimeters.

Raw audio duration: 7.360s

Model raw: 0.003 millimeters is smaller. It is 10 times smaller than 0.03 millimeters.

**reply-hi** (SeamlessM4T-v2-Large-BF16; 5.727s)

Zero point zero zero three millimeters is smaller. It is ten times smaller than zero point zero three millimeters.

Raw audio duration: 6.560s

**reply-en-asr** (Cohere Nano BF16; 0.532s)

0.003 millimeters is smaller. It is 10 times smaller than 0.03 millimeters.

**reply-hi-asr** (OmniASR CTC 300M BF16; 0.863s)

0.003 mmter is smaller it is then time smaller than 0.03 mm

**reply-hi-fallback** (SeamlessM4T-v2-Large-BF16; 2.534s)

0.003 मिमी छोटा है। यह 0.03 मिमी से 10 गुना छोटा है।

Raw audio duration: 4.460s

**reply-hi-fallback-asr** (OmniASR CTC 300M BF16; 0.460s)

अंतान 3्री मिमी छोटा है या कब्त 3्री मिमी से धेन गुना छोटा है

### Exchange 3
Intended source: Now explain where a green plant gets the carbon in its sugar, and how sunlight and water help it make that sugar.

Reference English / expected content: Explain carbon dioxide, light energy and water in photosynthesis.

**source** (Phonon40M-en-Easton; 0.742s)

Now explain where a green plant gets the carbon in its sugar, and how sunlight and water help it make that sugar.

Raw audio duration: 6.000s

**source-asr** (Cohere Nano BF16; 0.562s)

Now, explain where a green plant gets the carbon in its sugar and how sunlight and water help it make that sugar.

**direct** (SeamlessM4T-v2-Large-BF16; 5.908s)

अब समझाओ कि हरे पौधे को अपनी चीनी में कार्बन कहाँ से मिलता है और सूरज की रोशनी और पानी कैसे उस चीनी को बनाने में मदद करते हैं।

Raw audio duration: 8.580s

**direct-asr** (OmniASR CTC 300M BF16; 0.882s)

अब समझाओं कि हरे पौधे को अपनी चिनी में कार्बन कहा से मिलता है और सुरज की रोशनी और पानी कैसे उस चिनी को बनाने में मदद करते हैं

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 1.101s)

Sunlight provides the energy to convert water into sugar. Water acts as a carrier, carrying carbon dioxide from the soil to the plant.

Actual LLM input: Now, explain where a green plant gets the carbon in its sugar and how sunlight and water help it make that sugar.

**reply-en** (Phonon40M-en-Maeve; 1.196s)

Sunlight provides the energy to convert water into sugar. Water acts as a carrier, carrying carbon dioxide from the soil to the plant.

Raw audio duration: 8.320s

**reply-hi** (SeamlessM4T-v2-Large-BF16; 7.632s)

सूर्य का प्रकाश पानी को चीनी में बदलने के लिए ऊर्जा प्रदान करता है। पानी एक वाहक के रूप में कार्य करता है, जो मिट्टी से कार्बन डाइऑक्साइड को पौधे में ले जाता है।

Raw audio duration: 9.800s

**reply-en-asr** (Cohere Nano BF16; 0.616s)

Sunlight provides the energy to convert water into sugar. Water acts as a carrier, carrying carbon dioxide from the soil to the plant.

**reply-hi-asr** (OmniASR CTC 300M BF16; 1.326s)

सूरीका प्रकास पानी को चीनी में बदलने के लिए ऊर्जा प्रदान करता है पानी एक वहक के रूप में कारय करता है जो मिट्टी से कार्वन डायोकसाइट को बौधे मिले जाता है

### Exchange 4
Intended source: Before we finish, can you remember my name and repeat both measurements from our earlier conversation? Please do not change any of the digits.

Reference English / expected content: Name Riya; repeat 0.003 and 0.03 millimeters exactly.

**source** (Phonon40M-en-Easton; 0.914s)

Before we finish, can you remember my name and repeat both measurements from our earlier conversation? Please do not change any of the digits.

Raw audio duration: 7.360s

**source-asr** (Cohere Nano BF16; 0.696s)

Before we finish, can you remember my name and repeat both measurements from our earlier conversation? Please do not change any of the digits.

**direct** (SeamlessM4T-v2-Large-BF16; 6.670s)

इससे पहले कि हम समाप्त करें, क्या आप मेरा नाम याद कर सकते हैं और हमारी पहले की बातचीत के दोनों मापों को दोहरा सकते हैं? कृपया किसी भी अंक को न बदलें।

Raw audio duration: 9.760s

**direct-asr** (OmniASR CTC 300M BF16; 1.059s)

इससे पहले कि हम समाप्त करें क्या आप में रनाम याद कर सकते हैं और हमारी पहले की बातचित के दोनों मापों को दोहरा सकते हैं किरपिया किसी भी अंग को न बदले

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 0.954s)

Hello, Rhea. Remember your measurements: 0.003 mm and 0.03 mm.

Actual LLM input: Before we finish, can you remember my name and repeat both measurements from our earlier conversation? Please do not change any of the digits.

**reply-en** (Phonon40M-en-Maeve; 0.951s)

Hello, Rhea. Remember your measurements: zero point zero zero three millimeters and zero point zero three millimeters.

Raw audio duration: 7.360s

Model raw: Hello, Rhea. Remember your measurements: 0.003 mm and 0.03 mm.

**reply-hi** (SeamlessM4T-v2-Large-BF16; 5.282s)

हैलो री, अपने माप याद रखेंः शून्य बिंदु शून्य बिंदु तीन मिलीमीटर और शून्य बिंदु शून्य तीन मिलीमीटर।

Raw audio duration: 6.560s

**reply-en-asr** (Cohere Nano BF16; 0.425s)

Hello, Re. Remember your measurements 0.003, mm, and 0.03, mm.

**reply-hi-asr** (OmniASR CTC 300M BF16; 0.678s)

हैलोरी अपने माप याद रखेना सुनीबिंदू सुनी बिंधू तीन मिलीमीटर और सुनी बिंदू सून तीन मिलीमीटर

Measured model inference totals (excluding setup): source 4 calls / 3.84s, readback 17 calls / 15.26s, incoming 4 calls / 26.56s, llm 4 calls / 5.46s, reply-tts 4 calls / 6.01s, outgoing 4 calls / 31.44s, repair 1 calls / 2.53s

## Fictional library visit, time, price and memory

Audio 02-bengali-english-library-2min.wav: exact 120.000 seconds. Natural 123.68s, tempo 1.031x. Four exchanges. Selected audio IDs and approximate timestamps are recorded in the metadata and below. Voice source: English and Hindi Phonon 40M; Bengali MMS-TTS; English reply Phonon 40M Maeve; translated audio from Seamless.

Montage selection: 0.0s 02-bengali-english-library-1-source, 12.6s 02-bengali-english-library-1-direct, 20.2s 02-bengali-english-library-1-reply-en, 27.0s 02-bengali-english-library-1-reply-bn, 33.8s 02-bengali-english-library-2-source, 44.9s 02-bengali-english-library-2-direct, 51.1s 02-bengali-english-library-2-reply-en, 57.0s 02-bengali-english-library-2-reply-bn, 61.4s 02-bengali-english-library-3-source, 72.8s 02-bengali-english-library-3-direct, 79.4s 02-bengali-english-library-3-reply-en, 85.4s 02-bengali-english-library-3-reply-bn, 91.4s 02-bengali-english-library-4-source, 103.5s 02-bengali-english-library-4-direct, 110.2s 02-bengali-english-library-4-reply-en, 115.3s 02-bengali-english-library-4-reply-bn

### Exchange 1
Intended source: নমস্কার, আমার নাম মীরা। আমি আগামী শনিবার গ্রন্থাগারে যেতে চাই। কখন গ্রন্থাগার খুলবে এবং সেখানে শান্তভাবে বসে বই পড়ার কোনো জায়গা আছে কি?

Reference English / expected content: Hello, my name is Meera. I want to visit the library next Saturday. When does it open, and is there somewhere quiet to read?

**source** (MMS-TTS-ben; 2.891s)

নমস্কার, আমার নাম মীরা। আমি আগামী শনিবার গ্রন্থাগারে যেতে চাই। কখন গ্রন্থাগার খুলবে এবং সেখানে শান্তভাবে বসে বই পড়ার কোনো জায়গা আছে কি?

Raw audio duration: 12.624s

**source-asr** (OmniASR CTC 300M BF16; 1.334s)

নমস্কার আমার নাম নিরা আমি আদামী সনীবার গ্রন্থাদবারে যেতে চাই কখন গ্রন্থাদার খুলবে এবং সেখানে সান্তভাবে বসে বই পড়ার কোন যায় গেআছে কি

**direct** (SeamlessM4T-v2-Large-BF16; 8.707s)

Hi, my name is Neera. I want to go to the library on Saturday. When will the library open? And is there a quiet place to sit and read?

Raw audio duration: 7.420s

**direct-asr** (Cohere Nano BF16; 0.938s)

Hi, my name is Nira. I want to go to the library on Saturday. When will the library open? And is there a quiet place to sit and read?

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 1.427s)

Hello Nira, the library opens at nine and closes at four. You can sit quietly in the ground floor room.

Actual LLM input: Hi, my name is Nira. I want to go to the library on Saturday. When will the library open? And is there a quiet place to sit and read?

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.424s)

আমি নিরার নমস্কার। গ্রেডবোর্ডের খোলা সন্ধ্যা ৯টা। সাধারণ মিসিউর ৮০ টাকা। স্নেহের মিসিউর ৫০ টাকা।

Actual LLM input: নমস্কার আমার নাম নিরা আমি আদামী সনীবার গ্রন্থাদবারে যেতে চাই কখন গ্রন্থাদার খুলবে এবং সেখানে সান্তভাবে বসে বই পড়ার কোন যায় গেআছে কি

**reply-en** (Phonon40M-en-Maeve; 0.787s)

Hello Nira, the library opens at nine and closes at four. You can sit quietly in the ground floor room.

Raw audio duration: 6.560s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 6.074s)

হ্যালো, নিরা, লাইব্রেরি ৯টায় খোলা হয় আর ৪টায় বন্ধ হয়। তুমি নীরবে বসে থাকতে পারো গ্রাউন্ড ফ্লোর রুমে।

Raw audio duration: 6.620s

**reply-en-asr** (Cohere Nano BF16; 0.493s)

Hello, Nira. The library opens at 9 and closes at 4. You can sit quietly in the ground floor room.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.618s)

হেল নিরা লাইব্রেরি নয়টাই খোলা হয় আর চটায় বন্দ হয় তুমি নিরবে বোসে থাকতে পারো গ্রাউন্ড ফ্লোর রূমে

### Exchange 2
Intended source: আমি একজন শিক্ষার্থী। সাধারণ সদস্যপদ এবং শিক্ষার্থীদের সদস্যপদের দামের মধ্যে কত টাকা পার্থক্য? শিক্ষার্থীর পরিচয়পত্র সঙ্গে আনতে হবে কি?

Reference English / expected content: I am a student. What is the price difference between regular and student membership? Must I bring student identification?

**source** (MMS-TTS-ben; 2.623s)

আমি একজন শিক্ষার্থী। সাধারণ সদস্যপদ এবং শিক্ষার্থীদের সদস্যপদের দামের মধ্যে কত টাকা পার্থক্য? শিক্ষার্থীর পরিচয়পত্র সঙ্গে আনতে হবে কি?

Raw audio duration: 11.088s

**source-asr** (OmniASR CTC 300M BF16; 1.169s)

আমি একজন শিক্ষার্থী সাধারণ সদস্যপদ এবং শিক্ষার্থীদের সদস্যপদের দামের মধ্যে কত তাকা পার্থক্য শিক্ষার্থীর পরিচে় পথ্থ সঙ্গে আন্তে হবে কি

**direct** (SeamlessM4T-v2-Large-BF16; 7.226s)

I am a student, how much difference between the price of a regular membership and the price of a student's membership card?

Raw audio duration: 5.940s

**direct-asr** (Cohere Nano BF16; 0.539s)

I am a student. How much difference between the price of a regular membership and the price of a student's membership card?

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 0.978s)

Regular membership costs eighty rupees, while student membership costs fifty rupees.

Actual LLM input: I am a student. How much difference between the price of a regular membership and the price of a student's membership card?

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.066s)

আমি নিরার নমস্কার। গ্রেডবোর্ডের খোলা সন্ধ্যা ৮০ টাকা। স্নেহের মিসিউর ৫০ টাকা।

Actual LLM input: আমি একজন শিক্ষার্থী সাধারণ সদস্যপদ এবং শিক্ষার্থীদের সদস্যপদের দামের মধ্যে কত তাকা পার্থক্য শিক্ষার্থীর পরিচে় পথ্থ সঙ্গে আন্তে হবে কি

**reply-en** (Phonon40M-en-Maeve; 0.745s)

Regular membership costs eighty rupees, while student membership costs fifty rupees.

Raw audio duration: 5.680s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 4.450s)

নিয়মিত সদস্যপদ ৮০ রুপি, ছাত্র সদস্যপদ ৫০ রুপি।

Raw audio duration: 4.120s

**reply-en-asr** (Cohere Nano BF16; 0.411s)

Regular membership costs 80 rupees, while student membership costs 50 rupees.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.379s)

নিয়মিত সদস্যপদ আে রূপি ছাত্র সদস্যপদ পাস রূপি

### Exchange 3
Intended source: আমার দিদি হুইলচেয়ার ব্যবহার করেন। তিনি আমাদের সঙ্গে আসবেন। সহজে প্রবেশ করার জন্য কোন দরজা ব্যবহার করা উচিত এবং কোথায় সাহায্য চাইতে পারি?

Reference English / expected content: My older sister uses a wheelchair. Which accessible entrance should we use and where can we ask for help?

**source** (MMS-TTS-ben; 2.557s)

আমার দিদি হুইলচেয়ার ব্যবহার করেন। তিনি আমাদের সঙ্গে আসবেন। সহজে প্রবেশ করার জন্য কোন দরজা ব্যবহার করা উচিত এবং কোথায় সাহায্য চাইতে পারি?

Raw audio duration: 11.424s

**source-asr** (OmniASR CTC 300M BF16; 1.148s)

আমার দ্বিদি হুরিজের ব্যবহার করেন তিনি আমাদের সমগে কাসবেন সহলে প্রবেশ করার জন্য কোন দরজা ব্যবহার করা উচিত এবং কোথায় সাহায্য চাইতে পারি

**direct** (SeamlessM4T-v2-Large-BF16; 7.292s)

My sister uses a whistle. She will come with us. Which door should be used to get in easily and where can I ask for help?

Raw audio duration: 6.360s

**direct-asr** (Cohere Nano BF16; 0.617s)

My sister uses a whistle. She will come with us. Which door should be used to get in easily, and where can I ask for help?

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 0.919s)

The accessible entrance is beside the garden. You can ask for help in the quiet ground floor room.

Actual LLM input: My sister uses a whistle. She will come with us. Which door should be used to get in easily, and where can I ask for help?

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.209s)

আমি নিরার নমস্কার। গ্রেডবোর্ডের খোলার সন্ধ্যা ৮০ টাকা। স্নেহের মিসিউর ৫০ টাকা।

Actual LLM input: আমার দ্বিদি হুরিজের ব্যবহার করেন তিনি আমাদের সমগে কাসবেন সহলে প্রবেশ করার জন্য কোন দরজা ব্যবহার করা উচিত এবং কোথায় সাহায্য চাইতে পারি

**reply-en** (Phonon40M-en-Maeve; 0.710s)

The accessible entrance is beside the garden. You can ask for help in the quiet ground floor room.

Raw audio duration: 5.760s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 4.989s)

প্রবেশদ্বারটি বাগানের পাশেই। আপনি নীরব গ্রাউন্ড ফ্লোর রুমে সাহায্যের জন্য জিজ্ঞাসা করতে পারেন।

Raw audio duration: 5.840s

**reply-en-asr** (Cohere Nano BF16; 0.432s)

The accessible entrance is beside the garden. You can ask for help in the quiet ground floor room.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.529s)

প্রবেশদারটি বাগানের পাশেই আপনি নিরোগ গ্রাউন্ড ফ্লোর রুমে সাহাজের জন্য জিজ্ঞাসা করতে পারেন

### Exchange 4
Intended source: ধন্যবাদ। যাওয়ার আগে আমার নাম, শনিবার গ্রন্থাগার খোলার সময় এবং শিক্ষার্থীদের সদস্যপদের দাম আবার বলুন। আমি ঠিকভাবে মনে রাখতে চাই।

Reference English / expected content: Repeat my name, Saturday opening time, and student membership price. Meera, 9 AM, 50 rupees.

**source** (MMS-TTS-ben; 2.597s)

ধন্যবাদ। যাওয়ার আগে আমার নাম, শনিবার গ্রন্থাগার খোলার সময় এবং শিক্ষার্থীদের সদস্যপদের দাম আবার বলুন। আমি ঠিকভাবে মনে রাখতে চাই।

Raw audio duration: 12.064s

**source-asr** (OmniASR CTC 300M BF16; 1.306s)

ধর্যবাদ যাওয়ার আগে আমার নাম সনীবার গ্রন্থাকার কোণার সময় এবং শিক্ষার্থীদের সদস্যপদের দাম আবার বলুন আমি ঠিকভাবে মনে রাখতে চাই

**direct** (SeamlessM4T-v2-Large-BF16; 6.814s)

Before you go, please tell me my name, the time of opening the library on Saturday and the price of the students' membership.

Raw audio duration: 6.440s

**direct-asr** (Cohere Nano BF16; 0.651s)

Before you go, please tell me my name, the time of opening the library on Saturday, and the price of the student's membership.

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 0.781s)

Please tell me your name, the opening time, and the student membership price.

Actual LLM input: Before you go, please tell me my name, the time of opening the library on Saturday, and the price of the student's membership.

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.561s)

আমি নিরার নমস্কার। গ্রেডবোর্ডের খোলার সন্ধ্যা ৮০ টাকা। স্নেহের মিসিউর ৫০ টাকা।

Actual LLM input: ধর্যবাদ যাওয়ার আগে আমার নাম সনীবার গ্রন্থাকার কোণার সময় এবং শিক্ষার্থীদের সদস্যপদের দাম আবার বলুন আমি ঠিকভাবে মনে রাখতে চাই

**reply-en** (Phonon40M-en-Maeve; 0.652s)

Please tell me your name, the opening time, and the student membership price.

Raw audio duration: 4.880s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 3.883s)

দয়া করে আমাকে আপনার নাম, খোলার সময় এবং ছাত্র সদস্যপদ মূল্য বলুন।

Raw audio duration: 4.860s

**reply-en-asr** (Cohere Nano BF16; 0.365s)

Please tell me your name, the opening time, and the student membership price.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.430s)

দয় করে আমাকে আপনার নাম কোলার সময় এবং ছাত্র সদস্যবোদ মূল্য বলুন

Measured model inference totals (excluding setup): source 4 calls / 10.67s, readback 16 calls / 11.36s, incoming 4 calls / 30.04s, llm 8 calls / 13.37s, reply-tts 4 calls / 2.89s, outgoing 4 calls / 19.40s

## Hindi customer and Bengali shopkeeper, arithmetic and recall

Audio 03-hindi-bengali-shop-2min.wav: exact 120.000 seconds. Natural 134.00s, tempo 1.117x. Four exchanges. Selected audio IDs and approximate timestamps are recorded in the metadata and below. Voice source: English and Hindi Phonon 40M; Bengali MMS-TTS; English reply Phonon 40M Maeve; translated audio from Seamless.

Montage selection: 0.0s 03-hindi-bengali-shop-1-source, 9.1s 03-hindi-bengali-shop-1-direct, 16.2s 03-hindi-bengali-shop-1-reply-bn, 28.4s 03-hindi-bengali-shop-1-reply-hi-fallback, 44.5s 03-hindi-bengali-shop-2-source, 52.5s 03-hindi-bengali-shop-2-direct, 59.5s 03-hindi-bengali-shop-2-reply-bn, 64.5s 03-hindi-bengali-shop-2-reply-hi-fallback, 67.7s 03-hindi-bengali-shop-3-source, 75.8s 03-hindi-bengali-shop-3-pivot-bn, 83.5s 03-hindi-bengali-shop-3-reply-bn, 88.8s 03-hindi-bengali-shop-3-reply-hi-fallback, 92.3s 03-hindi-bengali-shop-4-source, 100.7s 03-hindi-bengali-shop-4-pivot-bn-fallback, 108.0s 03-hindi-bengali-shop-4-reply-bn, 114.3s 03-hindi-bengali-shop-4-reply-hi-fallback

### Exchange 1
Intended source: नमस्ते, मेरा नाम आरव है। मैं अपनी पढ़ाई के लिए कुछ सामान खरीदना चाहता हूँ। मेरे पास पाँच सौ रुपये हैं। एक कॉपी और एक पेंसिल की कीमत क्या है?

Reference English / expected content: Hello, my name is Aarav. I have 500 rupees. What does one notebook and one pencil cost?

**source** (Phonon40M-hi; 1.811s)

नमस्ते, मेरा नाम आरव है। मैं अपनी पढ़ाई के लिए कुछ सामान खरीदना चाहता हूँ। मेरे पास पाँच सौ रुपये हैं। एक कॉपी और एक पेंसिल की कीमत क्या है?

Raw audio duration: 9.760s

**source-asr** (OmniASR CTC 300M BF16; 1.130s)

नमस्ते मेरा नाम आरव है मैं अपनी पढ़ाई के लिए कुछ सामान खरीदना चाहता हूँ मेरे पास 5ाच 00 रूपय हैं एक कॉपी और एक पेंसिल की कीमत क्या है

**direct** (SeamlessM4T-v2-Large-BF16; 6.602s)

নমস্তে আমার নাম আরভ আমি আমার পড়াশোনার জন্য কিছু জিনিস কিনতে চাই আমার কাছে ৫০০ টাকা আছে একটা কপি আর একটা পেন্সিলের দাম কি?

Raw audio duration: 7.500s

**relay** (SeamlessM4T-v2-Large-BF16; 7.297s)

Hello, my name is Arav. I want to buy some things for my studies. I have 500 rupees. How much is a copy and a pencil?

Raw audio duration: 7.100s

**relay-asr** (Cohere Nano BF16; 0.641s)

Hello, my name is Araf. I want to buy some things for my studies. I have five hundred rupees. How much is a copy and a pencil?

**direct-asr** (OmniASR CTC 300M BF16; 0.916s)

নমস্থে আমার নাম আরোব আমি আমার পরাসনার জন্য কিছু জিনিস কিন্তে চাী আমার কাছে ৫াটাকা আছে একটা কপি আর একটা পেন্সিলদামকি

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.329s)

Hello Araf! I am your friendly shopkeeper. A copy costs sixty rupees, and a pencil costs fifteen rupees. Your total budget is five hundred rupees. To buy a copy, you need sixty rupees. To buy a pencil, you need fifteen rupees. You have enough money to buy both items.

Actual LLM input: Hello, my name is Araf. I want to buy some things for my studies. I have five hundred rupees. How much is a copy and a pencil?

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 2.654s)

नमस्ते! मैं आपके लिए एक स्टॉनरी हूँ। आपने ५०० रुपये खर्च किए हैं। एक कॉपी ६० रुपये और एक पेंसिल १५ रुपये। कुल ७५ रुपये। आपने ४२५ रुपये बचत किए हैं।

Actual LLM input: नमस्ते मेरा नाम आरव है मैं अपनी पढ़ाई के लिए कुछ सामान खरीदना चाहता हूँ मेरे पास 5ाच 00 रूपय हैं एक कॉपी और एक पेंसिल की कीमत क्या है

**reply-en** (Phonon40M-en-Maeve; 2.417s)

Hello Araf! I am your friendly shopkeeper. A copy costs sixty rupees, and a pencil costs fifteen rupees. Your total budget is five hundred rupees. To buy a copy, you need sixty rupees. To buy a pencil, you need fifteen rupees. You have enough money to buy both items.

Raw audio duration: 18.800s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 15.593s)

হ্যালো আরফ, আমি তোমার বন্ধু, দোকানদার, কপির দাম ষাট রুপী, পেন্সিলের দাম পনেরো রুপী, তোমার মোট বাজেট পাঁচশো রুপী, কপি কিনতে ষাট রুপী লাগবে, পেন্সিল কিনতে পনেরো রুপী লাগবে, দুটো জিনিস কিনতে তোমার যথেষ্ট টাকা আছে।

Raw audio duration: 13.260s

**reply-hi** (SeamlessM4T-v2-Large-BF16; 12.449s)

Hello Araf I am your friend shopkeeper copy price is 60 rupees pencil price is 15 rupees your total budget is 500 rupees copy cost is 60 rupees pencil cost is 15 rupees you have enough money to buy two things

Raw audio duration: 13.460s

**reply-en-asr** (Cohere Nano BF16; 1.419s)

Hello Raf. I am your friendly shopkeeper. A copy costs 60 rupees and a pencil costs 15 rupees. Your total budget is 500 rupees. To buy a copy, you need 60 rupees. To buy a pencil, you need 15 rupees. You have enough money to buy both items.

**reply-bn-asr** (OmniASR CTC 300M BF16; 1.313s)

হালো আরফ আমি তোমার বন্ধু দোকান্দার কপির দাম সাট রুপি পেন্সিলের দাম পোনেরও রূপি তোমার মোট বাজেট পাশ রূপি কপি কিন্তে সাট রূপি লাগবে পেন্সিল কিন্তে পোনেরও রূপি লাগবে দুটো জিনিস কিন্তে তোমার যথেসট টাকা আছে

**reply-hi-asr** (OmniASR CTC 300M BF16; 1.405s)

hullo araf i am your friend shopkeeper copy price is six0y rupees pencil price is fftee rupees your total budget is fhud rupies copy cost is six0 rupees pencil cost is ftee rupees you have enough money to buy two things

**pivot-bn** (SeamlessM4T-v2-Large-BF16; 8.750s)

হ্যালো, আমার নাম আরিফ, আমার কিছু জিনিস নিয়ে পড়াশোনা করতে চাই, আমার কাছে পাঁচশো রুপি আছে, কত টাকা কপি করে?

Raw audio duration: 6.160s

**reply-hi-fallback** (SeamlessM4T-v2-Large-BF16; 7.839s)

Hello Raf, मैं आपका दोस्ताना दुकानदार हूँ, एक कॉपी की कीमत 60 रुपए और एक पेंसिल की कीमत 15 रुपए है, आपका कुल बजट 500 रुपए है, एक कॉपी खरीदने के लिए आपको 60 रुपए चाहिए, एक पेंसिल खरीदने के लिए आपको 15 रुपए चाहिए, आपके पास दोनों सामान खरीदने के लिए पर्याप्त पैसा है।

Raw audio duration: 17.560s

**pivot-bn-asr** (OmniASR CTC 300M BF16; 0.734s)

হালো আমার নাম আরিফ আমার কিছু জিনিস নিয়ে পরাসনা করতে চাই আমার কাছে পাৎশ রূপিয আছে কত টাকাকপি করে

**reply-hi-fallback-asr** (OmniASR CTC 300M BF16; 1.997s)

हेलोराफ मैं आपका दोस्ताना दुकानदार हूँ एक कॉपी की कीमत सक्सटी रूपे और एक पेंसिल की कीमत फैल्थ रूपे हैं आपका कूल बजेट फाइवनट रूपे हैं एक कॉपी खरीदने के लिए आपको सेक्सटी रूपे चाहिए एक पेंसिल खरीदने के लिए आपको सह रूपे चाहिए आपके पास दोनों सामान खरीदने के लिए परयाप्त पैसा है

### Exchange 2
Intended source: ठीक है, मुझे तीन कॉपियाँ और दो पेंसिल चाहिए। इन सबकी कुल कीमत कितनी होगी और मेरे पाँच सौ रुपये में से कितने रुपये बचेंगे?

Reference English / expected content: Three notebooks plus two pencils, cost 210 rupees, remaining 290.

**source** (Phonon40M-hi; 1.096s)

ठीक है, मुझे तीन कॉपियाँ और दो पेंसिल चाहिए। इन सबकी कुल कीमत कितनी होगी और मेरे पाँच सौ रुपये में से कितने रुपये बचेंगे?

Raw audio duration: 8.560s

**source-asr** (OmniASR CTC 300M BF16; 0.918s)

ठीक है मुझे तीन कौपियाँ और दो पेंसिल चाहिए इन सबकी कुल कीमत कितनी होगी और मेरे 5 स0 रूपिए में से कितने रूपिए बचेंगे

**direct** (SeamlessM4T-v2-Large-BF16; 6.144s)

ঠিক আছে, আমাকে তিন কপি আর দুই পেন্সিল দরকার। এই সবের মোট মূল্য কত হবে আর আমার পাঁচশো রুপির মধ্যে কত টাকা বাকি থাকবে?

Raw audio duration: 7.360s

**relay** (SeamlessM4T-v2-Large-BF16; 6.611s)

Okay, I want three copies and two pencils. What will the total cost of all these be and how many rupees will I have left?

Raw audio duration: 6.380s

**relay-asr** (Cohere Nano BF16; 0.583s)

Okay, I want three copies and two pencils. What will the total cost of all these be and how many rupees will I have left?

**direct-asr** (OmniASR CTC 300M BF16; 0.759s)

কিকআছে আমাকে তি কপি আর দই পেন্সিল দরকার এই সবের মোট মূল্য কত হবে আর আমার পাশ রূপির মধ্যে কথ টাকা বাকি থাকবে

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 1.117s)

You will spend 180 rupees. You will have 320 rupees left.

Actual LLM input: Okay, I want three copies and two pencils. What will the total cost of all these be and how many rupees will I have left?

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 4.064s)

मैं आपके लिए एक स्टॉनरी हूँ। आपने ५०० रुपये खर्च किए हैं। एक कॉपी ६० रुपये और दो पेंसिल १५ रुपये। कुल ७५ रुपये। आपने ४२५ रु

Actual LLM input: ठीक है मुझे तीन कौपियाँ और दो पेंसिल चाहिए इन सबकी कुल कीमत कितनी होगी और मेरे 5 स0 रूपिए में से कितने रूपिए बचेंगे

**reply-en** (Phonon40M-en-Maeve; 0.856s)

You will spend 180 rupees. You will have 320 rupees left.

Raw audio duration: 5.520s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 6.736s)

আপনি একশো আশি রুপীস খরচ করবেন, আপনার কাছে তিনশো বিশ রুপীস বাকি থাকবে।

Raw audio duration: 5.240s

**reply-hi** (SeamlessM4T-v2-Large-BF16; 3.682s)

You will spend Rs.180 and you will have Rs.320 left.

Raw audio duration: 3.320s

**reply-en-asr** (Cohere Nano BF16; 0.422s)

You will spend 180 rupees. You will have 320 rupees left.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.480s)

আপনি ১ রূপিস খরচ করবেন আপনার কাছে ৩ রূপিস বাকি থাকবে

**reply-hi-asr** (OmniASR CTC 300M BF16; 0.441s)

you will spend the arths in et and you will have arths te20 left

**pivot-bn** (SeamlessM4T-v2-Large-BF16; 6.446s)

Okay, I have three copies and two pennies. What is the total cost of all these? and how many rupees will I have?

Raw audio duration: 6.080s

**reply-hi-fallback** (SeamlessM4T-v2-Large-BF16; 1.923s)

180 रुपए खर्च करोगे, 320 रुपए बचेंगे।

Raw audio duration: 3.180s

**pivot-bn-fallback** (SeamlessM4T-v2-Large-BF16; 4.067s)

আমি তিনটা কপি আর দুটো পেন্সিল চাই, এগুলোর মোট খরচ কত হবে আর আমার বাকি থাকবে কত টাকা?

Raw audio duration: 5.820s

**pivot-bn-asr** (OmniASR CTC 300M BF16; 0.663s)

okay i have three copies and two pennies what is the total cost of all these and how many rupies will i have

**reply-hi-fallback-asr** (OmniASR CTC 300M BF16; 0.335s)

एती रूपे खर्च करोगे त्रिटोंदी रूपे बचेंगे

**pivot-bn-fallback-asr** (OmniASR CTC 300M BF16; 0.511s)

আমি তিনটা কপি আর দুটো পেঞসিল চাই এগুলোর মোট খরজ কত হবে আর আমার বাকি থাকবে কত টাকা

### Exchange 3
Intended source: मैंने अपना मन बदल लिया। अब मुझे एक कॉपी और चाहिए लेकिन पेंसिल की संख्या वही रहेगी। नया कुल खर्च और बची हुई राशि बताइए।

Reference English / expected content: Add one notebook, pencils unchanged. Total 270, remaining 230.

**source** (Phonon40M-hi; 1.078s)

मैंने अपना मन बदल लिया। अब मुझे एक कॉपी और चाहिए लेकिन पेंसिल की संख्या वही रहेगी। नया कुल खर्च और बची हुई राशि बताइए।

Raw audio duration: 8.640s

**source-asr** (OmniASR CTC 300M BF16; 0.881s)

मैंने अपना मन बदल लिया अब मुझे एक कौपी और चाहिए लेकिन पेंसिल की संख्या वही रहेगी नया कुल खर्च और बची हुई राशी बताइए

**direct** (SeamlessM4T-v2-Large-BF16; 5.984s)

I changed my mind. Now I want one more copy, but the number of pencils will remain the same. Tell me the total cost and the remaining amount.

Raw audio duration: 7.760s

**relay** (SeamlessM4T-v2-Large-BF16; 6.005s)

I changed my mind. I want one more copy, but the number of pencils will remain the same. Tell me the total cost and the remaining amount.

Raw audio duration: 7.720s

**relay-asr** (Cohere Nano BF16; 0.670s)

I changed my mind. I want one more copy, but the number of pencils will remain the same. Tell me the total cost and the remaining amount.

**direct-asr** (OmniASR CTC 300M BF16; 0.751s)

i changed my mind now i wan't one more copy but the number of pencils will remain the same teld me the total cost and remaining amout

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 0.852s)

You will spend 195 rupees. You will have 305 rupees left.

Actual LLM input: I changed my mind. I want one more copy, but the number of pencils will remain the same. Tell me the total cost and the remaining amount.

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 3.352s)

मैं आपके लिए एक स्टॉनरी हूँ। आपने ५०० रुपये खर्च किए हैं। एक कॉपी ६० रुपये और दो पेंसिल १५ रुपये। कुल ७५ रुपये। आपने ४२५ र

Actual LLM input: मैंने अपना मन बदल लिया अब मुझे एक कौपी और चाहिए लेकिन पेंसिल की संख्या वही रहेगी नया कुल खर्च और बची हुई राशी बताइए

**reply-en** (Phonon40M-en-Maeve; 0.694s)

You will spend 195 rupees. You will have 305 rupees left.

Raw audio duration: 5.840s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 5.022s)

আপনি একশো নব্বই পাঁচ রুপীস খরচ করবেন, আপনার কাছে তিনশো পাঁচ রুপীস বাকি থাকবে।

Raw audio duration: 5.580s

**reply-hi** (SeamlessM4T-v2-Large-BF16; 4.949s)

You will spend 195 rupees, you will have 305 rupees left.

Raw audio duration: 3.960s

**reply-en-asr** (Cohere Nano BF16; 0.415s)

You will spend 195 rupees. You will have 305 rupees left.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.594s)

আপনি ১০৯ ৫ রূপিস খরজ করবেন আপনার কাছে ৩৫ রূপিস বাকি থাকবে

**reply-hi-asr** (OmniASR CTC 300M BF16; 0.480s)

you will spend ninety-five rupies you will have tirty five rupies left

**pivot-bn** (SeamlessM4T-v2-Large-BF16; 6.774s)

আমি আমার মন পরিবর্তন করেছি, আমি আরও একটি কপি চাই, কিন্তু পেনসিলের সংখ্যা একই থাকবে। আমাকে মোট খরচ এবং বাকি পরিমাণ বলুন।

Raw audio duration: 8.140s

**reply-hi-fallback** (SeamlessM4T-v2-Large-BF16; 1.739s)

195 रुपए खर्च कर के 305 रुपए बचेंगे।

Raw audio duration: 3.480s

**pivot-bn-asr** (OmniASR CTC 300M BF16; 0.759s)

আমি আমার মন পরিবর্তন করেছি আমি আরও একটি কপিচা় কিন্তু পেন্সিলের সংখ্যা একই থাকবে আমাকে মোট খরচ এবং বাকী পরিমাণ বলুন

**reply-hi-fallback-asr** (OmniASR CTC 300M BF16; 0.315s)

9ानीफा रूपें खर्च करके 3ी फा रूपें बचेंगे

### Exchange 4
Intended source: बहुत धन्यवाद। अब मेरा नाम, कॉपियों की अंतिम संख्या और कुल खर्च फिर से बताइए। कृपया पहले वाली कीमत और नई कीमत को अलग रखें।

Reference English / expected content: Repeat Aarav, four notebooks, total 270 rupees; distinguish previous 210 from new 270.

**source** (Phonon40M-hi; 1.014s)

बहुत धन्यवाद। अब मेरा नाम, कॉपियों की अंतिम संख्या और कुल खर्च फिर से बताइए। कृपया पहले वाली कीमत और नई कीमत को अलग रखें।

Raw audio duration: 9.040s

**source-asr** (OmniASR CTC 300M BF16; 0.892s)

बहुत धन्यवाद अब मेरा नाम कौपियों की अंतिम संख्या और कुलखर्च फिरसे बताइए कृपया पहले वाली कीमत और नी कीमत को अलग रखें

**direct** (SeamlessM4T-v2-Large-BF16; 6.075s)

Thank you very much. Now tell me my name, the final number of copies and the total cost again. Please keep the previous price and the new price separate.

Raw audio duration: 7.980s

**relay** (SeamlessM4T-v2-Large-BF16; 6.602s)

Thank you very much. Now tell me my name, the final number of copies and the total cost again. Please keep the previous price and the new price separate.

Raw audio duration: 8.020s

**relay-asr** (Cohere Nano BF16; 0.637s)

Thank you very much. Now tell me my name, the final number of copies, and the total cost again. Please keep the previous price and the new price separate.

**direct-asr** (OmniASR CTC 300M BF16; 0.790s)

thank you very much now tell me my name the final number of copies and the total cost again please keep the previous price and the new price separate

**llm-relay** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 1.073s)

Hello! My name is Araf. I have three copies and two pencils. The total cost is 195 rupees.

Actual LLM input: Thank you very much. Now tell me my name, the final number of copies, and the total cost again. Please keep the previous price and the new price separate.

**llm-native** (Mythos-WSP-Qwen3.5-0.8B Q4_K_M; 3.358s)

मैं आपके लिए एक स्टॉनरी हूँ। आपने ५०० रुपये खर्च किए हैं। एक कॉपी ६० रुपये और दो पेंसिल १५ रुपये। कुल ७५ रुपये। आपने ४२५ र

Actual LLM input: बहुत धन्यवाद अब मेरा नाम कौपियों की अंतिम संख्या और कुलखर्च फिरसे बताइए कृपया पहले वाली कीमत और नी कीमत को अलग रखें

**reply-en** (Phonon40M-en-Maeve; 1.114s)

Hello! My name is Araf. I have three copies and two pencils. The total cost is 195 rupees.

Raw audio duration: 8.080s

**reply-bn** (SeamlessM4T-v2-Large-BF16; 5.597s)

হ্যালো, আমার নাম আরাফ, আমার তিনটি কপি এবং দুটি পেন্সিল আছে। মোট খরচ হচ্ছে ১৯৫ রুপীস।

Raw audio duration: 6.620s

**reply-hi** (SeamlessM4T-v2-Large-BF16; 4.902s)

Hello, my name is Araf, I have three copies and two pencils. The total cost is Rs.

Raw audio duration: 5.700s

**reply-en-asr** (Cohere Nano BF16; 0.561s)

Hello, my name is Araf. I have three copies and two pencils. The total cost is 195 rupees.

**reply-bn-asr** (OmniASR CTC 300M BF16; 0.597s)

হেল আমার নাম আরাফ আমার তিনটি কপি এবং দুটি প্যেন্সিল আছে মোট খরচ হচ্ছে 19শ রূপিস

**reply-hi-asr** (OmniASR CTC 300M BF16; 0.616s)

hello my name is araf i have three copies and two pencils the total cost is ars

**pivot-bn** (SeamlessM4T-v2-Large-BF16; 9.557s)

Thank you very much, now tell me my name, the final number of copies and the total cost again. please keep the previous price and the new price separate.

Raw audio duration: 7.920s

**reply-hi-fallback** (SeamlessM4T-v2-Large-BF16; 3.374s)

नमस्कार, मेरा नाम अरफ है। मेरे पास तीन प्रतियां और दो पेंसिल हैं। कुल लागत 195 रुपये है।

Raw audio duration: 6.380s

**pivot-bn-fallback** (SeamlessM4T-v2-Large-BF16; 3.192s)

ধন্যবাদ, এখন আমার নাম, চূড়ান্ত কপি সংখ্যা এবং মোট খরচ বলুন, দয়া করে আগের দাম এবং নতুন দাম আলাদা রাখুন।

Raw audio duration: 7.700s

**pivot-bn-asr** (OmniASR CTC 300M BF16; 0.798s)

thank you very much now tell me my name the final number of copies and the total cost again please keep the previous price and the new price separate

**reply-hi-fallback-asr** (OmniASR CTC 300M BF16; 0.640s)

नमस्कार मेरा नाम अरफ है मेरे पास तीन प्रतियाँ और दो पेंसिल है कुल लागत ं5 रूप यह है

**pivot-bn-fallback-asr** (OmniASR CTC 300M BF16; 0.745s)

ধন্যবাদ এখন আমার নাম চোরান্ত কপি সংখ্যা এবং মোট খরজ বলুন দয়া করে আগের দাম এবং নতুন দাম আলাদারাখুন

Measured model inference totals (excluding setup): source 4 calls / 5.00s, readback 34 calls / 25.81s, incoming 8 calls / 51.32s, llm 8 calls / 18.80s, reply-tts 4 calls / 5.08s, outgoing 8 calls / 58.93s, pivot 4 calls / 31.53s, repair 6 calls / 22.13s

## Interpretation
Speech translation intermediate text is not proof of intelligibility; each available speech clip is also independently read back. The readback WER or CER compares generated speech to the intended text or intermediate text, not translation semantic accuracy. Manual findings are listed separately in the quality-review section.

## Manual review: what actually went right and wrong

**English–Hindi science.** Nano correctly heard both decimals 0.003 and 0.03 millimeters; Mythos correctly gave the tenfold difference and recalled both values later. Its seasons answer reversed the hemispheres relative to the specific question, and its photosynthesis answer incorrectly said water carries carbon dioxide from the soil. The correct explanation is that carbon comes primarily from atmospheric carbon dioxide, light supplies energy, and water contributes hydrogen and oxygen. The name Riya was transcribed as Rhea; Mythos retained that recognized name rather than the original spelling. Seamless direct Hindi decimal translation repeated the decimal marker and the first reply about decimals came out in English despite Hindi being requested. A T2ST fallback from the real recognized English reply produced Hindi text with 0.003, 0.03 and factor ten. Its independently recognized speech is not a guarantee of precise digits: inspect the recorded OmniASR readback.

**Bengali–English library.** The original Bengali name Meera became Nira/Neera and wheelchair became whistle. OmniASR also misrecognized the Bengali input's wheelchair phrase, so the experiment does not isolate whether MMS pronunciation, translation, or both caused the latter error. The English relay nevertheless answered library hours and membership prices (nine to four and 80/50 rupees); it omitted the explicitly requested 30-rupee price difference and student ID requirement. It supplied the garden entrance but invented a location for assistance, then asked the caller for their name/time/price instead of recalling them. All four direct Bengali-native Mythos answers were repetitive and substantially incoherent. Correct fictional facts: Meera, nine in the morning, four in the afternoon, 80 regular, 50 student with ID, 30 difference, entrance beside the garden. No actual library reservation or transaction.

**Hindi–Bengali shop.** Two of four direct Hindi-to-Bengali calls emitted English instead of Bengali. The English pivot succeeded in Bengali script for two of four; one other direct output worked, so the final montage uses direct results for exchanges 1–2, the pivot for 3, and the T2ST fallback for 4. All four direct Bengali-to-Hindi reply attempts emitted English. All four T2ST fallback replies from the recognized English answers contained Hindi script, and the selected montage uses them. This is a different routing mechanism, not proof the original S2ST worked. One Hindi fallback begins with English greeting words and numeric readback remains unreliable. The LLM gave the right unit prices but calculated 180/320 rather than 210/290, and 195/305 instead of 270/230 after the extra notebook. It then incorrectly identified itself as Araf and forgot the final quantity. Correct facts: Aarav, originally three notebooks at 60 plus two pencils at 15 = 210, 290 left; after adding one notebook, four notebooks and two pencils = 270, 230 left. Native Hindi replies were also confused/repetitive. No real purchase.

**Overall:** 12 source turns, 12 English-relay and 8 native LLM outputs. 36 attempted direct S2ST operations (32 initial incoming/outgoing plus 4 additional pivot calls), 7 T2ST fallbacks, 43 translation operations total. All 67 generated speech clips have automatic readbacks. Target script appeared in the seven fallback outputs, but this does not establish correct pronunciation, naturalness, or semantic accuracy. No fabricated corrections are substituted for bad LLM answers. For a real assistant, route Indic speech through multilingual ASR, verify names, quantities and times independently, use deterministic calculations for arithmetic and request clarification rather than inventing details.
