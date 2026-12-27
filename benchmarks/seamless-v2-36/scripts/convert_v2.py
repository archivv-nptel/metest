"""Stream the exact public FP32 safetensors through checksum verification into BF16 safetensors.
No full source shard is stored; conversion changes only floating-point representation."""
import requests, json, hashlib, pathlib, struct, numpy as np, time, os, concurrent.futures
D=pathlib.Path(__file__).resolve().parent
M=D/'metadata'
O=D/'models'/'seamless-bf16';O.mkdir(exist_ok=True,parents=True)
meta=json.loads((M/'official.json').read_text())
root='https://huggingface.co/facebook/seamless-m4t-v2-large/resolve/'+meta['sha']+'/'
def log(*args): print(*args,flush=True)
def read_exact(f,n):
 b=bytearray()
 while len(b)<n:
  t=f.read(n-len(b))
  if not t:raise EOFError(f'expected {n}, got {len(b)}')
  b.extend(t)
 return b
def convert(item):
 name=item['rfilename']; out=O/name; part=O/(name+'.part')
 if out.exists() and (O/(name+'.verified.json')).exists():
  r=json.loads((O/(name+'.verified.json')).read_text())
  if out.stat().st_size==r['converted_bytes']:return r
 t=time.perf_counter();h=hashlib.sha256();oh=hashlib.sha256()
 with requests.get(root+name+'?download=true',stream=True,timeout=(30,180)) as resp:
  resp.raise_for_status();f=resp.raw;f.decode_content=True
  l=read_exact(f,8);n=struct.unpack('<Q',l)[0];assert 0<n<16_000_000
  header=read_exact(f,n);h.update(l);h.update(header)
  orig=json.loads(header);order=sorted([(k,v) for k,v in orig.items() if k!='__metadata__'],key=lambda kv:kv[1]['data_offsets'][0])
  new={'__metadata__':{'format':'pt'}};position=0;oldpos=0
  for k,v in order:
   a,b=v['data_offsets'];assert a==oldpos;oldpos=b
   size=b-a;dt=v['dtype'];assert dt=='F32' and size%4==0,(k,dt,size)
   new[k]={'dtype':'BF16','shape':v['shape'],'data_offsets':[position,position+size//2]};position+=size//2
  head=json.dumps(new,separators=(',',':')).encode();head+=b' '*((-len(head))%8);prefix=struct.pack('<Q',len(head))+head
  count=0;nextlog=256*1024**2
  with part.open('wb') as w:
   w.write(prefix);oh.update(prefix)
   copy_remaining=oldpos
   while copy_remaining:
    take=min(copy_remaining,8*1024**2);raw=read_exact(f,take);h.update(raw)
    u=np.frombuffer(raw,dtype='<u4')
    # round-to-nearest-even BF16, preserve NaNs as quiet NaNs. Model weights should be finite.
    assert not np.any((u&np.uint32(0x7f800000))==np.uint32(0x7f800000)), 'nonfinite source weights'
    bf=((u+np.uint32(0x7fff)+((u>>16)&1))>>16).astype('<u2')
    b=bf.tobytes();w.write(b);oh.update(b);copy_remaining-=take;count+=take
    if count>=nextlog:
     log(name,'source_bytes',count,'/',oldpos,'seconds',round(time.perf_counter()-t,1));nextlog+=256*1024**2
   assert not f.read(1)
   w.flush();os.fsync(w.fileno())
 assert count+8+n==item['size'],(count+8+n,item['size']);assert h.hexdigest()==item['lfs']['sha256'],(name,h.hexdigest())
 assert part.stat().st_size==len(prefix)+position
 part.rename(out)
 result=dict(name=name,source_bytes=item['size'],source_sha256=h.hexdigest(),converted_bytes=out.stat().st_size,converted_sha256=oh.hexdigest(),tensor_count=len(order),seconds=time.perf_counter()-t,conversion='F32 -> BF16 round-to-nearest-even')
 (O/(name+'.verified.json')).write_text(json.dumps(result,indent=2));log('VERIFIED',json.dumps(result));return result
if __name__=='__main__':
 files={x['rfilename']:x for x in meta['siblings']}
 for name in ('config.json','generation_config.json','model.safetensors.index.json','preprocessor_config.json','tokenizer.model','tokenizer_config.json','added_tokens.json','special_tokens_map.json','sentencepiece.bpe.model'):
  p=O/name
  if p.exists() and p.stat().st_size==files[name]['size']:continue
  r=requests.get(root+name,timeout=(30,120));r.raise_for_status();assert len(r.content)==files[name]['size']
  if files[name].get('lfs'):assert hashlib.sha256(r.content).hexdigest()==files[name]['lfs']['sha256']
  p.write_bytes(r.content)
 shards=[v for k,v in files.items() if k.startswith('model-') and k.endswith('.safetensors')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:results=list(ex.map(convert,shards))
 # Keep original index total_size because it is informational; replace with converted bytes for local metadata.
 index=json.loads((O/'model.safetensors.index.json').read_text());index.setdefault('metadata',{})['total_size']=sum(x['converted_bytes'] for x in results);(O/'model.safetensors.index.json').write_text(json.dumps(index))
 (M/'verified-conversion.json').write_text(json.dumps(results,indent=2));log('BOTH VERIFIED',json.dumps(results))
