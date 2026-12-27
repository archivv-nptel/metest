import csv,html,json,hashlib,pathlib,zipfile,difflib
D=pathlib.Path(__file__).resolve().parent;R=D.parent
def read(p):return [json.loads(l) for l in p.read_text().splitlines()]
def ok(p):return {r['id']:r for r in read(p) if r.get('status')=='ok'}
a31=ok(R/'complex-english/manifest.jsonl')
a40=ok(D/'manifest.jsonl')
types=['31M + Nano','31M + 2B','40M + Nano','40M + 2B']
model={types[0]:{k:v for k,v in ok(R/'nano-compare/nano-results.jsonl').items() if k in a31},types[1]:ok(R/'complex-english/asr-results.jsonl'),types[2]:ok(D/'nano-results.jsonl'),types[3]:ok(D/'asr-results.jsonl')}
assert len(a31)==len(a40)==10 and set(a31)==set(a40) and all(set(m)==set(a31) for m in model.values())
rows=[]
for k in sorted(a31):
 p,q=a31[k],a40[k];assert p['reference']==q['reference']
 for base,r in [(R/'complex-english',p),(D,q)]: assert hashlib.sha256((base/r['audio']).read_bytes()).hexdigest()==r['sha256']
 row={'case':k,'category':p['category'],'voice':p.get('voice') or 'dialogue/derived','reference':p['reference'],'31M_audio':p['audio'],'40M_audio':q['audio'],'31M_sha256':p['sha256'],'40M_sha256':q['sha256'],'31M_duration_s':p['seconds'],'40M_duration_s':q['seconds'],'31M_TTS_s':p['tts_seconds'],'40M_TTS_s':q['tts_seconds']}
 for label,m in model.items():
  rr=m[k];ref=p if '31M' in label else q
  assert rr['sha256']==ref['sha256'] and rr['reference']==ref['reference']
  units=rr.get('reference_words',rr.get('reference_units'));errors=rr.get('word_errors',rr.get('errors'))
  row.update({label+' transcript':rr['transcript'],label+' ASR s':rr['asr_seconds'],label+' errors':errors,label+' words':units,label+' WER %':100*errors/units,label+' differences':'\n'.join(f"{a['op']}: {a['reference'] or '∅'} → {a['recognized'] or '∅'}" for a in rr['diff']) or 'Exact normalized match'})
 rows.append(row)
with (D/'phonon31-vs-40-comparison.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
a={name:{'ASR_seconds':sum(r[name+' ASR s'] for r in rows),'errors':sum(r[name+' errors'] for r in rows),'reference_words':sum(r[name+' words'] for r in rows)} for name in types}
for name,v in a.items():v['WER_pct']=100*v['errors']/v['reference_words']
tts={}
for name,rr in [('31M',a31),('40M',a40)]:
 orig=[r for r in rr.values() if r['tts_seconds'] is not None];dur=sum(r['seconds'] for r in orig);t=sum(r['tts_seconds'] for r in orig)
 tts[name]={'clips':len(orig),'audio_seconds':dur,'TTS_seconds':t,'rtfx':dur/t,'peak_RSS_MiB':max(r['peak_rss_mib'] for r in orig)}
summary={'TTS':tts,'pipeline':a,'model_files':json.load(open(D/'verified-files.json'))}
(D/'comparison-summary.json').write_text(json.dumps(summary,indent=2))
e=html.escape
s=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Phonon 31M vs 40M on CPU</title><style>body{font:16px/1.55 system-ui,sans-serif;color:#172b41;background:#f5f8fc;max-width:1250px;margin:30px auto;padding:0 18px}h1{line-height:1.1;font-size:2.2rem}table{border-collapse:collapse;background:white;width:100%;font-size:14px}th,td{padding:8px;border-bottom:1px solid #dce5ee;text-align:left}th{background:#18384b;color:white}.scroll{overflow-x:auto}article{background:white;padding:16px;border-radius:12px;border:1px solid #dbe3eb;margin:20px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.copy{background:#eef4fa;border-radius:8px;padding:12px;white-space:pre-wrap;overflow-wrap:anywhere}.diff{font-size:14px;color:#764030;white-space:pre-wrap}audio{width:100%}small{color:#526b82}code{overflow-wrap:anywhere}@media(max-width:650px){.grid{grid-template-columns:1fr}}</style><body><h1>Phonon 31M vs 40M</h1><p>Local CPU TTS and ASR pipeline comparison · ten English cases · 40M Q8 verified publisher files.</p>''']
s.append('<h2>Synthesis speed</h2><table><tr><th>Model</th><th>Weights bytes</th><th>Unique clips</th><th>Audio seconds</th><th>TTS seconds</th><th>Real-time speed</th><th>Peak process RSS MiB</th><th>License</th></tr>')
for name,v in tts.items():s.append(f'<tr><td>{name}</td><td>{64512352 if name=="31M" else 74553568:,}</td><td>{v["clips"]}</td><td>{v["audio_seconds"]:.2f}</td><td>{v["TTS_seconds"]:.2f}</td><td>{v["rtfx"]:.2f}×</td><td>{v["peak_RSS_MiB"]:.1f}</td><td>{"Apache 2.0" if name=="31M" else "CC BY-NC 4.0"}</td></tr>')
s.append('</table><h2>Transcription pipeline (strict WER)</h2><table><tr><th>Speech generator + recognizer</th><th>Errors / reference words</th><th>WER</th><th>ASR seconds</th></tr>')
for name,v in a.items():s.append(f'<tr><td>{name}</td><td>{v["errors"]}/{v["reference_words"]}</td><td>{v["WER_pct"]:.2f}%</td><td>{v["ASR_seconds"]:.2f}</td></tr>')
s.append('</table><h2>Method and limitations</h2><p>Both official Phonon English Q8 models are run on the same CPU with ptts 0.10.1, same input scripts, named catalog voices, fixed seed/temperature, 24 kHz mono. Eight original speech clips and two derived fast/telephone variants per model. TTS generation times exclude model load, derivatives excluded from synthesis aggregate. Previous 31M and Cohere runs are measured separately on the same platform, not estimated or warm-cache controlled. Both Cohere models are BF16 CPU with eight threads, explicit English, greedy verbatim, maximum 512 output tokens per chunk. WER is strict written-reference versus ASR output agreement (NFKC/casefold/punctuation normalization); not a human annotated acoustic transcript. Some differences are numeral formatting and may reflect TTS pronunciation or ASR errors. Do not claim perceptual quality based only on WER. No voice cloning; designed/catalog voices. 40M is noncommercial under CC BY-NC 4.0, whereas 31M English has Apache 2.0. Model weights are excluded from the evidence ZIP. Sources: <a href="https://huggingface.co/gradium/phonon-40m-en">40M official model card</a>, <a href="https://huggingface.co/gradium/phonon-31m-en">31M official model card</a>, <a href="https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano">Nano</a>, <a href="https://huggingface.co/CohereLabs/cohere-transcribe-2.0">2B</a>. The 40M weights, default voice and binary tokenizer match publisher SHA-256; config and JSON tokenizer were reconstructed byte-identically and matched the published Git blob IDs. Extract both evidence archives into the same folder to play the actual recordings here.</p>')
s.append('<h2>What improved and what did not</h2><ul><li>On these exact scripts, 40M lowered strict pipeline WER for both recognizers: 4.04% to 3.79% with Nano and 3.71% to 3.54% with 2B. Gains are small (three and two fewer edits across 1,213 reference words).</li><li>40M synthesis took 185.59 seconds versus 142.64 for 31M, roughly 30% more processing time for almost the same audio duration. 40M still generated over twice real time.</li><li>The critical decimal 0.003 millimeters was still rendered in both 40M ASR transcripts as 0.03 mm-equivalent. Rare names, homophones, and the fast spoken ninety-ninth remained unreliable; both 40M outputs rendered it as 90 nth. 40M improved the structured-number test overall, but this critical error remains. We cannot isolate TTS from recognition errors without independently checking the recorded speech.</li><li>Long horror/explanation, character, science, and dialogue examples were similar after normalization. 40M made no measured decisive overall quality leap on this small sample. For commercial use, 31M is the practical option under its permissive license; 40M is limited to noncommercial evaluation.</li></ul>')
s.append('<h2>Case-by-case results</h2><div class="scroll"><table><tr><th>Case</th><th>31M audio s</th><th>40M audio s</th>'+''.join(f'<th>{n} WER</th>' for n in types)+'</tr>')
for r in rows:s.append(f'<tr><td><a href="#{r["case"]}">{e(r["case"])}</a></td><td>{r["31M_duration_s"]:.2f}</td><td>{r["40M_duration_s"]:.2f}</td>'+''.join(f'<td>{r[n+" WER %"]:.2f}%</td>' for n in types)+'</tr>')
s.append('</table></div><h2>Input reference, exact audio, raw outputs and differences</h2>')
for r in rows:
 s.append(f'<article id="{r["case"]}"><h2>{e(r["case"])}: {e(r["category"])}</h2><h3>Original text</h3><div class="copy">{e(r["reference"])}</div><div class="grid">')
 for prefix,names in [('31M',types[:2]),('40M',types[2:])]:
  s.append(f'<section><h3>{prefix} TTS audio · {r[prefix+"_duration_s"]:.2f}s</h3><audio controls preload="none" src="{prefix}/{r[prefix+"_audio"]}"></audio><small><a href="{prefix}/{r[prefix+"_audio"]}">Exact WAV</a> · SHA-256 <code>{r[prefix+"_sha256"]}</code></small>')
  for name in names:s.append(f'<h3>{name} · {r[name+" ASR s"]:.2f}s · WER {r[name+" WER %"]:.2f}%</h3><div class="copy">{e(r[name+" transcript"])}</div><h4>Differences</h4><div class="diff">{e(r[name+" differences"])}</div>')
  s.append('</section>')
 s.append('</div></article>')
s.append('</body></html>');(D/'phonon31-vs-40-report.html').write_text(''.join(s),encoding='utf-8')
for name,base,manifest in [('31M',R/'complex-english',a31),('40M',D,a40)]:
 z=D/f'phonon-{name}-audio-evidence.zip'
 with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as f:
  for r in manifest.values():f.write(base/r['audio'],f'{name}/{r["audio"]}')
  if name=='40M':
   for k in ['phonon31-vs-40-report.html','phonon31-vs-40-comparison.csv','comparison-summary.json','verified-files.json','manifest.jsonl','nano-results.jsonl','asr-results.jsonl','generate.py','recognize-nano.py','recognize-2b.py','report.py','cases.json']:
    f.write(D/k,k)
  else:
   for p in [base/'manifest.jsonl',base/'asr-results.jsonl', R/'nano-compare/nano-results.jsonl']: f.write(p,f'31M/{p.name}')
 with zipfile.ZipFile(z) as f:
  assert f.testzip() is None
  for r in manifest.values():assert hashlib.sha256(f.read(f'{name}/{r["audio"]}')).hexdigest()==r['sha256']
 print(z.name,z.stat().st_size)
print(json.dumps(summary,indent=2))
for r in rows:print(r['case'],*[round(r[n+' WER %'],2) for n in types])
