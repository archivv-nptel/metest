import os,json,pathlib,time,unicodedata,statistics,resource
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',OMP_NUM_THREADS='6')
from faster_whisper import WhisperModel
import soundfile as sf
from scipy.signal import resample_poly
from math import gcd
import numpy as np
p=pathlib.Path('evidence');r=pathlib.Path('real');base=pathlib.Path('../../asr-benchmark/model/tests');cases=[]
for lang in ['hi','bn']:
 for x in json.loads((r/({'hi':'hi_in','bn':'bn_in'}[lang]+'.json')).read_text()):cases.append((lang,x['text'],r/x['file'],x['source']))
for x in json.loads((base/'samples.json').read_text())['samples']:
 if x['language'] in ('es','fr'):cases.append((x['language'],x['reference'],base/x['audio'],'Cohere supplied FLEURS test fixture'))
for row in [json.loads(x) for x in (p/'results.jsonl').read_text().splitlines() if x]:
 if row['stage']=='tts_comparison':cases.append(('hi',row['ref'],p/row['file'],'MMS Hindi generated comparison'))
def clean(s):return ''.join(c.lower() for c in unicodedata.normalize('NFC',s) if unicodedata.category(c)[0] not in ('P','S','Z','C'))
def edit(a,b):
 d=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  e=[i]
  for j,y in enumerate(b,1):e.append(min(e[-1]+1,d[j]+1,d[j-1]+(x!=y)))
  d=e
 return d[-1]
w=WhisperModel('models/whisper-small',device='cpu',compute_type='int8',cpu_threads=6,num_workers=1,local_files_only=True)
for lang,ref,file,source in cases:
 a,sr=sf.read(file,dtype='float32');g=gcd(sr,16000);a=resample_poly(a,16000//g,sr//g);t=time.perf_counter();s,info=w.transcribe(a,language=lang,beam_size=3,temperature=0,condition_on_previous_text=False,max_new_tokens=200);hyp=' '.join(x.text.strip() for x in s).strip();ms=(time.perf_counter()-t)*1000;row={'stage':'independent_asr','model':'Whisper small INT8','lang':lang,'source':source,'file':str(file),'duration_s':len(a)/16000,'ref':ref,'hyp':hyp,'cer_pct':round(100*edit(clean(ref),clean(hyp))/max(1,len(clean(ref))),2),'ms':ms,'beam':3};print(json.dumps(row,ensure_ascii=False),flush=True)
 with (p/'results.jsonl').open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
