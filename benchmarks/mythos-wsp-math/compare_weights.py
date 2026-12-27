import gguf,numpy as np,pathlib,hashlib,json,collections
D=pathlib.Path(__file__).resolve().parent;p=D/'Qwen3.5-0.8B-matched-base-bf16.gguf';q=D/'mythos/Mythos-WSP-Qwen3.5-0.8B-bf16.gguf';a=gguf.GGUFReader(str(p));b=gguf.GGUFReader(str(q));ad={t.name:t for t in a.tensors};bd={t.name:t for t in b.tensors};diff=[];missing=list(set(ad)^set(bd));assert not missing,missing
for name in ad:
 x,y=ad[name],bd[name];assert x.shape.tolist()==y.shape.tolist() and x.tensor_type==y.tensor_type,(name,x.shape,y.shape,x.tensor_type,y.tensor_type)
 xx=x.data.reshape(-1);yy=y.data.reshape(-1);assert len(xx)==len(yy);n=0
 for i in range(0,len(xx),1048576):n+=np.count_nonzero(xx[i:i+1048576]!=yy[i:i+1048576]).item()
 if n:diff.append(dict(name=name,changed_storage_elements=n,total_storage_elements=len(xx),tensor_shape=x.shape.tolist(),type=str(x.tensor_type)))
print('tensor_count',len(ad),'different',len(diff));print(json.dumps(diff,indent=2));
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for r in iter(lambda:f.read(8*1024**2),b''):h.update(r)
 return h.hexdigest()
keys=['general.architecture','tokenizer.chat_template','qwen35.context_length','tokenizer.ggml.tokens','tokenizer.ggml.merges'];same={k:bool(a.fields[k].contents()==b.fields[k].contents()) if k in a.fields and k in b.fields else None for k in keys};out=dict(base_size=p.stat().st_size,base_sha256=sha(p),wsp_size=q.stat().st_size,wsp_sha256=sha(q),tensor_count=len(ad),tensor_shapes_and_types_match=True,field_equality=same,changed_tensor_count=len(diff),changed_tensors=diff,unchanged_tensor_count=len(ad)-len(diff));(D/'matched-weight-audit.json').write_text(json.dumps(out,indent=2));print('META',same,'base',out['base_sha256'])
