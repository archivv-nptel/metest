import os, pathlib, sys, json,time,hashlib,resource,argparse, traceback,gc,ctypes
D=pathlib.Path(__file__).parent;SRC=D/'stream-src'/'src';sys.path.insert(0,str(SRC));os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false',FAIRSEQ2_CACHE_DIR=str(D/'models'/'fair-cache'))
import torch,numpy as np,soundfile as sf
from fairseq2.assets import asset_store
from seamless_communication.streaming.agents.seamless_streaming_s2st import SeamlessStreamingS2STAgent
from seamless_communication.streaming.agents import unity_pipeline as up
from fairseq2.models.utils import generic_loaders
from simuleval.data.segments import SpeechSegment
from functools import partial
M=D/'models'/'streaming';O=D/'results'/('streaming-english' if 'english-long-only' in sys.argv else 'streaming');O.mkdir(parents=True,exist_ok=True);L=O/'results.jsonl'
def log(row):
 with L.open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(row,ensure_ascii=False),flush=True)
# All cards redirect official assets to verified exact local files. No network during inference.
# The official CLI forces CPU FP32; use the same model/agents in BF16 to fit available RAM.
# Load only safe tensor containers, and memory-map source archives to avoid transient duplication.
# No changes to monotonic policy, unit decoder, or learned weights beyond dtype.
orig_load=generic_loaders.load_checkpoint
def safe_load(pathname,*,map_location=None,restrict=False,converter=None):
 ckpt=torch.load(str(pathname),map_location='cpu',weights_only=True,mmap=True)
 return converter(ckpt) if converter else ckpt
generic_loaders.load_checkpoint=safe_load
from fairseq2.assets import AssetCard
orig_retrieve=asset_store.retrieve_card
def retrieve(name,*a,**kw):
 card=orig_retrieve(name,*a,**kw)
 if name=='seamless_streaming_unity':
  card.field('checkpoint').set(((M/'seamless_streaming_unity.pt.bf16.pt') if (M/'seamless_streaming_unity.pt.bf16.pt').exists() else (M/'seamless_streaming_unity.pt')).resolve().as_uri());card.field('tokenizer').set((M/'tokenizer.model').resolve().as_uri());card.field('char_tokenizer').set((M/'spm_char_lang38_tc.model').resolve().as_uri())
 elif name=='seamless_streaming_monotonic_decoder':card.field('checkpoint').set(((M/'seamless_streaming_monotonic_decoder.pt.bf16.pt') if (M/'seamless_streaming_monotonic_decoder.pt.bf16.pt').exists() else (M/'seamless_streaming_monotonic_decoder.pt')).resolve().as_uri())
 elif name=='seamlessM4T_v2_large':
  card.field('tokenizer').set((M/'tokenizer.model').resolve().as_uri());card.field('char_tokenizer').set((M/'spm_char_lang38_tc.model').resolve().as_uri())
 elif name=='vocoder_v2':card.field('checkpoint').set((M/'vocoder_v2.pt').resolve().as_uri())
 return card
asset_store.retrieve_card=retrieve
# Reproduce the official model loader except for explicit CPU BF16 and local cards.
def load_model(cls,args):
 args.device=torch.device('cpu');args.dtype=torch.bfloat16
 unity_config=up.load_unity_config(args.unity_model_name);unity_config.use_text_decoder=False;unity_config.use_text_encoder=False
 tokenizer=up.load_unity_text_tokenizer(args.unity_model_name);unit=up.load_unity_unit_tokenizer(args.unity_model_name)
 card=asset_store.retrieve_card(args.unity_model_name);card.field('model_config').set(unity_config)
 print('LOADING UNITY',flush=True);unity=up.load_unity_model(card,device=args.device,dtype=args.dtype).eval()
 config=up.load_monotonic_decoder_config(args.monotonic_decoder_model_name);print('LOADING MONOTONIC',flush=True);mono=up.load_monotonic_decoder_model(args.monotonic_decoder_model_name,device=args.device,dtype=args.dtype).eval()
 return dict(unity_model=unity,unity_config=unity_config,monotonic_decoder_model=mono,monotonic_decoder_config=config,text_tokenizer=tokenizer,unit_tokenizer=unit)
up.UnitYPipelineMixin.load_model=classmethod(load_model)
p=argparse.ArgumentParser(conflict_handler='resolve');SeamlessStreamingS2STAgent.add_args(p);args=p.parse_args(['--task','s2st','--tgt-lang','eng','--min-unit-chunk-size','50','--min-starting-wait-w2vbert','192','--decision-threshold','0.5','--no-early-stop','--max-len-a','0','--max-len-b','100']);args.device='cpu';args.fp16=False;args.source_segment_size=320
# Runtime explicitly sets CPU dtype; keep the publisher-compatible defaults.
torch.set_num_threads(6);torch.set_num_interop_threads(1);torch.manual_seed(42)
t=time.perf_counter();agent=SeamlessStreamingS2STAgent(args);decoder=agent.module_list[2];tokenizer=decoder.text_tokenizer;decode=tokenizer.create_decoder();samp=16000;step=5120
log(dict(kind='load',seconds=time.perf_counter()-t,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,dtype='BF16',segment_ms=320))
rows=json.loads((D/'input'/'manifest.json').read_text());en=rows[:2];native=rows[2:];import yaml
langs=list(yaml.safe_load((SRC/'seamless_communication'/'cards'/'vocoder_v2.yaml').read_text())['model_config']['lang_spkr_idx_map']['multilingual']);jobs=[(r,target,D/'input'/r['audio']) for target in ['eng','hin','ben']+[x for x in langs if x not in ('eng','hin','ben')] for r in en]+[(r,target,D/'input'/r['audio']) for r in native for target in ['eng','ben' if r['source_lang']=='hin' else 'hin']]
# Match earlier long S2ST 120s input chunks, not a claim of a continuous stream across segment resets.
P=D/'previous'/'evidence';prev=json.loads((P/'source.json').read_text());jobs += [(dict(id='long-en-'+str(r['chunk']),source_lang='eng',reference=r['reference'],audio=r['audio'],seconds=r['source_seconds']),target,P/r['audio']) for target in ['hin','ben'] for r in prev['chunks']]
if 'english-long-only' in sys.argv:jobs=[(dict(id='long-en-'+str(r['chunk']),source_lang='eng',reference=r['reference'],audio=r['audio'],seconds=r['source_seconds']), 'eng', P/r['audio']) for r in prev['chunks']]
if len(sys.argv)>1 and sys.argv[1]=='smoke':jobs=jobs[:1]
done={(x.get('id'),x.get('target')) for x in map(json.loads,L.read_text().splitlines()) if x.get('status')=='ok'}
for row,target,path in jobs:
 if (row['id'],target) in done:continue
 agent.reset();a,sr=sf.read(path,dtype='float32');assert sr==samp;t=time.perf_counter();parts=[];events=[];finished=False
 try:
  for start in range(0,len(a),step):
   end=min(len(a),start+step);seg=SpeechSegment(index=start,content=a[start:end].tolist(),sample_rate=sr,finished=end==len(a),tgt_lang=target)
   with torch.inference_mode():out=agent.pushpop(seg)
   if not out.is_empty and len(out.content):
    y=np.asarray(out.content,dtype=np.float32).reshape(-1);assert np.isfinite(y).all();parts.append(y);events.append(dict(source_consumed_s=end/sr,compute_elapsed_s=time.perf_counter()-t,output_chunk_s=len(y)/sr))
   if out.finished:finished=True;break
  # Drain final output if any; use official agent pop, no additional synthetic speech.
  for _ in range(16):
   if finished:break
   with torch.inference_mode():out=agent.pop()
   if not out.is_empty and len(out.content):
    y=np.asarray(out.content,dtype=np.float32).reshape(-1);assert np.isfinite(y).all();parts.append(y);events.append(dict(source_consumed_s=len(a)/sr,compute_elapsed_s=time.perf_counter()-t,output_chunk_s=len(y)/sr))
   if out.finished:finished=True;break
   if out.is_empty:break
  sec=time.perf_counter()-t;assert parts,'No generated speech';wav=np.concatenate(parts);assert len(wav) and np.isfinite(wav).all() and np.max(np.abs(wav))>1e-6
  indices=decoder.states.target_indices;txt=str(decode(torch.tensor(indices,dtype=torch.long))) if indices else ''
  fname=f'{row["id"]}-to-{target}.wav';sf.write(O/fname,wav,sr,subtype='PCM_16');log(dict(**row,target=target,status='ok',translation_text=txt,output_audio=fname,output_seconds=len(wav)/sr,inference_seconds=sec,source_speed=len(a)/sr/sec,first_audio_source_s=events[0]['source_consumed_s'],first_audio_compute_s=events[0]['compute_elapsed_s'],events=events,finished=finished,sha256_output=hashlib.sha256((O/fname).read_bytes()).hexdigest(),peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
 except Exception as e:
  log(dict(**row,target=target,status='error',error=repr(e),inference_seconds=time.perf_counter()-t,traceback=traceback.format_exc()));
  if len(sys.argv)>1 and sys.argv[1]=='smoke':raise

 # Free residual CPU state between complete utterances, outside measured inference.
 agent.reset();gc.collect();ctypes.CDLL("libc.so.6").malloc_trim(0)
