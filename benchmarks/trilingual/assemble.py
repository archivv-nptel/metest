import os,sys,time,json,pathlib,subprocess,math,zipfile,hashlib,statistics,csv,unicodedata,html
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
D=pathlib.Path(__file__).resolve().parent;O=D/'audio';CASES=json.loads((D/'cases.json').read_text());ROWS={r['id']:r for r in map(json.loads,(D/'records.jsonl').read_text().splitlines())}
def norm(s,lang):
 s=' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in unicodedata.normalize('NFKC',s).casefold()).split())
 return list(s.replace(' ','')) if lang in ('hi','bn') else s.split()
def ed(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
def assemble(c):
 id=c['id'];items=[]
 for i,t in enumerate(c['turns'],1):
  b=id+'-'+str(i)
  # All four audible pieces per conversation. For Hindi-Bengali, the English
  # intermediate/LLM speech is retained as a separate evidence clip only.
  suffixes=['-source','-direct','-reply-en','-reply-hi'] if c['source']=='en' else ['-source','-direct','-reply-en','-reply-bn'] if c['source']=='bn' else ['-source','-direct','-reply-bn','-reply-hi']
  for suffix in suffixes:
   raw=ROWS[b+suffix];chosen=raw
   def script_ok(r):
    return r['lang']=='en' or any(('\u0900'<=ch<='\u097f') if r['lang']=='hi' else ('\u0980'<=ch<='\u09ff') for ch in r['text'])
   if not script_ok(raw):
    candidates=[b+'-pivot-bn',b+'-pivot-bn-fallback'] if c['source']=='hi' and suffix=='-direct' else [raw['id']+'-fallback']
    for cand in candidates:
     if cand in ROWS and script_ok(ROWS[cand]):chosen=ROWS[cand];break
   items.append(chosen)
 a=[];timeline=[];cursor=0
 for r in items:
  x,sr=sf.read(O/r['audio'],dtype='float32');assert np.isfinite(x).all() and x.ndim==1
  g=math.gcd(sr,16000);x=resample_poly(x,16000//g,sr//g) if sr!=16000 else x
  x*=min(.10/max(np.sqrt(np.mean(x*x)),1e-6),.95/max(np.max(abs(x)),1e-6))
  timeline.append(dict(id=r['id'],start=cursor/16000,end=(cursor+len(x))/16000))
  a.extend([x,np.zeros(6400,np.float32)]);cursor+=len(x)+6400
 x=np.concatenate(a[:-1]);natural=len(x)/16000;factor=natural/120
 assert .70<=factor<=1.60,(id,natural,factor)
 raw=D/(id+'-natural.wav');sf.write(raw,x,16000,subtype='PCM_16')
 out=D/(id+'-2min.wav')
 subprocess.run(['ffmpeg','-v','error','-nostdin','-y','-i',str(raw),'-af',f'atempo={factor:.10f},apad,atrim=end_sample=1920000','-ar','16000','-ac','1',str(out)],check=True)
 y,sr=sf.read(out,dtype='float32');assert y.ndim==1 and sr==16000 and len(y)==1920000 and np.isfinite(y).all()
 meta=dict(id=id,natural_seconds=natural,tempo_factor=factor,exact_seconds=len(y)/sr,size=out.stat().st_size,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),timeline=[{**t,'start':t['start']/factor,'end':t['end']/factor} for t in timeline]);(D/(id+'-meta.json')).write_text(json.dumps(meta,indent=2));print(json.dumps({k:v for k,v in meta.items() if k!='timeline'}),flush=True)
 return meta
def report(metas):
 out=['# English, Hindi and Bengali speech translation tests','Three original two-minute conversations with 4 exchanges each. Every raw model output is preserved in the evidence. If a direct translation emits the wrong script, the conversation montage uses a successfully generated English-pivot or text-to-speech fallback when available. No model text is silently replaced with an authored translation. User prompts and fictional scenario facts were authored by Dot; actual Mythos answers, Seamless speech and Cohere/Omni readbacks were generated locally. No real transactions or live microphone. The two-minute durations are edited montages, not inference performance. Cohere Nano does NOT support Hindi/Bengali natively; for those direct ASR/readbacks we use OmniASR. English relay uses Cohere Nano. Native LLM comparisons use direct OmniASR transcripts; answers are diagnostic text, not used in the main recordings.']
 for c,m in zip(CASES,metas):
  out += [f'## {c["topic"]}',f'Audio {c["id"]}-2min.wav: exact 120.000 seconds. Natural {m["natural_seconds"]:.2f}s, tempo {m["tempo_factor"]:.3f}x. Four exchanges. Selected audio IDs and approximate timestamps are recorded in the metadata and below. Voice source: English and Hindi Phonon 40M; Bengali MMS-TTS; English reply Phonon 40M Maeve; translated audio from Seamless.']
  out.append('Montage selection: '+', '.join(f'{v["start"]:.1f}s {v["id"]}' for v in m['timeline']))
  for i,t in enumerate(c['turns'],1):
   b=c['id']+'-'+str(i);out.append(f'### Exchange {i}\nIntended source: {t["text"]}\n\nReference English / expected content: {t["reference_en"]}')
   for id,r in ROWS.items():
    if not id.startswith(b+'-'):continue
    out.append(f'**{id.removeprefix(b+"-")}** ({r["model"]}; {r["seconds"]:.3f}s)\n\n{r["text"]}'+(f'\n\nActual LLM input: {r["input_text"]}' if r['stage']=='llm' else '')+(f'\n\nRaw audio duration: {r["audio_seconds"]:.3f}s' if 'audio' in r else '')+(f'\n\nModel raw: {r["raw"]}' if 'raw' in r and r['raw']!=r['text'] else ''))
  sums={}
  for r in ROWS.values():
   if not r['id'].startswith(c['id']):continue
   k=r['stage'];s=sums.setdefault(k,[0,0]);s[0]+=1;s[1]+=r['seconds']
  out.append('Measured model inference totals (excluding setup): '+', '.join(f'{k} {v[0]} calls / {v[1]:.2f}s' for k,v in sums.items()))
 out.append('## Interpretation\nSpeech translation intermediate text is not proof of intelligibility; each available speech clip is also independently read back. The readback WER or CER compares generated speech to the intended text or intermediate text, not translation semantic accuracy. Manual findings are listed separately in the quality-review section.')
 quality=D/'quality-review.md'
 if quality.exists():out.append(quality.read_text())
 (D/'trilingual-conversations-and-test-report.md').write_text('\n\n'.join(out))
 with (D/'trilingual-results.csv').open('w',newline='') as f:
  fields=['id','stage','model','lang','source_id','input_text','text','reference','reference_en','seconds','audio','audio_seconds','metric','edits','reference_units','error_rate','finish','eos']
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader()
  for r in ROWS.values():
   row=r.copy()
   if r['stage']=='readback':
    a,b=norm(r['reference'],r['lang']),norm(r['text'],r['lang']);e=ed(a,b);row.update(metric='CER' if r['lang'] in ('bn','hi') else 'WER',edits=e,reference_units=len(a),error_rate=e/max(len(a),1))
   w.writerow(row)
 for c,m in zip(CASES,metas):
  id=c['id'];dest=D/(id+'-raw-evidence.zip')
  with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
   for r in ROWS.values():
    if r['id'].startswith(id) and r.get('audio'):z.write(O/r['audio'],'audio/'+r['audio'])
   z.write(D/(id+'-meta.json'));z.writestr('records.jsonl','\n'.join(json.dumps(r,ensure_ascii=False) for r in ROWS.values() if r['id'].startswith(id))+'\n')
  with zipfile.ZipFile(dest) as z:assert z.testzip() is None;print(dest.name,dest.stat().st_size,len(z.namelist()))
 with zipfile.ZipFile(D/'translation-test-reproducibility.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for p in ['cases.json','tri.py','run.sh','assemble.py','records.jsonl','trilingual-conversations-and-test-report.md','trilingual-results.csv','prior/metadata/verified-conversion.json','download.log','quality-review.md']:
   if (D/p).exists():z.write(D/p,p)
 with zipfile.ZipFile(D/'translation-test-reproducibility.zip') as z:assert z.testzip() is None
if __name__=='__main__':report([assemble(c) for c in CASES])
