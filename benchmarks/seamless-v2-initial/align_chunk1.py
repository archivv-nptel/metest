import os,json,pathlib,re,time
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch,soundfile as sf,numpy as np
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence';root=D.parent
torch.set_num_threads(6);torch.set_num_interop_threads(1)
p=AutoProcessor.from_pretrained(str(root/'asr-benchmark/nano-model'),local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(str(root/'asr-benchmark/nano-model'),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
rows=[]
with torch.inference_mode():
 for r in json.loads((E/'source.json').read_text())['chunks']:
  if r['chunk'] not in (1,):continue
  x=p.apply_transcription_request(str(E/r['audio']),language='en',transcript_mode='verbatim').to(m.device,dtype=m.dtype)
  enc=m.model.encoder(x['input_features'],attention_mask=x['attention_mask'],output_hidden_states=True);z=m.get_alignment_logits(enc,x['input_features'],x['attention_mask']);ts=p.align_word_timestamps(r['reference'],z,x['attention_mask'],language='en',audio_chunk_index=x['audio_chunk_index'])
  print('CHUNK',r['chunk'],json.dumps(ts,ensure_ascii=False),flush=True)
  rows.append(dict(chunk=r['chunk'],reference=r['reference'],alignment=ts))
(E/'alignment-chunk1.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
