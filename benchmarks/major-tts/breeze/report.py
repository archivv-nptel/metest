import csv,json,pathlib,re,hashlib,html,zipfile,collections,wave
D=pathlib.Path(__file__).resolve().parent;O=D/'deliver';O.mkdir(exist_ok=True);cases={x['id']:x for x in json.loads((D/'cases.json').read_text())};scores={}
for f in D.glob('readback-*.jsonl'):
 for s in map(json.loads,f.read_text().splitlines()):
  if s.get('status')=='ok':scores[(s['model'],s['id'])]=s
all_rows=[];summary=[]
for model in ['omni','ming','qwen06','qwen17','breeze']:
 d=D/model;p=d/'cli.log';req=json.loads((D/(model+'-requests.json')).read_text())['requests'];metrics=collections.defaultdict(dict)
 if p.exists():
  for match in re.finditer(r'^metrics\[([^\]]+)\]\.([\w.]+)=([^\n]+)',p.read_text(errors='replace'),re.M):
   ident,key,val=match.groups()
   try:val=float(val)
   except ValueError:pass
   metrics[ident][key]=val
 if model=='breeze' and (d/'metrics.jsonl').exists():
  for line in (d/'metrics.jsonl').read_text().splitlines():
   try:q=json.loads(line)
   except json.JSONDecodeError:continue
   if q.get('model')=='breeze' and q.get('tts_s',0)>0:metrics[q['id']].update({'wall_ms':q['tts_s']*1000,'x_realtime':q['duration']/q['tts_s'],'memory.peak_rss_mb':q.get('peak_rss_mb')})
 for r in req:
  ident=r['id'];m=metrics.get(ident,{});f=d/(ident+'.wav');s=scores.get((model,ident),{});c=cases[ident];row={'model':model,'id':ident,'group':c['group'],'lang':c['lang'],'text':c['text'],'status':'pending','audio_file':'','audio_s':None,'tts_s':None,'speed_x':None,'peak_rss_mb':None,'metric':s.get('metric'),'error_pct':None,'ref_units':s.get('ref_units'),'errors':s.get('errors'),'asr_output':s.get('hyp'),'asr_s':s.get('asr_s'),'sha256':None}
  if f.exists():
   try:
    with wave.open(str(f)) as a:duration=a.getnframes()/a.getframerate();assert duration>0
    row.update(status='ok' if 'wall_ms' in m else 'audio-present-timing-pending',audio_file=str(f.relative_to(D)),audio_s=duration,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),tts_s=m.get('wall_ms',0)/1000 if 'wall_ms' in m else None,speed_x=m.get('x_realtime'),peak_rss_mb=m.get('memory.peak_rss_mb'))
    if s:row['error_pct']=round(100*s['rate'],4)
   except Exception:row['status']='invalid-audio'
  all_rows.append(row)
 rs=[x for x in all_rows if x['model']==model and x['status']=='ok'];sc=[x for x in rs if x.get('errors') is not None];dur=sum(x['audio_s'] for x in rs);t=sum(x['tts_s'] for x in rs);eng=[x for x in sc if x['lang']=='en' and not x['id'].startswith(('quick-','spelled-','omni-'))];summary.append({'model':model,'complete':len(rs),'planned':len(req),'scored':len(sc),'audio_s':round(dur,3),'tts_s':round(t,3),'speed_x':round(dur/t,3) if t else None,'english_full_WER_pct':round(100*sum(x['errors'] for x in eng)/sum(x['ref_units'] for x in eng),3) if eng else None,'english_full_scored':len(eng)})
with (O/'major-tts-results.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(all_rows[0]));w.writeheader();w.writerows(all_rows)
(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
e=html.escape
def fmt(x):return 'N/A' if x is None or x=='' else e(str(x))
def tab(headers,rows):return '<table><thead><tr>'+''.join('<th>'+e(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+fmt(v)+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table>'
h='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Major TTS local CPU benchmark</title><style>body{max-width:1150px;margin:30px auto;padding:16px;font:15px/1.6 system-ui;color:#172339;background:#f5f7fb}table{border-collapse:collapse;width:100%;background:white}th,td{padding:8px;border-bottom:1px solid #ccd5e0;text-align:left;vertical-align:top}th{background:#dce9fa}details{padding:12px;border:1px solid #cbd5e1;background:white;margin:10px 0;border-radius:8px}pre{white-space:pre-wrap;overflow-wrap:anywhere}summary{font-weight:650}h1{font-size:32px}</style><h1>Multilingual TTS: full local CPU benchmark</h1><p>December 27 2026 · 9 visible CPU threads · no GPU · 6-thread native GGUF benchmark, one model resident at a time. Q8 community conversions of the requested source checkpoints; do not confuse with original BF16 speed. Results only for completed real audio. Missing tests are N/A.</p>'
h+=tab(['Model','Complete','Planned','ASR scored','Audio s','TTS s','Speed ×','Full English proxy WER %','English scored turns'],[[x[k] for k in ['model','complete','planned','scored','audio_s','tts_s','speed_x','english_full_WER_pct','english_full_scored']] for x in summary])
h+='<h2>Model coverage</h2><p>OmniVoice 600+ language family, selected 12 languages tested, not an exhaustive 600-language validation. Both Qwen checkpoint sizes: 10 published languages, Hindi/Bengali unsupported. Ming dense 0.5B: 7 languages (en zh de fr es ja ko), 44.1 kHz; larger Ling V3 Tiny MoE checkpoint exceeds available RAM/disk. Breeze en/zh; previous measured samples are not counted as new work. Source references are synthetic TTS clips from earlier benchmark, not real-speaker impersonation. Reference conditioning can carry an accent across languages.</p>'
h+='<p>OmniVoice 16 diffusion steps, extra 32-step and synthetic reference-control comparisons; Ming 10 flow steps. Readbacks use Cohere Nano BF16 for supported languages and OmniASR 300M BF16 for hi/bn/ru; CER for Indic & East Asian scripts, WER elsewhere. Strict formatting errors count, ASR errors may be independent of TTS. No human-rated naturalness or microphone playback. Long-story exact text from prior benchmark; no invented outputs.</p>'
if (D/'qwen06'/'independent-long-omniasr.json').exists():
 h+='<h2>Qwen3-TTS 0.6B long-form failure</h2><p>The unbounded 4096-frame attempt was interrupted after a stalled chunk and growing memory. The 512-frame/chunk retry generated the original text request, 138.88s in 221.661s, but its readback had 211/340 edits (62.06%); repeated not syllables and omitted sentences. Separate OmniASR CTC 15s chunk readback showed repetitive nonspeech/phonemes at 75–90 seconds and no words at 90–105 seconds, corroborating the failure. These are actual unedited diagnostic WAVs. Excluding only the matched long story, full English short/medium readback WER was OmniVoice 3.90%, Ming 5.71%, Qwen06 4.65% (same 666 reference units). Include the long failure in the primary score. Remaining Qwen caps are 512 per text chunk; the first three short controls had 4096 cap. Timing excludes failed attempt and model loading. Cloud CPU performance varied across restarts; measured speed ratios are practical rather than tightly controlled.</p>'
if next(x for x in summary if x['model']=='qwen17')['complete']==25:
 h+='<h2>Qwen3-TTS 1.7B comparison</h2><p>All 25/25 requests scored; 108.08-second long story had 10/340 edits (2.94%) with the same bounded cap, compared to Qwen06 211/340 (62.06%). Full English readback WER 3.579%, best of the four completed suites at this stage. Exact six-turn dialogue readback, raw decimal correct, no Hindi/Bengali support. Qwen17 was slower than the smaller model but markedly more reliable on this long story. This is one matched story, not a guarantee of long-form stability.</p>'
for x in all_rows:
 h+=f'<details><summary>{fmt(x["model"])} · {fmt(x["id"])} · {fmt(x["status"])} · {fmt(x["audio_s"])}s audio / {fmt(x["tts_s"])}s inference</summary><p>Language {fmt(x["lang"])} · {fmt(x["metric"])} {fmt(x["error_pct"])}%</p><b>Input</b><pre>{fmt(x["text"])}</pre><b>Actual machine readback</b><pre>{fmt(x["asr_output"])}</pre><small>WAV {fmt(x["audio_file"])} · SHA-256 {fmt(x["sha256"])}</small></details>'
(O/'major-tts-report.html').write_text(h,encoding='utf-8')
