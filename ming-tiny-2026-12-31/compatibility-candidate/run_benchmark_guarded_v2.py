
import os,sys,time,json,pathlib,hashlib,subprocess,collections,traceback
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_DATASETS_OFFLINE='1',BAILING_KDA_FUSED_RECURRENT='0')
import torch
import soundfile as sf,numpy as np
SRC=pathlib.Path('/kaggle/working/ming-tiny-source');ROOT=pathlib.Path('/kaggle/working/ming_tiny_weights');OUT=pathlib.Path('/kaggle/working/ming_tiny_benchmark')
sys.path[:0]=[str(SRC),str(OUT)]
from reference_kda_v2 import reference_kda
import ming_tiny.modeling_bailing_moe_v3 as bm
def finite(x,label):
 if torch.is_tensor(x) and (x.is_floating_point() or x.is_complex()) and not torch.isfinite(x).all():
  print('FIRST_NONFINITE',label,str(x.device),str(x.dtype),tuple(x.shape),'nan',int(torch.isnan(x).sum()),'inf',int(torch.isinf(x).sum()),flush=True)
  raise FloatingPointError('FIRST_NONFINITE '+label)
 return x

def checked_reference(*args,**kwargs):
 for i,x in enumerate(args):finite(x,'KDA arg '+str(i))
 for k in ('q','k','v','g','beta','A_log','dt_bias','initial_state'):finite(kwargs.get(k),'KDA '+k)
 out=reference_kda(*args,**kwargs);finite(out[0],'KDA output');finite(out[1],'KDA state');return out
bm.chunk_kda=checked_reference
from ming_tiny.modeling_lingv3_tts import LingV3TTSForConditionalGeneration
assert torch.cuda.device_count()==2 and all('T4' in torch.cuda.get_device_name(i) for i in range(2))
print('USING V2 PREVALIDATED FLA TORCH NORMALIZATION + RECURRENT REFERENCE, EXPLICIT GPU CONTEXT, BF16 MODEL + FP32 KDA STATE',flush=True)
print(subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used,driver_version','--format=csv'],text=True),flush=True)
print('RAM',open('/proc/meminfo').read().splitlines()[:3],flush=True)
def place(model):
 devices=[torch.device('cuda:0'),torch.device('cuda:1')]; core=model.model.model; assert len(core.layers)==24; cut=10
 def relocate(value,dev):
  if torch.is_tensor(value):return value.to(device=dev,non_blocking=False)
  if isinstance(value,tuple):return tuple(relocate(v,dev) for v in value)
  if isinstance(value,list):return [relocate(v,dev) for v in value]
  if isinstance(value,dict):return {k:relocate(v,dev) for k,v in value.items()}
  return value
 calls=collections.Counter()
 def hook(dev,label):
  def fn(mod,args,kwargs):
   calls[(label,str(dev))]+=1
   return tuple(relocate(v,dev) for v in args),{k:(v if k in ('past_key_values','past_key_value') else relocate(v,dev)) for k,v in kwargs.items()}
  return fn
 for n,mod in model.named_children():
  if n!='model':mod.to(devices[0])
 for n,mod in model.model.named_children():
  if n!='model':mod.to(devices[0])
 for n,mod in core.named_children():
  if n!='layers':
   mod.to(devices[0]);
   if n=='norm':mod.register_forward_pre_hook(hook(devices[0],'norm'),with_kwargs=True)
 for i,layer in enumerate(core.layers):
  dev=devices[int(i>=cut)];layer.to(dev);layer.register_forward_pre_hook(hook(dev,f'layer_{i}'),with_kwargs=True)
 for n,p in model.named_parameters():assert p.device.type=='cuda',f'unplaced parameter {n}'
 for n,b in model.named_buffers():assert b.device.type=='cuda',f'unplaced buffer {n}'
 counts=collections.Counter();sizes=collections.Counter()
 for _,p in model.named_parameters():counts[str(p.device)]+=p.numel();sizes[str(p.device)]+=p.numel()*p.element_size()
 assert len(counts)==2
 print('REAL PARAMETER PLACEMENT',dict(counts),dict(sizes),flush=True)
 model._benchmark_calls=calls;model._benchmark_param_counts=dict(counts);model._benchmark_param_bytes=dict(sizes);return model
original_to=LingV3TTSForConditionalGeneration.to
def top_level_to(self,*args,**kwargs):
 if getattr(self,'_benchmark_split',False):raise RuntimeError('Refuse model-wide move after splitting')
 if len(args)!=1 or not isinstance(args[0],(str,torch.device)) or torch.device(args[0])!=torch.device('cuda:0') or kwargs:return original_to(self,*args,**kwargs)
 self._benchmark_split=True;return place(self)
LingV3TTSForConditionalGeneration.to=top_level_to
from ming_tiny import MingTinyTTS
start=time.monotonic()
try:tts=MingTinyTTS.from_pretrained(str(ROOT),device='cuda:0',dtype='bf16',moe_backend='loop',runtime_state_dtype='stable_fp32',text_normalization=False)
finally:LingV3TTSForConditionalGeneration.to=original_to
assert getattr(tts.engine.model,'_benchmark_split',False)
print('LOAD_SECONDS',time.monotonic()-start,flush=True)
tts.engine.model.validate_runtime_dtypes(native_bf16_state=False)
import re
handles=[]
def first_tensor(x):
 if torch.is_tensor(x):return x
 if isinstance(x,(list,tuple)):
  for v in x:
   t=first_tensor(v)
   if t is not None:return t
 return None

def pre(n):
 def fn(mod,args):
  finite(first_tensor(args),'input '+n)
 return fn

def post(n):
 def fn(mod,args,out):
  finite(first_tensor(out),'output '+n)
 return fn

def relevant(n):
 return bool(re.fullmatch(r'model\.model\.layers\.\d+(\.(attention|mlp|input_layernorm|post_attention_layernorm))?',n) or n in ('model.model.word_embeddings','model.model.norm','model.lm_head','stop_head','spk_head','linear_proj_audio') or n.startswith('flowloss.cfm.model.') and (n.count('.')<=4 or re.search(r'blocks\.\d+$',n)))
for n,mod in tts.engine.model.named_modules():
 if relevant(n):
  handles.append(mod.register_forward_pre_hook(pre(n)));handles.append(mod.register_forward_hook(post(n)))
print('FINITE CHECK HOOKS',len(handles),flush=True)
orig_spk=tts.engine.extract_speaker_embedding
def checked_spk(*args,**kwargs):return finite(orig_spk(*args,**kwargs),'speaker embedding')
tts.engine.extract_speaker_embedding=checked_spk
orig_latent=tts.engine.extract_prompt_waveform
def checked_prompt(*args,**kwargs):return finite(orig_latent(*args,**kwargs),'prompt waveform')
tts.engine.extract_prompt_waveform=checked_prompt

for i in range(2):assert torch.cuda.memory_allocated(i)>1024**3
refs=[('lingguang','诶，你今天有空吗？我们能不能聊聊这件事啊？'),('db30','感谢你的认可。')]
langs={'en':'English','zh':'Chinese','de':'German','fr':'French','es':'Spanish','ja':'Japanese','ko':'Korean'}
cases=[
('quick-en','en','The tolerance is 0.003 millimeters.'),
('zh-intro','zh','你好，我叫小明。我喜欢学习科学。今天我们来讨论植物如何通过光合作用制造自己的食物。'),
('spelled-en','en','The tolerance is zero point zero zero three millimeters, not zero point zero three millimeters.'),
('01-horror-story','en',"The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform. She checked the clock. Eleven fifty-nine. The second hand refused to move. A dusty telephone rang inside the locked ticket office. When she lifted the receiver, a familiar voice whispered, Nora, please don't turn around. She recognized the voice immediately. It was her own. Outside, the fog thickened until the tracks disappeared. Then every light went out except the one above the stairs. Something dragged its fingernails slowly across the glass. Nora took a deep breath and called for help. The telephone answered before she had finished speaking. There is nobody here but you."),
('02-horror-character','en',"Listen carefully, little traveler. You heard three knocks, but there were only two doors. The third knock came from somewhere that has no door at all. Don't mistake the echo for an invitation. If the lantern flickers twice, leave the silver key beside the broken clock. And whatever you do, don't answer when the empty room asks you a question."),
('03-technical-explanation','en','A transformer does not process every token independently. Self-attention computes interactions between query and key vectors, then combines the corresponding value vectors. A causal mask prevents the model from consulting future tokens. During autoregressive generation, the key value cache stores earlier projections so they do not need to be recomputed. Quantization reduces memory bandwidth by representing weights with fewer bits, but it may introduce numerical error. On a CPU, throughput depends on vector instruction support, memory locality, thread scheduling, and the shape of the matrix multiplication. A benchmark should distinguish time to first token, steady state throughput, and end to end latency. An impressive average can conceal a disastrous ninety-ninth percentile. Always measure warm and cold runs separately.'),
('04-science-explanation','en','Mitochondria convert chemical energy through a sequence of reactions called oxidative phosphorylation. Electrons move through protein complexes in the inner mitochondrial membrane, establishing a proton gradient. ATP synthase harnesses that electrochemical gradient to produce adenosine triphosphate. In a completely different field, astronomers use spectroscopy to identify the chemical composition of distant stars. A redshift can arise from relative motion or the expansion of space. Absorption lines reveal the presence of elements such as sodium, calcium, and hydrogen. These observations are interpreted using statistical models, calibrated instruments, and carefully estimated uncertainty. A correlation between two measurements is not, by itself, proof of causation.'),
('05-numbers-structured','en','The fictional invoice number is QX-4072-B. On December 24, 2026, at 7:35 p.m., the balance was $1,286.47, not $1,268.74. The tolerance is 0.003 millimeters, the temperature is minus 12.5 degrees Celsius, and the frequency is 2.4 gigahertz. The increase from 3.2% to 3.8% is 0.6 percentage points. Send the sample report to qa-team@example.com. The CPU has 8 cores, the RAM is 32 GB, and the file is 64.5 MB.'),
('06-names-and-homophones','en',"Saoirse O'Connor and Nguyen Thi Minh exchanged notes with Xochitl Ramirez in Reykjavik. Their colleague, Wojciech Kowalski, traveled from Wroclaw to Ljubljana via Zurich. The courier said that the principal had followed the principle, and that the stationary cabinet held the stationery. She could hear the choir from here. The weather forecast was whether or not the rain would arrive by night. Six slick swans swam swiftly past seven slippery stones. An entrepreneurial archaeologist documented a particularly peculiar paleontological discovery. The handwritten label said either aisle four or I'll wait for you."),
('07-dialogue-turn0','en','Wait, did you say the backup completed, or the backup was merely scheduled?'),
('07-dialogue-turn1','en','It was scheduled. Sorry, I mean the dry run completed; the real backup has not started.'),
('07-dialogue-turn2','en','So the report should say pending, not successful. And what happened to the duplicate request?'),
('07-dialogue-turn3','en','Um, the server recognized the same request identifier and returned its original response, without creating another record.'),
('07-dialogue-turn4','en','Right. One record, one charge, zero duplicate entries. Please double-check that the timestamp is in UTC.'),
('07-dialogue-turn5','en','Confirmed. I will send the corrected report after the verification finishes.'),
('zh-numbers','zh','我有五百元。三本笔记本每本六十元，两支铅笔每支十五元。一共二百一十元，还剩二百九十元。'),
('de-science','de','Guten Morgen. Mein Name ist Anna. Pflanzen nutzen Sonnenlicht, Wasser und Kohlendioxid, um Zucker herzustellen. Das nennt man Photosynthese.'),
('es-science','es','Buenos días. Me llamo Ana. Las plantas usan la luz del sol, el agua y el dióxido de carbono para producir azúcar mediante la fotosíntesis.'),
('fr-science','fr','Bonjour. Je m’appelle Camille. Les plantes utilisent la lumière du soleil, l’eau et le dioxyde de carbone pour fabriquer du sucre par photosynthèse.'),
('ja-science','ja','こんにちは。私は美咲です。植物は太陽の光と水、二酸化炭素を使って糖を作ります。この働きを光合成といいます。'),
('ko-science','ko','안녕하세요. 제 이름은 지민입니다. 식물은 햇빛과 물, 이산화탄소를 이용해 당을 만듭니다. 이를 광합성이라고 합니다.'),
('10-long-horror-explainer','en',"At twenty minutes past midnight, the research station received a signal that wasn't supposed to exist. The observatory had been abandoned for nearly forty years. Its receiver was disconnected, its generator was empty, and the nearest road had collapsed in the winter flood. Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform against the previous night's recordings. At first, the pattern resembled ordinary radio interference. Then they noticed a narrow spectral peak near eleven kilohertz. It was too stable to be accidental. Elena explained that a Fourier transform separates a time domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. If the phase changes, the peaks can shift even when the underlying source remains constant. But this signal had another feature: its amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery, removed the antenna cable, and watched the spectrum analyzer. The peak was still there. A careful scientist would investigate measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. Elena checked the calibration reference. Her assistant checked the equipment inventory. Neither found anything unusual. Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English. Please do not repeat the experiment. Elena stared at her assistant. Had he typed that message? He shook his head. The clock reached twelve forty-three, then jumped backward by one minute. All the instruments remained operational, except the thermometer, which reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was that the instrument had failed. But when Elena opened the laboratory door, the corridor on the other side was not the corridor she remembered. It was the station as it had looked forty years ago, on the night it was abandoned.")]
assert len(cases)==22
rp=OUT/'results.json';rows=json.loads(rp.read_text()) if rp.exists() else []
model=tts.engine.model;calls=model._benchmark_calls
for cid,lang,text in cases:
 path=OUT/(cid+'.wav')
 if any(x.get('id')==cid and x.get('status')=='ok' and path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==x['sha256'] for x in rows):continue
 ref_name,ref_text=refs[int(cid[-1])%2 if cid.startswith('07-dialogue-turn') else 0]
 ref=SRC/'data/voice_presets/voice_audio'/(ref_name+'.wav');assert ref.is_file()
 calls.clear()
 for i in range(2):torch.cuda.reset_peak_memory_stats(i)
 start=time.monotonic();print('CASE START',cid,lang,len(text),flush=True)
 try:
  tts.generate(task='seed' if lang in ('en','zh') else 'multilingual',text=text,prompt_wav=str(ref),prompt_text=ref_text,target_language=langs[lang],output_path=str(path),raw_text=(cid=='quick-en'),trim_silence=False,seed=1234,cfg_scale=2.0,flow_steps=10,sigma=0.25,temperature=0.0,log_every_n_steps=10)
  for i in range(2):torch.cuda.synchronize(i)
  audio,sr=sf.read(path);assert sr==44100 and audio.size>0 and np.isfinite(audio).all() and np.abs(audio).max()>1e-5
  assert all(any(k[1]==f'cuda:{i}' and v>0 for k,v in calls.items()) for i in range(2))
  row={'id':cid,'lang':lang,'text':text,'status':'ok','backend':'official FLA FP32 mathematical recurrence + Torch L2-normalization equation, explicit CUDA context, finite-value guards; native BF16 fused chunk failed on T4','reference':ref_name,'reference_text':ref_text,'reference_sha256':hashlib.sha256(ref.read_bytes()).hexdigest(),'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'duration_s':len(audio)/sr,'sample_rate':sr,'generation_s':time.monotonic()-start,'parameters_per_gpu':model._benchmark_param_counts,'parameter_bytes_per_gpu':model._benchmark_param_bytes,'peak_allocated_bytes':[torch.cuda.max_memory_allocated(i) for i in range(2)],'layer_calls':{str(k):v for k,v in calls.items()}}
  print('REAL WAVEFORM VERIFIED',cid,row['duration_s'],row['generation_s'],row['peak_allocated_bytes'],flush=True)
 except Exception as exc:
  traceback.print_exc();row={'id':cid,'lang':lang,'text':text,'status':'error','error':type(exc).__name__,'message':str(exc)[:1200],'generation_s':time.monotonic()-start};print('CASE ERROR',cid,row['message'],flush=True)
 rows=[x for x in rows if x.get('id')!=cid]+[row];tmp=rp.with_suffix('.tmp');tmp.write_text(json.dumps(rows,ensure_ascii=False,indent=2));os.replace(tmp,rp)
 if cid=='quick-en' and row['status']!='ok':raise RuntimeError('Smoke failed; no further cases attempted')
print('BENCHMARK DONE',sum(x['status']=='ok' for x in rows),'of',len(cases),flush=True)
