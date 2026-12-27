import os,time,pathlib,json,resource
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence';root=D.parent
torch.set_num_threads(6);torch.set_num_interop_threads(1)
t=time.perf_counter();p=AutoProcessor.from_pretrained(str(root/'asr-benchmark/nano-model'),local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(str(root/'asr-benchmark/nano-model'),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
print('LOAD_SECONDS',time.perf_counter()-t,flush=True)
rows=[]
with torch.inference_mode():
 for r in json.loads((E/'source.json').read_text())['chunks']:
  t=time.perf_counter();x=p.apply_transcription_request(str(E/r['audio']),language='en',transcript_mode='verbatim').to(m.device,dtype=m.dtype)
  y=m.generate(**x,num_beams=1,max_new_tokens=256);h=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0]
  o=dict(chunk=r['chunk'],audio=r['audio'],reference=r['reference'],raw_asr=h,seconds=time.perf_counter()-t);rows.append(o);print(json.dumps(o,ensure_ascii=False),flush=True)
(E/'source-asr.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
