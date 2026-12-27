import pathlib,json,csv,html,statistics,hashlib,zipfile,unicodedata,sys
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from math import gcd
p=pathlib.Path('evidence');rows=[json.loads(x) for x in (p/'results.jsonl').read_text().splitlines()]
langs={'hi':'Hindi','bn':'Bengali','es':'Spanish','fr':'French'}
esc=lambda s:html.escape(str(s if s is not None else 'N/A'))
asr=[r for r in rows if r['stage']=='asr']
ins={(r['lang'],r['turn']):r for r in rows if r['stage']=='input'}
dialogues=[r for r in rows if r['stage'] in ('dialogue','omni_dialogue','qwen_dialogue')]
def median(lst):return round(statistics.median(lst),2) if lst else 'N/A'
def average(lst):return round(statistics.mean(lst),2) if lst else 'N/A'
def table(headers,values):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in v)+'</tr>' for v in values)+'</tbody></table></div>'
def au(file):
 return '<audio controls preload="none" src="evidence/'+esc(file)+'"></audio>' if file and (p/file).exists() else 'N/A'
def stage_asr(row):
 model={'dialogue':'Whisper small INT8','omni_dialogue':'OmniASR CTC 300M BF16','qwen_dialogue':'OmniASR CTC 300M BF16'}[row['stage']]
 matches=[a for a in asr if a['model']==model and a['lang']==row['lang'] and a['turn']==row['turn'] and a['mode'] in ('forced','auto(no hint)')]
 return matches[-1]['ms'] if matches else None
for r in dialogues:
 t=stage_asr(r);r['asr_ms']=t;r['sequential_first_audio_ms']=round(t+r['llm_total_ms']+r['first_ms'],2) if t is not None and 'first_ms' in r else None
 r['sequential_complete_ms']=round(t+r['llm_total_ms']+r['total_ms'],2) if t is not None and 'total_ms' in r else None
keys=sorted({k for r in rows for k in r})
with open('multilingual-results.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
summary=[]
for lang,name in langs.items():
 for model in sorted({a['model'] for a in asr}):
  for mode in sorted({a['mode'] for a in asr if a['model']==model and a['lang']==lang and 'mode' in a}):
   v=[a for a in asr if a['lang']==lang and a['model']==model and a.get('mode')==mode and a['turn']<=3 and 'cer_pct' in a]
   summary.append([name,model,mode,len(v),average([a['cer_pct'] for a in v]),median([a['ms'] for a in v])])
summary_h=table(['Language','ASR','Language setting','N','Mean per-clip CER %','Median latency ms'],[[esc(x) for x in r] for r in summary])
a_rows=[]
for a in asr:
 a_rows.append([esc(langs[a['lang']]),esc(a['turn']),esc(a['model']),esc(a.get('mode')),esc(a.get('ref')),esc(a.get('hyp',a.get('error'))),esc(a.get('cer_pct')),esc(round(a['ms'],2)),esc(a.get('detected','—'))])
d_rows=[]
for d in dialogues:
 inp=ins[d['lang'],d['turn']]
 d_rows.append([esc(langs[d['lang']]),esc(d['turn']),esc(d['stage']),esc(inp['ref'])+'<br>'+au(inp['file']),esc(d['asr']),esc(d['reply']),esc(d.get('spoken',''))+'<br>'+au(d.get('file')),esc(d.get('tts_error','—')),esc(round(d['llm_first_ms'],2) if d['llm_first_ms'] is not None else 'N/A'),esc(round(d['llm_total_ms'],2)),esc(d.get('first_ms')),esc(d.get('sequential_first_audio_ms'))])
real=[]
for a in rows:
 if a['stage']=='independent_asr':
  f=pathlib.Path(a['file']);link=''
  if f.exists():
   # copy official fixture to evidence for portable audio playback
   target=p/('real-'+f.name) if not f.is_relative_to(p) else f
   if not target.exists():target.write_bytes(f.read_bytes())
   link=au(target.name)
  real.append([esc(langs[a['lang']]),esc(a['source']),esc(a['model']),esc(round(a['duration_s'],2)),esc(a['ref'])+'<br>'+link,esc(a['hyp']),esc(a['cer_pct']),esc(round(a['ms'],2))])
tts_rows=[]
for r in rows:
 if r['stage'] in ('input','tts_comparison'):
  tts_rows.append([esc(langs[r['lang']]),esc(r['turn']),esc(r['tts']),esc(r['ref'])+'<br>'+au(r['file']),esc(r['duration_s']),esc(r['first_ms']),esc(r['total_ms']),esc(round(r['duration_s']/(r['total_ms']/1000),2))])
# playable sequential concatenation (not live timing); 0.35s between input and response, 0.6s between turns.
for lang in langs:
 selection='omni_dialogue' if lang=='hi' else ('qwen_dialogue' if lang=='bn' else 'dialogue')
 clips=[]
 for d in sorted([a for a in dialogues if a['stage']==selection and a['lang']==lang and (a['turn']>=4 if lang=='bn' else a['turn']<=3)],key=lambda z:z['turn']):
  for file in [ins[lang,d['turn']]['file'],d.get('file')]:
   if not file or not (p/file).exists():continue
   a,sr=sf.read(p/file,dtype='float32');g=gcd(sr,24000);a=resample_poly(a,24000//g,sr//g);clips.extend([a,np.zeros(12000,np.float32)])
 if clips:sf.write('conversation-'+lang+'.wav',np.concatenate(clips),24000)
notes=pathlib.Path('findings.txt').read_text() if pathlib.Path('findings.txt').exists() else ''
report=f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"><title>Hindi, Bengali and multilingual speech benchmark</title><style>body{{font-family:system-ui,sans-serif;background:#f5f7fa;color:#172554;margin:32px;max-width:1500px}}h1,h2{{color:#0e7490}}.scroll{{overflow-x:auto;background:white;margin-bottom:25px;border-radius:12px}}table{{border-collapse:collapse;min-width:100%;font-size:14px}}th,td{{padding:11px;text-align:left;vertical-align:top;border-bottom:1px solid #dbeafe}}th{{background:#164e63;color:white}}audio{{width:210px;max-width:100%}}.card{{padding:20px;background:white;border-left:5px solid #0891b2;border-radius:10px;margin:18px 0}}pre{{white-space:pre-wrap;line-height:1.5}}small{{color:#475569}}</style></head><body><h1>Multilingual local speech-to-speech tests</h1><p>25 December 2026 • AMD EPYC CPU, no GPU • actual generated and recorded audio.</p><div class="card"><h2>Interpretation</h2><pre>{esc(notes)}</pre><p>All times measured locally; each response uses the actual ASR text, not a manually corrected transcript. Sequential first-audio latency is the measured ASR duration plus total LLM duration plus TTS first chunk. It is a sum of separate measured stages, not live microphone latency. This benchmark does not re-test live VAD or barge-in. CER removes punctuation, spaces and symbols, retains letters and combining marks, and aligns normalized Unicode characters. Means are per clip; CER can exceed 100%.</p></div><h2>ASR summary (synthetic inputs, three per language)</h2>{summary_h}<h2>Exact matched input and ASR output</h2>{table(['Language','Turn','Model','Mode','Reference','Hypothesis','CER %','ms','Detected'],a_rows)}<h2>Conversation: exact input, ASR, generated response and WAV</h2>{table(['Language','Turn','Stack','Input & audio','ASR','Model reply','Spoken text & audio','TTS error','LLM TTFT ms','LLM total ms','TTS first ms','Sequential to first audio ms'],d_rows)}<h2>Independent recorded speech and alternate Hindi voice tests</h2>{table(['Language','Source','ASR','Audio seconds','Reference','Hypothesis','CER %','ms'],real)}<h2>Actual TTS input generation</h2>{table(['Language','Turn','TTS','Reference & WAV','Audio sec','First audio ms','Total ms','Real-time multiplier'],tts_rows)}<h2>Model information</h2><ul><li><a href="https://huggingface.co/gradium/phonon-40m-hi">Phonon 40M Hindi</a> Q8, CC BY-NC 4.0, 24kHz true streaming. Separate checkpoint. Hindi model files verified against publisher tree.</li><li><a href="https://huggingface.co/facebook/mms-tts-ben">MMS Bengali</a> and MMS Spanish and French: VITS, 16kHz, full waveform synthesis, CC BY-NC 4.0. These are synthetic test speakers; no human listening score.</li><li><a href="https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano">Cohere Nano</a> BF16: 14 officially supported languages, not Hindi/Bengali. Q4 ONNX was stopped because local-only execution encountered an outbound telemetry attempt; BF16 native replacement used.</li><li><a href="https://huggingface.co/Systran/faster-whisper-small">Faster Whisper Small</a> INT8, language auto and explicit, CPU. <a href="https://huggingface.co/hf-audio/omniasr-ctc-300m-v2">OmniASR CTC 300M v2</a> BF16: Apache 2.0.</li><li><a href="https://huggingface.co/LiquidAI/LFM3-1.7B">LFM3 1.7B</a> Q4; Hindi officially listed, Bengali not listed. Qwen fallback only if actually measured in results.</li></ul><p>Extract the evidence ZIP before opening this HTML to play individual exact clips. All generated speech is synthetic and all reported speech processing ran locally.</p></body></html>'''
pathlib.Path('multilingual-report.html').write_text(report)
files=[pathlib.Path('multilingual-report.html'),pathlib.Path('multilingual-results.csv'),*p.glob('*.wav'),p/'results.jsonl',*pathlib.Path('real').glob('*.json'),*pathlib.Path('real').glob('*.wav'),*pathlib.Path('.').glob('*.py'),*pathlib.Path('.').glob('*.log'),*pathlib.Path('.').glob('conversation-*.wav')]
if notes:files.append(pathlib.Path('findings.txt'))
with zipfile.ZipFile('multilingual-evidence.zip','w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 for f in dict.fromkeys(files):z.write(f,str(f))
with zipfile.ZipFile('multilingual-evidence.zip') as z:assert z.testzip() is None; print('ZIP entries',len(z.namelist()))
print('rows',len(rows),'ASR',len(asr),'dialogues',len(dialogues),'independent',len(real));print('summary',summary)
for f in pathlib.Path('.').glob('conversation-*.wav'):
 a,sr=sf.read(f);assert len(a) and np.isfinite(a).all();print(f.name,round(len(a)/sr,2),f.stat().st_size)
