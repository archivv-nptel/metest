import pathlib,json,csv,html,hashlib,wave,statistics,zipfile,os,sys
import numpy as np,soundfile as sf
D=pathlib.Path(__file__).parent;R=D/'results';models=['v2','streaming'];names=dict(arb='Arabic',ben='Bengali',cat='Catalan',ces='Czech',cmn='Mandarin Chinese',cym='Welsh',dan='Danish',deu='German',eng='English',est='Estonian',fin='Finnish',fra='French',hin='Hindi',ind='Indonesian',ita='Italian',jpn='Japanese',kor='Korean',mlt='Maltese',nld='Dutch',pes='Western Persian',pol='Polish',por='Portuguese',ron='Romanian',rus='Russian',slk='Slovak',spa='Spanish',swe='Swedish',swh='Swahili',tel='Telugu',tgl='Tagalog',tha='Thai',tur='Turkish',ukr='Ukrainian',urd='Urdu',uzn='Northern Uzbek',vie='Vietnamese')
readback={}
if (R/'speech-readback.jsonl').exists():
 readback={(r['model'],r['id'],r['lang']):r for r in map(json.loads,(R/'speech-readback.jsonl').read_text().splitlines()) if r['status']=='ok'}
allrows=[];groups=[]
for model in models:
 out=R/model;log=out/'results.jsonl'
 if not log.exists():continue
 # latest actual outcome for each requested pair, never replace failures with invented outputs
 records={ (r['id'],r['target']):r for r in map(json.loads,log.read_text().splitlines()) if 'id' in r and 'target' in r };orig=dict(records)
 for r in records.values():
  r=dict(r,model=model);key=(model,r['id'],r['target']);a=readback.get(key,{})
  r.update(asr_readback=a.get('readback'),readback_cer_pct=a.get('cer_pct'),readback_edits=a.get('error_count'),readback_units=a.get('units'))
  if r['status']=='ok':
   f=out/r['output_audio'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256_output'];w=wave.open(str(f));assert w.getframerate()==16000 and w.getnchannels()==1 and abs(w.getnframes()/16000-r['output_seconds'])<1e-6
  allrows.append(r)
 for src,target in sorted({(r['source_lang'],r['target']) for r in records.values() if not r['id'].startswith('long-')}):
  cases=sorted([r for r in records.values() if r['source_lang']==src and r['target']==target and not r['id'].startswith('long-')],key=lambda x:x['id']);success=[r for r in cases if r['status']=='ok'];goal=2 if src=='eng' else 3
  row=dict(model=model,source=src,target=target,goal=goal,success=len(success),attempts=len(cases),input_seconds=sum(r['seconds'] for r in success),output_seconds=sum(r['output_seconds'] for r in success),inference_seconds=sum(r['inference_seconds'] for r in success),audio=None)
  if len(success)==goal:
   parts=[]
   for r in success:parts.extend([sf.read(out/r['output_audio'],dtype='float32')[0],np.zeros(4800,np.float32)])
   x=np.concatenate(parts[:-1]);name=f'{model}-{src}-to-{target}-conversation.wav';f=out/name;sf.write(f,x,16000,subtype='PCM_16');row['audio']=name;row['combined_seconds']=len(x)/16000;row['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
  if success:row['source_realtime_speed']=row['input_seconds']/row['inference_seconds']
  vals=[r for r in success if r.get('first_audio_compute_s') is not None]
  if vals:row['median_first_audio_compute']=statistics.median(r['first_audio_compute_s'] for r in vals);row['median_source_consumed_at_first_audio']=statistics.median(r['first_audio_source_s'] for r in vals)
  groups.append(row)
 # Long segmented conversations only for streaming, prior v2 evidence supplied separately.
 for target in ['hin','ben']:
  ls=sorted([r for r in records.values() if r['id'].startswith('long-') and r['target']==target and r['status']=='ok'],key=lambda r:int(r['id'].rsplit('-',1)[1]))
  if len(ls)==8:
   parts=[]
   for r in ls:parts.extend([sf.read(out/r['output_audio'],dtype='float32')[0],np.zeros(3200,np.float32)])
   x=np.concatenate(parts[:-1]);f=out/f'{model}-english-to-{target}-long-conversation.wav';sf.write(f,x,16000,subtype='PCM_16')
   groups.append(dict(model=model,source='eng-120s',target=target,goal=8,success=8,attempts=8,input_seconds=sum(r['seconds'] for r in ls),output_seconds=sum(r['output_seconds'] for r in ls),combined_seconds=len(x)/16000,inference_seconds=sum(r['inference_seconds'] for r in ls),audio=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),source_realtime_speed=120/sum(r['inference_seconds'] for r in ls),median_first_audio_compute=statistics.median(r['first_audio_compute_s'] for r in ls),median_source_consumed_at_first_audio=statistics.median(r['first_audio_source_s'] for r in ls)))
if not allrows:raise RuntimeError('No real rows yet')
for fname,rows in [('seamless-language-comparison.csv',groups),('seamless-exact-turns.csv',allrows)]:
 keys=list(dict.fromkeys(k for r in rows for k in r));
 with (R/fname).open('w',newline='',encoding='utf-8-sig') as f:w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
(R/'seamless-summary.json').write_text(json.dumps(groups,ensure_ascii=False,indent=2));e=html.escape
h=['<!doctype html><html><meta charset="utf-8"><title>Seamless translation benchmark</title><style>body{font:16px system-ui;max-width:1150px;margin:auto;padding:24px;color:#152638}table{border-collapse:collapse;width:100%}td,th{border:1px solid #cbd5e1;padding:6px;vertical-align:top}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f2f5fa;padding:9px}h1,h2{color:#18365a}</style><h1>Seamless direct speech translation: local CPU evidence</h1><p>Matched two-turn dialogue: same English speech and source waveform for every speech target. Native Hindi and Bengali three-turn inputs translated to English and each other. The official 36 speech target codes are distinct from the 101 accepted speech source languages; this suite covers all 36 target codes, not every possible source-target combination. The direct output voice may not preserve speaker gender. Neither translation model is a general conversational LLM. Speech is synthesized by the model’s own unit decoder and vocoder, not an external TTS. Timing is actual wall-clock, excludes download and load. V2 is offline; for Streaming, first-audio computation elapsed and source consumed at first output are reported separately; batch-speed injection isn’t a microphone test. OmniASR independent readback CER, if measured, checks fidelity to decoder-produced target text; it is not source-to-target translation accuracy. No human native-speaker ratings.</p><h2>Per-language actual outputs</h2><table><tr><th>Model</th><th>Direction</th><th>Valid calls</th><th>Input sec</th><th>Output sec</th><th>Inference sec</th><th>Source speed</th><th>First audio compute / source consumed</th><th>File</th></tr>']
for g in groups:
 fname=g.get('audio') or 'not complete';a=g.get('median_first_audio_compute');b=g.get('median_source_consumed_at_first_audio');s=g.get('source_realtime_speed');h.append(f'<tr><td>{e(g["model"])}</td><td>{e(names.get(g["source"],g["source"]))} → {e(names.get(g["target"],g["target"]))}</td><td>{g["success"]}/{g["goal"]}</td><td>{g["input_seconds"]:.2f}</td><td>{g.get("output_seconds",0):.2f}</td><td>{g["inference_seconds"]:.2f}</td><td>{f"{s:.3f}×" if s else "N/A"}</td><td>{f"{a:.2f} / {b:.2f}s" if a is not None else "N/A"}</td><td>{e(fname)}</td></tr>')
h.append('</table><h2>Actual turn-by-turn records</h2>')
for r in allrows:
 h.append(f'<h3>{e(r["model"])}: {e(r["id"])} → {e(names.get(r["target"],r["target"]))}: {e(r["status"])}</h3><p><b>Input</b>: {e(r["reference"])}</p><p><b>Decoded target text</b>: {e(str(r.get("translation_text", "N/A")))}</p><p><b>Independent readback</b>: {e(str(r.get("asr_readback") or "N/A"))}</p><pre>{e(json.dumps({k:v for k,v in r.items() if k not in ["reference","translation_text","asr_readback","traceback"]},ensure_ascii=False,indent=2))}</pre>')

if (D/'v2-diagnostic-notes.md').exists(): h.append('<h2>Verified semantic failure observations</h2><pre>'+e((D/'v2-diagnostic-notes.md').read_text())+'</pre>')
h.append('</html>');(R/'seamless-comparison-report.html').write_text('\n'.join(h))
# Archive exact original input, raw model turn WAV + joined clips, scripts/metadata, logs; do not include weights.
for model in models:
 out=R/model
 if not (out/'results.jsonl').exists():continue
 archive=R/f'seamless-{model}-all-conversations.zip'
 with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for f in sorted((D/'input').glob('*')):z.write(f,'input/'+f.name)
  for f in sorted(out.glob('*')):
   if f.is_file():z.write(f,model+'/'+f.name)
  for f in sorted(D.glob('*.py')):z.write(f,'scripts/'+f.name)
  if (D/'v2-diagnostic-notes.md').is_file():z.write(D/'v2-diagnostic-notes.md','reports/v2-diagnostic-notes.md')
  for f in sorted((D/'metadata').glob('*.json')):z.write(f,'metadata/'+f.name)
  for f in sorted(D.glob('streaming-*.log')):z.write(f,'logs/'+f.name)
  for f in sorted(D.glob('convert-streaming-*.log')):z.write(f,'logs/'+f.name)
  for f in sorted(D.glob('download-streaming-*.log')):z.write(f,'logs/'+f.name)
  if model=='streaming':
   for f in sorted((D/'previous'/'evidence').glob('en-0?.wav')):z.write(f,'long-input/'+f.name)
   for n in ['source.json','english-input-120s.wav','benchmark-summary.json','source-asr.json']:
    f=D/'previous'/'evidence'/n
    if f.exists():z.write(f,'long-input/'+f.name)
  for f in [R/'seamless-language-comparison.csv',R/'seamless-exact-turns.csv',R/'seamless-comparison-report.html',R/'speech-readback.jsonl']:
   if f.is_file():z.write(f,'reports/'+f.name)
 with zipfile.ZipFile(archive) as z:assert z.testzip() is None;print(model,'archive',archive.stat().st_size,len(z.namelist()),flush=True)
 print(model,'valid turns',sum(r['model']==model and r['status']=='ok' for r in allrows),'completed short conversations',sum(g['model']==model and g['audio'] is not None and g['source']!='eng-120s' for g in groups),flush=True)
