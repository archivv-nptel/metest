import os,json,pathlib,time,sys,hashlib,torch,collections,zipfile
D=pathlib.Path(__file__).parent;M=D/'models'/'streaming';M.mkdir(parents=True,exist_ok=True);S=pathlib.Path(os.environ.get('STREAM_SOURCE_DIR',str(M)));meta=json.loads((D/'metadata'/'streaming-official.json').read_text());files={r['rfilename']:r for r in meta['siblings']}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024**2),b''):h.update(b)
 return h.hexdigest()
for name in sys.argv[1:]:
 p=S/name;out=M/(name+'.bf16.pt');receipt=M/(name+'.bf16.verified.json');v=files[name];assert p.stat().st_size==v['size'];t=time.perf_counter();source_sha=sha(p);assert source_sha==v['lfs']['sha256'];print('VERIFIED SOURCE',name,source_sha,flush=True)
 assert zipfile.is_zipfile(p),'Checkpoint must support safe memory mapping';print('UNSAFE GLOBALS',torch.serialization.get_unsafe_globals_in_checkpoint(p),flush=True)
 ckpt=torch.load(p,weights_only=True,mmap=True,map_location='cpu');assert 'model' in ckpt;sd=ckpt['model'];assert isinstance(sd,dict) and all(isinstance(x,torch.Tensor) for x in sd.values());print('STATE',len(sd),collections.Counter(str(x.dtype) for x in sd.values()),flush=True)
 cache={};dst={};n=0
 for k,x in sd.items():
  # Preserve aliases only when storage views have identical geometry.
  key=(x.untyped_storage().data_ptr(),x.storage_offset(),tuple(x.shape),tuple(x.stride()),str(x.dtype))
  if key in cache:y=cache[key]
  else:
   y=x.to(torch.bfloat16) if x.dtype in (torch.float32,torch.float64,torch.float16) else x.clone();cache[key]=y
  dst[k]=y;n+=x.numel()
  if len(dst)%100==0:print('CONVERTED TENSORS',len(dst),len(sd),flush=True)
 temp=out.with_suffix('.part');torch.save({'model':dst},temp,pickle_protocol=2);temp.rename(out);converted_sha=sha(out)
 # Confirm exact state keys and dtype/shape of every tensor in serialized output; compare actual values in chunks to conversion rule.
 check=torch.load(out,weights_only=True,mmap=True,map_location='cpu')['model'];assert set(check)==set(sd)
 for k,x in sd.items():
  y=check[k];assert y.shape==x.shape and y.dtype==dst[k].dtype and torch.equal(y,dst[k]),k
 r=dict(name=name,source_bytes=p.stat().st_size,source_sha256=source_sha,converted_bytes=out.stat().st_size,converted_sha256=converted_sha,tensors=len(sd),param_elements_including_aliases=n,conversion='float tensors -> BF16, exact cast; unchanged integer tensors; matching storage views share tensors',seconds=time.perf_counter()-t)
 receipt.write_text(json.dumps(r,indent=2));print('VERIFIED CONVERSION',json.dumps(r),flush=True)
