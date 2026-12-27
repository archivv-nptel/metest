import struct,pathlib,math,collections,json
D=pathlib.Path(__file__).resolve().parent;W=D.parent
paths=[*sorted((W/'major-tts-models').glob('*.gguf')),*pathlib.Path('/tmp/major-tts').glob('*.gguf')]
formats={0:'B',1:'b',2:'H',3:'h',4:'I',5:'i',6:'f',7:'B',10:'Q',11:'q',12:'d'}
def inspect(p):
 with p.open('rb') as f:
  def read(fmt):return struct.unpack('<'+fmt,f.read(struct.calcsize('<'+fmt)))[0]
  def string(keep=True):
   n=read('Q');assert n<1000000000
   if keep:return f.read(n).decode('utf-8',errors='replace')
   f.seek(n,1)
  def skip(t):
   if t==8:string(False)
   elif t==9:
    child,n=read('I'),read('Q');assert n<1000000000
    if child in formats:f.seek(n*struct.calcsize('<'+formats[child]),1)
    else:
     for _ in range(n):skip(child)
   else:f.seek(struct.calcsize('<'+formats[t]),1)
  assert f.read(4)==b'GGUF';v=read('I');assert v==3;nt,nkv=read('Q'),read('Q');assert nt<100000 and nkv<100000
  meta={}
  for _ in range(nkv):k=string();t=read('I');skip(t)
  c=collections.Counter();ns=collections.Counter();types=collections.Counter();samples=[]
  for _ in range(nt):
   name=string();nd=read('I');assert nd<10;dims=[read('Q') for i in range(nd)];typ=read('I');offset=read('Q');n=math.prod(dims);name_prefix=name.split('.')[0].split('/')[0].split('::')[0];c[name_prefix]+=n;types[str(typ)]+=n
   if len(samples)<8:samples.append(name)
  return {'file':p.name,'file_bytes':p.stat().st_size,'tensor_count':nt,'tensor_elements_including_buffers':sum(c.values()),'tensor_elements_by_prefix':dict(c),'tensor_elements_by_gguf_type':dict(types),'example_tensor_names':samples}
r=[inspect(p) for p in paths];print(json.dumps(r,indent=2));(D/'model-tensor-counts.json').write_text(json.dumps(r,indent=2))
