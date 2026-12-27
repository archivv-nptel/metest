from bench import *
import csv,html,statistics,collections,zipfile,hashlib
rub=json.loads((D/'rubric.json').read_text()); qr=json.loads((D/'quality_review.json').read_text())
def esc(x):return html.escape(str(x if x is not None else ''))
def fmt(x,n=2):return '—' if x is None else f'{x:.{n}f}' if isinstance(x,(int,float)) else esc(x)
def player(name):
 return f'<audio controls preload="none" src="audio/{esc(name)}"></audio><br><code>{esc(name)}</code>' if name and (OUT/name).exists() else '—'
def table(headers,values):return '<table><thead><tr>'+''.join(f'<th>{esc(h)}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in values)+'</tbody></table>'
phases=['inputs','tts','asr','llm','translation','relay-llm','reply-tts','reply-asr']
data={phase:records(phase) for phase in phases}
for k,v in data.items():data[k]=[r for r in v if r.get('id')]
# Construct actual same-language conversations and translated variants (never fill missing replies).
def combine(name,files):
 parts=[]
 for f in files:
  if not f or not (OUT/f).exists():return None
  if parts:parts.append(np.zeros(8000,np.float32))
  parts.append(pcm(OUT/f,24000))
 if not parts:return None
 return save(name,np.concatenate(parts),24000)['audio']
def find(phase,**kw):return next((r for r in data[phase] if r.get('status')=='ok' and all(r.get(k)==v for k,v in kw.items())),{})
conversations=[]
for c in CASES:
 for mdl in ('mythos','base','lfm'):
  files=[];trans_files=[];relay_files=[];relay_native=[]
  for i,_ in enumerate(c['turns'],1):
   ident=key(c,i);inp=find('inputs',id=ident).get('audio');reply=find('reply-tts',id=ident+'-'+mdl+'-actual').get('audio');translated=find('translation',kind='s2st',id=ident).get('audio');treply=find('translation',id=ident,kind='reply',model=mdl).get('audio');rreply=find('reply-tts',id=ident+'-'+mdl+'-relay').get('audio');nr=find('translation',id=ident,kind='relay-reply',model=mdl).get('audio')
   files.extend([inp,reply]);trans_files.extend([translated,treply]);relay_files.extend([translated,rreply]);relay_native.extend([inp,nr])
  for route,fs in [('native',files),('translated',trans_files)] if c['lang']=='en' else [('native',files),('english-relay',relay_files),('native-relay',relay_native)]:
   f=combine('conversation-'+c['id']+'-'+mdl+'-'+route,fs)
   if f:conversations.append(dict(id=c['id'],model=mdl,route=route,audio=f,audio_seconds=sf.info(OUT/f).duration))
# canonical raw CSV including all strings, transcripts and timings, including failed tests.
csvrows=[]
for phase,rr in data.items():
 for r in rr:csvrows.append(dict(stage=phase,**r))
csvrows += [dict(stage='conversation',**r) for r in conversations]
fields=list(dict.fromkeys(k for r in csvrows for k in r))
with (D/'ten-scenario-comparison.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()} for r in csvrows)
# Raw test count by model and metric grouping, not conflating languages or retries.
groups=collections.defaultdict(list)
for r in data['asr']:
 if r.get('status')=='ok' and r.get('kind')=='primary':groups[(r['model'],r['lang'],r['metric'])].append(r)
asrsummary=[]
for (model,lang,metric),rr in sorted(groups.items()):
 asrsummary.append([esc(model),esc(lang),esc(metric),str(len(rr)),f"{100*sum(r['edits'] for r in rr)/sum(r['reference_units'] for r in rr):.2f}%",fmt(sum(r['seconds'] for r in rr)),fmt(statistics.median(r['seconds'] for r in rr)),fmt(sum(r['audio_seconds'] for r in rr)/sum(r['seconds'] for r in rr))])
ts=[]
for model in sorted({r['model'] for r in data['tts']}):
 rr=[r for r in data['tts'] if r['model']==model and r.get('status')=='ok']
 if rr:ts.append([esc(model),str(len(rr)),fmt(sum(r['audio_seconds'] for r in rr)),fmt(sum(r['seconds'] for r in rr)),fmt(sum(r['audio_seconds'] for r in rr)/sum(r['seconds'] for r in rr)),fmt(statistics.median([r['first_pcm_seconds'] for r in rr if r.get('first_pcm_seconds') is not None])) if any(r.get('first_pcm_seconds') is not None for r in rr) else 'N/A'])
ll=[]
for phase in ['llm','relay-llm']:
 for model in ('mythos','base','lfm'):
  for mode in sorted({r['mode'] for r in data[phase] if r['model']==model}):
   rr=[r for r in data[phase] if r['model']==model and r.get('mode')==mode and r.get('status')=='ok']
   if rr:ll.append([esc(model),esc(mode),str(len(rr)),fmt(statistics.median(r['seconds'] for r in rr)),fmt(statistics.median([r['first_text_ms'] for r in rr if r.get('first_text_ms') is not None])/1000) if any(r.get('first_text_ms') is not None for r in rr) else 'N/A'])
tl=[]
for (kind,target) in sorted({(r['kind'],r['target']) for r in data['translation']}):
 rr=[r for r in data['translation'] if r['kind']==kind and r['target']==target and r.get('status')=='ok']
 if rr:tl.append([esc(kind),esc(target),str(len(rr)),fmt(sum(r['seconds'] for r in rr)),fmt(sum(r['audio_seconds'] for r in rr)),fmt(statistics.median(r['seconds'] for r in rr))])
manual=D/'assessment.txt'; assessment=manual.read_text() if manual.exists() else 'Manual semantic review pending; all raw outputs are below.'
head='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ten-scenario speech stack benchmark</title><style>body{font:15px/1.55 system-ui,sans-serif;color:#203347;background:#edf3f8;margin:24px auto;max-width:1200px;padding:0 16px}h1,h2,h3{color:#124064}section{background:white;border-radius:12px;padding:20px;margin:16px 0}table{border-collapse:collapse;width:100%;table-layout:auto;font-size:13px;overflow-wrap:anywhere}th,td{padding:8px;vertical-align:top;border-bottom:1px solid #cdd9e3;text-align:left}th{background:#eaf3fb}audio{width:250px;max-width:100%}code{font-size:11px}pre{white-space:pre-wrap;overflow-wrap:anywhere}.small{color:#526a7e}</style></head><body>'''
htmlout=[head,'<h1>Ten-scenario local speech-stack benchmark</h1><p>Same CPU environment, no external inference. Actual audio and raw text, not illustrative transcripts. 10 scenarios, 11 turns; four primary STT engines, three local LLM checkpoints, nine TTS voice configurations (plus a decimal normalization control), Seamless native translation, separate Mandarin voice probe.</p>','<section><h2>Executive assessment</h2><pre>'+esc(assessment)+'</pre><p>Using synthetic speech and read-back ASR; strict WER/CER includes differences in number formatting and written punctuation normalization. TTS intelligibility scores are recognizer proxies, not human listening or MOS. Generation timing excludes cold model load; first audio for batch models is not streaming. No physical microphone, carrier, or live network test. Models are subject to their respective licenses, including noncommercial restrictions.</p></section>','<section><h2>Verified local weight inventory</h2>'+table(['Model','Bytes / runtime'],[[esc(k),esc(f'{v:,}' if isinstance(v,int) else v)] for k,v in json.loads((D/'metadata/model-sizes.json').read_text()).items()])+'</section><section><h2>STT primary inputs</h2>'+table(['Model','Language','Metric','Clips','Error %','Total seconds','Median seconds','Realtime ×'],asrsummary)+'<h2>TTS matched and language-specific</h2>'+table(['Model','Clips','Audio seconds','Generation seconds','Realtime ×','Median first PCM (s)'],ts)+'<h2>LLM</h2>'+table(['Model','Input mode','Turns','Median total (s)','Median first text (s)'],ll)+'<h2>SeamlessM4T v2 Large</h2>'+table(['Route','Target','Clips','Total inference (s)','Audio (s)','Median inference (s)'],tl)+'</section>']
for c in CASES:
 htmlout.append('<section><h2>'+esc(c['id'])+' · '+esc(c['lang'])+'</h2>')
 for i,txt in enumerate(c['turns'],1):
  ident=key(c,i);inp=find('inputs',id=ident)
  htmlout.append('<h3>Turn '+str(i)+'</h3><p><b>Reference:</b> '+esc(txt)+'</p><p><b>Acceptance:</b> '+esc(rub.get(ident,''))+'</p><p><b>Translation review:</b> '+esc(qr['translation_source'].get(ident,''))+'</p><p><b>LLM manual assessment:</b> '+esc(qr['direct'].get(ident,{}))+'<br><b>Relay:</b> '+esc(qr['relay'].get(ident,{}))+'</p><p><b>Input:</b> '+esc(inp.get('condition','Not generated'))+'<br>'+player(inp.get('audio'))+'</p>')
  htmlout.append('<h4>Matched TTS inputs</h4>'+table(['Model','Seconds','First PCM','Actual audio'],[[esc(r['model']),fmt(r.get('seconds')),fmt(r.get('first_pcm_seconds')),player(r.get('audio')) if r.get('status')=='ok' else esc(r.get('error'))] for r in data['tts'] if r['id']==ident]))
  htmlout.append('<h4>STT actual transcripts</h4>'+table(['Model / condition','Seconds','Error','Transcript'],[[esc(r['model']+' / '+r['kind']+' / '+r['audio']),fmt(r.get('seconds')),fmt(100*r['error_rate'])+'%' if 'error_rate' in r else '—',esc(r.get('transcript',r.get('error')))] for r in data['asr'] if r['id']==ident]))
  htmlout.append('<h4>LLM actual output and text-only controls</h4>'+table(['Model / input','Seconds','Exact user text','Actual reply','Reply audio'],[[esc(r['model']+' / '+r['mode']),fmt(r.get('seconds')),esc(r.get('user_text')),esc(r.get('reply',r.get('error'))),player(find('reply-tts',id=ident+'-'+r['model']+'-'+r['mode']).get('audio'))] for phase in ('llm','relay-llm') for r in data[phase] if r['id']==ident]))
  htmlout.append('<h4>Native translation</h4>'+table(['Route / model','Target','Inference seconds','Source text/reference','Actual intermediate translation','Actual audio'],[[esc(r['kind']+' / '+str(r.get('model') or 'Seamless')),esc(r['target']),fmt(r.get('seconds')),esc(r.get('reference')),esc(r.get('translation_text',r.get('error'))),player(r.get('audio'))] for r in data['translation'] if r['id']==ident]))
  htmlout.append('<h4>Output audio read-back (recognizer proxy)</h4>'+table(['Engine / recording','Recognized text','Reference text','Strict error','Seconds'],[[esc(r['model']+' / '+r['audio']),esc(r.get('transcript',r.get('error'))),esc(r.get('ref')),fmt(100*r['error_rate'])+'%' if 'error_rate' in r else '—',fmt(r.get('seconds'))] for r in data['reply-asr'] if r['id']==ident or r['id'].startswith(ident+'-')]))
 htmlout.append('<h3>Full conversation recordings</h3>'+table(['Local LLM','Route','Duration','Audio'],[[esc(r['model']),esc(r['route']),fmt(r['audio_seconds']),player(r['audio'])] for r in conversations if r['id']==c['id']])+'</section>')
extra=[r for r in data['tts'] if r['id'].startswith('11-') or r['id'].endswith('-short')]
if extra:htmlout.append('<section><h2>Breeze bounded short diagnostics (not matched full prompts)</h2>'+table(['Model','Reference','Seconds','Audio'],[[esc(r['model']),esc(r.get('reference')),fmt(r.get('seconds')),player(r.get('audio'))+'<br>'+esc(next((a.get('transcript') for a in data['asr'] if a.get('audio')==r.get('audio') and a.get('status')=='ok'),'Read-back not available'))] for r in extra])+'</section>')
htmlout.append('<section><h2>Complete artifacts</h2><p>CSV includes every recorded turn, including errors. JSONL files contain raw per-stage metrics and exact text. Audio files are all measured PCM clips. Conversation files concatenate source and generated replies with silence between speakers. Extract all ZIPs to one folder to open every audio link. No model weights are included.</p></section></body></html>')
(D/'ten-scenario-report.html').write_text(''.join(htmlout),encoding='utf8')
# Manifest and split archives so each actual audio can be retrieved without huge individual files.
manifest=[]
for f in sorted(OUT.glob('*.wav')):
 a,s=sf.read(f,dtype='float32');assert len(a) and np.isfinite(a).all()
 manifest.append(dict(name=f.name,seconds=len(a)/s,sample_rate=s,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
(D/'audio-manifest.json').write_text(json.dumps(manifest,indent=2))
# Package each scenario, max ~20MB compressed; use 5 grouped archives if feasible.
deliver=D/'deliver';deliver.mkdir(exist_ok=True)
files=[f for f in D.iterdir() if f.is_file() and f.suffix in ('.py','.json','.jsonl','.csv','.html','.sh','.txt') and not f.name.startswith('flite-temporary')]
with zipfile.ZipFile(deliver/'ten-scenario-report-and-evidence.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in files:z.write(f,f.name)
 for f in (D/'metadata').glob('*.json'):z.write(f,'metadata/'+f.name)
 for f in D.glob('*.log'):z.write(f,'logs/'+f.name)
 assert True
for c in CASES+[{'id':'11-mandarin-probe'}]:
 fs=[f for f in OUT.glob('*.wav') if c['id'] in f.name]
 if fs:
  with zipfile.ZipFile(deliver/(c['id']+'-all-audio.zip'),'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
   for f in fs:z.write(f,'audio/'+f.name)
for f in deliver.glob('*.zip'):
 with zipfile.ZipFile(f) as z:assert z.testzip() is None
print(json.dumps(dict(rows=len(csvrows),audio=len(manifest),conversation_count=len(conversations),zip_files=[(p.name,p.stat().st_size) for p in deliver.glob('*.zip')],duration=sum(x['seconds'] for x in manifest)),ensure_ascii=False))
