import json,csv,pathlib,html,hashlib,zipfile,unicodedata,difflib,statistics
D=pathlib.Path(__file__).resolve().parent;R=D.parent
def read(p):return [json.loads(l) for l in p.read_text().splitlines()]
def units(s,lang):
 s=unicodedata.normalize('NFKC',s).casefold();s=' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split())
 return list(s.replace(' ','')) if lang in ('zh','ja','ko') else s.split()
def edit(a,b):
 p=list(range(len(b)+1))
 for i,e in enumerate(a,1):
  q=[i]
  for j,k in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(e!=k)))
  p=q
 return p[-1]
def diff(a,b,lang):
 sep='' if lang in ('zh','ja','ko') else ' '
 return [f'{op}: {sep.join(a[ai:aj]) or "∅"} → {sep.join(b[bi:bj]) or "∅"}' for op,ai,aj,bi,bj in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
nano=read(D/'nano-results.jsonl');complex2=read(R/'complex-english/asr-results.jsonl');lang2=read(R/'two-minute/results.jsonl')
models={'Nano (450M)':next(x for x in nano if x.get('type')=='load'),'2B':next(x for x in complex2 if x.get('type')=='load')}
n={x['id']:x for x in nano if x.get('status')=='ok'}
old={x['id']:x for x in complex2 if x.get('status')=='ok'}|{'120s-'+x['language']:x for x in lang2 if x.get('status')=='ok'}
cases=json.load(open(D/'input-manifest.json'))
assert len(cases)==len(n)==len(old)==24 and set(n)==set(old)
rows=[]
for f in cases:
 a,b=old[f['id']],n[f['id']]
 assert a['reference']==b['reference']==f['reference']
 assert hashlib.sha256((R/f['audio']).read_bytes()).hexdigest()==f['sha256']
 assert b['sha256']==f['sha256']
 if 'sha256' in a:assert a['sha256']==f['sha256']
 ref=units(f['reference'],f['language']);v2=units(a['transcript'],f['language']);vn=units(b['transcript'],f['language'])
 e2,en=edit(ref,v2),edit(ref,vn)
 assert e2==a.get('word_errors',a.get('errors')) and en==b['errors']
 elapsed2=a.get('asr_seconds',a.get('total_seconds'));elapsedn=b['asr_seconds']
 row={'case':f['id'],'suite':f['suite'],'category':f['category'],'language':f['language'],'audio':f['audio'],'duration_sec':f['seconds'],'sha256':f['sha256'],'metric':b['metric'],'reference_units':len(ref),'reference':f['reference'],'2B_transcript':a['transcript'],'Nano_transcript':b['transcript'],'2B_errors':e2,'Nano_errors':en,'2B_error_rate_pct':100*e2/len(ref),'Nano_error_rate_pct':100*en/len(ref),'2B_sec':elapsed2,'Nano_sec':elapsedn,'2B_rtfx':f['seconds']/elapsed2,'Nano_rtfx':f['seconds']/elapsedn,'Nano_speedup':elapsed2/elapsedn,'2B_chunks':a['chunks'],'Nano_chunks':b['chunks'],'2B_peak_RSS_MiB':a['peak_rss_mib'],'Nano_peak_RSS_MiB':b['peak_rss_mib'],'accuracy_winner':'Tie' if e2==en else ('2B' if e2<en else 'Nano'),'2B_differences':'\n'.join(diff(ref,v2,f['language'])) or 'Exact normalized match','Nano_differences':'\n'.join(diff(ref,vn,f['language'])) or 'Exact normalized match','models_disagree':'\n'.join(diff(v2,vn,f['language'])) or 'Identical normalized outputs'}
 rows.append(row)
with (D/'cohere-nano-vs-2b-comparison.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def agg(group):
 s=sum(x['duration_sec'] for x in group); t2=sum(x['2B_sec'] for x in group);tn=sum(x['Nano_sec'] for x in group);u=sum(x['reference_units'] for x in group)
 return {'cases':len(group),'audio':s,'2B_sec':t2,'Nano_sec':tn,'speedup':t2/tn,'2B_rtfx':s/t2,'Nano_rtfx':s/tn,'2B_errors':sum(x['2B_errors'] for x in group),'Nano_errors':sum(x['Nano_errors'] for x in group),'units':u,'2B_pct':100*sum(x['2B_errors'] for x in group)/u,'Nano_pct':100*sum(x['Nano_errors'] for x in group)/u,'2B_RSS':max(x['2B_peak_RSS_MiB'] for x in group),'Nano_RSS':max(x['Nano_peak_RSS_MiB'] for x in group),'wins_2B':sum(x['accuracy_winner']=='2B' for x in group),'wins_Nano':sum(x['accuracy_winner']=='Nano' for x in group),'ties':sum(x['accuracy_winner']=='Tie' for x in group)}
groups={'Complex English (WER)':agg(rows[:10]),'FLEURS (WER, 11 languages)':agg([x for x in rows[10:] if x['metric']=='WER']),'FLEURS (CER, 3 languages)':agg([x for x in rows[10:] if x['metric']=='CER'])}
alltime=agg(rows)
meta=json.load(open(R/'nano-meta.json'));weight=next(x for x in json.load(open(R/'nano-tree.json')) if x['path']=='model.safetensors')
assert hashlib.file_digest((R/'nano-model/model.safetensors').open('rb'),'sha256').hexdigest()==weight['lfs']['oid']
summary={'groups':groups,'timing_only_all':{k:v for k,v in alltime.items() if k not in ('2B_errors','Nano_errors','units','2B_pct','Nano_pct')},'model_load':models,'Nano_revision':meta['sha'],'Nano_weight_bytes':weight['size'],'Nano_sha256':weight['lfs']['oid'],'2B_revision':'e7a14c47621a0b2f905fe22e42f601ac0e218201','2B_weight_bytes':(R/'model/model.safetensors').stat().st_size,'2B_sha256':'fa297096a0ca09110b7d21c89a8987ed5e8bfbd377809221dd45f0da11319e30'}
(D/'comparison-summary.json').write_text(json.dumps(summary,indent=2))
e=html.escape
s=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cohere 450M vs 2B • Paired benchmark</title><style>body{font:16px/1.55 system-ui,sans-serif;background:#f4f7fb;color:#142438;max-width:1380px;margin:28px auto;padding:0 20px}h1{font-size:2.2em;line-height:1.1}h2{margin-top:26px}.sub{color:#53687d}table{border-collapse:collapse;width:100%;background:white;font-size:14px}th,td{padding:8px;border-bottom:1px solid #dce5ef;text-align:left}th{background:#17354b;color:white}.scroll{overflow-x:auto}article{background:white;border-radius:12px;padding:18px;margin:18px 0;border:1px solid #dbe4ee}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.copy{background:#eef3f8;border-radius:8px;padding:12px;white-space:pre-wrap;overflow-wrap:anywhere}.diff{white-space:pre-wrap;font-size:14px;color:#6b3524}audio{width:100%}code{overflow-wrap:anywhere}small{color:#52677c}@media(max-width:800px){.grid{grid-template-columns:1fr}}</style><body><h1>Cohere Transcribe 2: 450M Nano vs 2B</h1><p class="sub">24 paired cases • same exact input WAVs • local CPU inference • December 2026</p>''']
s.append(f'<h2>Results at a glance</h2><p>Nano: {models["Nano (450M)"]["parameters"]:,} parameters; weights {weight["size"]/1e9:.3f} GB. 2B: {models["2B"]["parameters"]:,} parameters; weights {summary["2B_weight_bytes"]/1e9:.3f} GB. Across all {alltime["cases"]} inputs ({alltime["audio"]:.2f}s), Nano took {alltime["Nano_sec"]:.2f}s versus 2B {alltime["2B_sec"]:.2f}s: {alltime["speedup"]:.2f}× speedup. Observed peak process RSS: Nano {alltime["Nano_RSS"]/1024:.2f} GiB; 2B {alltime["2B_RSS"]/1024:.2f} GiB.</p>')
s.append('<h2>Practical reading of the results</h2><ul><li><b>Both:</b> typed reference 0.003 millimeters became 0.03 mm-equivalent; rare names and homophones (principle/principal, stationary/stationery) failed in both. In fast technical speech both rendered causal mask as causal mass. Portuguese 120-second repeated fixture had three extra repeated passages in both models, so validate chunk boundaries and duplication before production use.</li><li><b>Nano:</b> the normal horror narration matched exactly after normalization, while 2B converted the spoken time to digits. In fast speech, however, Nano turned ninety-ninth into 90th; 2B correctly emitted 99th. Nano also struggled more with Vietnamese, Polish, Italian and Japanese in this sample.</li><li><b>2B:</b> generally lower error rates, but not uniformly best; Nano was better on German and Mandarin fixtures. Both were tied on English 120s, Korean, Spanish and Portuguese. 2B was slower than real time on aggregate in these CPU runs.</li><li><b>Recommendation:</b> Nano for low-resource general transcription; 2B when names, numbers or specialized terminology matter, but use human or independent validation for high-stakes values. This is not a confidence-calibrated routing test.</li></ul>')
s.append('<div class="scroll"><table><tr><th>Test group</th><th>Cases</th><th>2B error</th><th>Nano error</th><th>2B sec</th><th>Nano sec</th><th>Nano speedup</th><th>Accuracy wins (2B / Nano / tie)</th></tr>')
for group,g in groups.items():s.append(f'<tr><td>{e(group)}</td><td>{g["cases"]}</td><td>{g["2B_pct"]:.2f}% ({g["2B_errors"]}/{g["units"]})</td><td>{g["Nano_pct"]:.2f}% ({g["Nano_errors"]}/{g["units"]})</td><td>{g["2B_sec"]:.2f}</td><td>{g["Nano_sec"]:.2f}</td><td>{g["speedup"]:.2f}×</td><td>{g["wins_2B"]} / {g["wins_Nano"]} / {g["ties"]}</td></tr>')
s.append('</table></div><h2>Method and limitations</h2><ul><li>Both official models loaded locally in BF16 on AMD EPYC CPU, eight inference threads, same Transformers and PyTorch, explicit language, greedy verbatim decoding, max 512 new tokens per chunk. Previous 2B results are measured, not estimates; Nano is a later separate run on the same exact checked WAVs. Timings exclude model load, include preprocessing, generate and decode. Run-order/warm-cache differences mean timings are not controlled repeated averages.</li><li>Complex English uses the prior Gradium Phonon 31M TTS scripts; the fast and phone versions are derived from existing speech. Strict WER is agreement of written prompt with ASR, not an independently human-annotated transcript. Digits/spelled numbers and names may be pronounced differently; no normalization of numeral equivalence. Named entities, acronyms and numerical mistakes merit manual review.</li><li>14 multilingual 120s fixtures alternate two real FLEURS recordings per language then silence. They are not unique 2-minute natural conversations; small repeated sample is not a population benchmark. Word error rate (WER) for 11 languages, character error rate (CER) for Chinese, Japanese, Korean. Do not mix WER and CER into one aggregate.</li><li>Difference lists show a readable normalized sequence alignment, not necessarily minimum edit-distance alignment; numeric error rates use Levenshtein distance. The transcripts below are model outputs, not corrected.</li><li>Neither benchmark establishes diarization, overlap robustness, live streaming, unsupported-language quality or production SLA. Both official models support 14 languages. Bengali and Hindi are not officially supported.</li><li>Download the three audio evidence archives, extract all three into the same folder as this HTML; every audio player uses exact WAV and SHA-256 shown below. Full CSV includes input text, raw outputs, timings and differences.</li></ul>')
s.append(f'<p>Sources: <a href="https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano">Official Nano</a> · <a href="https://huggingface.co/CohereLabs/cohere-transcribe-2.0">Official 2B</a> · <a href="https://huggingface.co/gradium/phonon-31m-en">Phonon TTS</a><br>Nano revision <code>{meta["sha"]}</code>; verified weights SHA-256 <code>{weight["lfs"]["oid"]}</code><br>2B revision <code>{summary["2B_revision"]}</code>; verified weights SHA-256 <code>{summary["2B_sha256"]}</code></p>')
s.append('<h2>Every test • timings and accuracy</h2><div class="scroll"><table><tr><th>Case</th><th>Language</th><th>Audio sec</th><th>2B sec</th><th>Nano sec</th><th>Speedup</th><th>2B error %</th><th>Nano error %</th><th>Accuracy</th></tr>')
for r in rows:s.append(f'<tr><td><a href="#{r["case"]}">{e(r["case"])}</a></td><td>{r["language"]}</td><td>{r["duration_sec"]:.2f}</td><td>{r["2B_sec"]:.2f}</td><td>{r["Nano_sec"]:.2f}</td><td>{r["Nano_speedup"]:.2f}×</td><td>{r["2B_error_rate_pct"]:.2f}</td><td>{r["Nano_error_rate_pct"]:.2f}</td><td>{r["accuracy_winner"]}</td></tr>')
s.append('</table></div><h2>Exact input and both outputs</h2>')
for r in rows:
 s.append(f'<article id="{r["case"]}"><h2>{e(r["case"])}: {e(r["category"])}</h2><p>2B {r["2B_sec"]:.2f}s, {r["2B_error_rate_pct"]:.2f}% {r["metric"]} ({r["2B_errors"]}/{r["reference_units"]}); Nano {r["Nano_sec"]:.2f}s, {r["Nano_error_rate_pct"]:.2f}% ({r["Nano_errors"]}/{r["reference_units"]}). Accuracy: <b>{r["accuracy_winner"]}</b>.</p><audio controls preload="none" src="{r["audio"]}"></audio><small><a href="{r["audio"]}">Exact WAV</a> · SHA-256 <code>{r["sha256"]}</code></small><div class="grid">')
 for k,title in [('reference','Input reference'),('2B_transcript','2B raw output'),('Nano_transcript','Nano raw output')]:s.append(f'<div><h3>{title}</h3><div class="copy">{e(r[k])}</div></div>')
 s.append('</div><div class="grid">')
 for k,title in [('2B_differences','Where 2B differs'),('Nano_differences','Where Nano differs'),('models_disagree','Differences between models (2B → Nano)')]:s.append(f'<div><h3>{title}</h3><div class="diff">{e(r[k])}</div></div>')
 s.append('</div></article>')
s.append('</body></html>');(D/'cohere-nano-vs-2b-report.html').write_text(''.join(s),encoding='utf-8')
# Keep assets small enough for upload; full source WAVs preserved.
common=[D/'cohere-nano-vs-2b-report.html',D/'cohere-nano-vs-2b-comparison.csv',D/'comparison-summary.json',D/'input-manifest.json',D/'nano-results.jsonl',D/'run.py',D/'report.py',R/'nano-meta.json',R/'nano-tree.json']
for name,group,extra in [('english',rows[:10],[R/'complex-english/asr-results.jsonl',R/'complex-english/manifest.jsonl']),('languages-a',rows[10:17],[R/'two-minute/results.jsonl',R/'two-minute/manifest.json',R/'two-minute/wav-sha256.json']),('languages-b',rows[17:],[])]:
 z=D/f'cohere-compare-{name}-audio.zip'
 with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as f:
  for r in group:f.write(R/r['audio'],r['audio'])
  for p in (common if name=='english' else [])+extra:f.write(p,p.relative_to(D) if p.is_relative_to(D) else p.relative_to(R))
 with zipfile.ZipFile(z) as f:assert f.testzip() is None
 print(z.name,z.stat().st_size)
print(json.dumps(summary,indent=2))
for row in rows:print(row['case'],round(row['2B_sec'],2),round(row['Nano_sec'],2),round(row['2B_error_rate_pct'],2),round(row['Nano_error_rate_pct'],2),row['accuracy_winner'])
