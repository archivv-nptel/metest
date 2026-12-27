"""CPU offline adaptation of Kyutai Hibiki-Zero's batch generation; exact BF16 checkpoint, same Mimi encode/EOS/warmup/sampling/decode. Does not claim live streaming latency."""
import os,pathlib,sys,json,time,math,hashlib,resource,random,gc
D=pathlib.Path(__file__).resolve().parent
sys.path[:0]=[str(D/'hibiki-deps'),str(D/'moshi-src'/'moshi')]
os.environ.update(HF_HUB_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
import torch,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from moshi.models import LMGen,loaders
from moshi.conditioners import ConditionAttributes
kind=sys.argv[1];assert kind in ('zero','2b');model='hibiki-zero-3b-pytorch-bf16' if kind=='zero' else 'hibiki-2b-pytorch-bf16';M=D/model;cfg=json.loads((M/'config.json').read_text());O=D/'results'/kind;O.mkdir(exist_ok=True,parents=True);L=O/'results.jsonl'
def log(r):
 with L.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(r,ensure_ascii=False),flush=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
torch.set_num_threads(6);torch.set_num_interop_threads(1);torch.manual_seed(42);np.random.seed(42);random.seed(42);t=time.perf_counter();checkpoint=loaders.CheckpointInfo.from_hf_repo('kyutai/'+model,moshi_weights=M/cfg['moshi_name'],mimi_weights=M/cfg['mimi_name'],tokenizer=M/cfg['tokenizer_name'],config_path=M/'config.json');mimi=checkpoint.get_mimi(device='cpu');tok=checkpoint.get_text_tokenizer();lm=checkpoint.get_moshi(device='cpu',dtype=torch.bfloat16);log(dict(kind='load',seconds=time.perf_counter()-t,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,model=model,dtype='BF16',cpu_threads=6))
base=D.parent.parent/'asr-benchmark'/'two-minute'; refs={x['language']:x for x in json.loads((base/'manifest.json').read_text())};langs=['fr','es','pt','de'] if kind=='zero' else ['fr'];done={x['id'] for x in map(json.loads,L.read_text().splitlines()) if x.get('status')=='ok'}
# Exact 120 s matched source from official FLEURS human recordings, separately retain original source with known transcript.
for lang in langs:
 id=f'{lang}-120s';src=base/f'{lang}.wav'
 if id in done:continue
 random.seed(42);np.random.seed(42);torch.manual_seed(42);a,sr=sf.read(src,dtype='float32');assert sr==16000 and len(a)==1920000;wav=resample_poly(a,3,2).astype(np.float32);assert len(wav)==120*24000;t=time.perf_counter();batch=torch.from_numpy(wav)[None,None,:];condition={}
 if lm.condition_provider is not None and lm.condition_provider.conditioners:condition=lm.condition_provider.prepare_and_provide([ConditionAttributes(text={'description':'very_good'},tensor={})])
 gen=LMGen(lm,cfg_coef=1.0,condition_tensors=condition,**checkpoint.lm_gen_config);frame=int(mimi.sample_rate/mimi.frame_rate)
 with torch.inference_mode():
  codes=mimi.encode(batch);eos=min(math.ceil(120*mimi.frame_rate),codes.shape[-1]-1);codes[:,:,eos]=mimi.cardinality;warm=mimi.encode(torch.zeros(1,1,frame*gen.max_delay,dtype=torch.float32));encode_s=time.perf_counter()-t;ts=time.perf_counter();acs=[];txts=[];first=None;first_nonpad=None
  with gen.streaming(1):
   for j in range(warm.shape[-1]):gen.step(warm[:,:,j:j+1])
   for j in range(codes.shape[-1]):
    z=gen.step(codes[:,:,j:j+1]);
    if z is not None:
     if first is None:first=dict(compute_seconds=time.perf_counter()-ts,source_consumed_s=(j+1)/mimi.frame_rate)
     if first_nonpad is None and z[0,0,0].item()>tok.pad_id():first_nonpad=dict(compute_seconds=time.perf_counter()-ts,source_consumed_s=(j+1)/mimi.frame_rate)
     txts.append(z[:,0,:].clone());acs.append(z[:,1:,:].clone())
    if (j+1)%100==0:print('progress',id,j+1,codes.shape[-1],round(time.perf_counter()-ts,3),flush=True)
  gen_s=time.perf_counter()-ts;tt=torch.cat(txts,dim=-1)[0].tolist();aa=torch.cat(acs,dim=-1);ds=time.perf_counter();out=mimi.decode(aa).cpu()[0];natural_eos=tok.eos_id() in tt
  if natural_eos:end=tt.index(tok.eos_id())
  else:
   end=len(tt)-1
   while end>0 and tt[end]==tok.pad_id():end-=1
  text=tok.decode([z for z in tt[:end] if z>tok.pad_id()]);out=out[:,:int(end*mimi.sample_rate/mimi.frame_rate)].float().numpy().reshape(-1);decode_s=time.perf_counter()-ds
 assert len(out) and np.isfinite(out).all() and np.max(np.abs(out))>1e-6
 fname=f'{id}-to-en.wav';sf.write(O/fname,out,mimi.sample_rate,subtype='PCM_16');log(dict(id=id,status='ok',model=model,input_seconds=120,source_lang=lang,target='en',source_sha256=sha(src),source_reference=refs[lang]['reference'],output_file=fname,output_sha256=sha(O/fname),output_seconds=len(out)/mimi.sample_rate,translation_text=text,encode_seconds=encode_s,generation_seconds=gen_s,decode_seconds=decode_s,total_seconds=time.perf_counter()-t,first_generated_token=first,first_nonpad_text_token=first_nonpad,natural_eos=natural_eos,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,mode='offline, batch source encoding; first token compute not live first audio'))
 del out,gen,codes,warm,aa,txts,acs;gc.collect()
