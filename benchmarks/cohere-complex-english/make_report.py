import json,html,pathlib,csv,zipfile,hashlib,statistics
D=pathlib.Path(__file__).resolve().parent
rows=[r for r in map(json.loads,(D/'asr-results.jsonl').read_text().splitlines()) if r.get('status')=='ok']
assert len(rows)==10 and len({r['id'] for r in rows})==10
rows.sort(key=lambda r:r['id'])
for r in rows:
 assert hashlib.sha256((D/r['audio']).read_bytes()).hexdigest()==r['sha256']
e=html.escape
fields=['id','category','voice','audio','sample_rate','seconds','tts_seconds','preprocess_seconds','generation_seconds','asr_seconds','rtfx','chunks','reference_words','word_errors','wer','peak_rss_mib','sha256','reference','transcript']
with (D/'complex-english-results.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
total=sum(r['seconds'] for r in rows);elapsed=sum(r['asr_seconds'] for r in rows)
base=[r for r in rows if not r.get('source')]; tts=sum(r['tts_seconds'] for r in base)
head="""<!doctype html><html><head><meta charset="utf-8"><title>Complex English ASR benchmark</title><style>
:root{color-scheme:light}body{font-family:system-ui,sans-serif;max-width:1100px;margin:32px auto;padding:0 20px;color:#15212f;background:#f7f9fc}h1{font-size:2.2rem;margin-bottom:4px}h2{margin-top:30px}p{line-height:1.6}table{width:100%;border-collapse:collapse;background:white;font-size:14px}th,td{padding:9px;border-bottom:1px solid #dce3ed;text-align:left}th{background:#172a43;color:white}article{background:white;border:1px solid #d5dfec;border-radius:12px;margin:20px 0;padding:18px}audio{width:100%}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.copy{background:#eef4fa;border-radius:8px;padding:13px;line-height:1.6;white-space:pre-wrap;overflow-wrap:anywhere}.small{color:#41546b;font-size:.9rem}code{overflow-wrap:anywhere}li{margin:6px 0}@media(max-width:750px){.grid{grid-template-columns:1fr}table{font-size:12px}td,th{padding:5px}}</style></head><body>"""
s=[head,'<h1>Complex English speech benchmark</h1><p>Cohere Transcribe 2 (2B) + Gradium Phonon 31M English. Real local CPU inference, December 2026.</p>',f'<p><strong>{len(rows)} completed tests</strong> · {total:.2f} seconds evaluated · {elapsed:.2f} seconds ASR time · {total/elapsed:.2f}× aggregate throughput · {tts:.2f} seconds synthesis across {len(base)} original inputs.</p>','<h2>Setup</h2><ul><li>ASR: CohereLabs/cohere-transcribe-2.0, revision <code>e7a14c47621a0b2f905fe22e42f601ac0e218201</code>. BF16 CPU, eight inference threads, explicit English, verbatim, greedy, max 512 generated tokens per chunk. Times include preprocessing, generation and decode; exclude loading.</li><li>TTS: <a href="https://huggingface.co/gradium/phonon-31m-en">gradium/phonon-31m-en</a>, revision <code>a924866d9e6e2ad91fc3c797d3ef28587f021026</code>; ptts 0.10.1, Q8, 64,512,352-byte GGUF, SHA256 <code>a7d9aad2cd6dc66473f24a08bc6d2939030ef4d751ef82349361fbef3272dbae</code>, verified against publisher metadata. 31M backbone excludes audio codec. Native 24 kHz mono speech. Voices designed/catalogued by publisher, no voice cloning; fixed seed per source. Previous initial speech tests used Flite; the prior two-minute benchmark used repeated real FLEURS fixtures instead.</li><li>All writing is original fictional or explanatory speech. No music. Fast and telephone variants are audio edits of source TTS utterances.</li><li>WER is strict text-to-TTS-to-ASR agreement, not isolated ASR ground truth. TTS can mispronounce or normalize numbers/names. NFKC, case folding and punctuation/symbol splitting used; digit/spoken-number equivalence not normalized. Raw outputs are unedited. For numeric and name tests, examine exact content rather than interpreting strict WER alone. No human listening annotation, GPU benchmark, emotion classifier or diarization claim.</li><li>Extract the ZIP and open this HTML in the extracted folder to play all exact input WAVs. WAV SHA-256 values are shown per test.</li></ul>',
'<h2>Summary</h2><table><thead><tr><th>Case</th><th>Input s</th><th>TTS s</th><th>ASR s</th><th>RTFx</th><th>Strict WER</th></tr></thead><tbody>']
for r in rows:
 ts='—' if r['tts_seconds'] is None else f"{r['tts_seconds']:.2f}"
 s.append(f'<tr><td><a href="#{r["id"]}">{e(r["category"])}</a></td><td>{r["seconds"]:.2f}</td><td>{ts}</td><td>{r["asr_seconds"]:.2f}</td><td>{r["rtfx"]:.2f}×</td><td>{r["wer"]*100:.2f}% ({r["word_errors"]}/{r["reference_words"]})</td></tr>')
s.append('</tbody></table><h2>All input audio, exact source text and exact ASR output</h2>')
for r in rows:
 voice=r.get('voice') or (' / '.join(x['voice'] for x in r['turns']) if r.get('turns') else f"derived from {r['source']}")
 s.append(f'<article id="{r["id"]}"><h2>{e(r["id"])}: {e(r["category"])}</h2><p class="small">Voice: {e(voice)} · {r["sample_rate"]} Hz · {r["seconds"]:.3f} s · {r["chunks"]} chunk(s) · {r["asr_seconds"]:.2f} s end to end · {r["rtfx"]:.2f}× · WER {100*r["wer"]:.2f}%</p><audio controls preload="none" src="{r["audio"]}"></audio><p class="small"><a href="{r["audio"]}" download>Exact WAV</a> | SHA256 <code>{r["sha256"]}</code></p><div class="grid"><div><h3>Input written text</h3><div class="copy">{e(r["reference"])}</div></div><div><h3>Raw Cohere transcript</h3><div class="copy">{e(r["transcript"])}</div></div></div><h3>Normalized differences (not a guaranteed minimal edit alignment)</h3><ul>')
 for x in r['diff']: s.append(f'<li>{e(x["op"])}: <code>{e(x["reference"]) or "∅"}</code> → <code>{e(x["recognized"]) or "∅"}</code></li>')
 if not r['diff']:s.append('<li>Exact match after normalization.</li>')
 s.append('</ul></article>')
s.append('</body></html>')
report=D/'complex-english-report.html';report.write_text(''.join(s),encoding='utf-8')
files=[report,D/'complex-english-results.csv',D/'cases.json',D/'manifest.jsonl',D/'asr-results.jsonl',D/'generate.py',D/'recognize.py',D/'make_report.py',D/'phonon-meta.json',D/'phonon-tree.json',D/'voice-meta.json',D/'generate.log',D/'asr.log']
files += [D/r['audio'] for r in rows]
z=D.parent/'cohere-complex-english-audio-evidence.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as f:
 for path in files:f.write(path,path.name)
with zipfile.ZipFile(z) as f: assert f.testzip() is None; assert len(f.namelist())==len(files)
print('ZIP',z.stat().st_size,'HTML',report.stat().st_size,'total audio',total,'total ASR',elapsed,'rtfx',total/elapsed,'TTS',tts)
for r in rows:print(r['id'],round(r['seconds'],2),r['tts_seconds'],round(r['asr_seconds'],2),round(r['rtfx'],2),round(r['wer']*100,2),r['word_errors'],r['reference_words'],r['transcript'][:100])
