import pathlib,json,time,urllib.request,sys,re,os,hashlib,statistics
from math_verify import parse,verify
D=pathlib.Path(__file__).parent;O=D/'results';O.mkdir(exist_ok=True);model=sys.argv[1];mode='nonthinking' if len(sys.argv)>2 and sys.argv[2]=='nonthinking' else 'thinking';selected=json.loads((D/'sample.json').read_text());demo=dict(problem='What is the sum of the first 10 primes?',answer='129',subject='Publisher usage example',unique_id='publisher-demo',level=0);jobs=([demo]+selected)[:int(os.environ.get("WSP_LIMIT","8"))]
L=O/'wsp-math-results.jsonl';done={(x['model'],x['mode'],x['id']) for x in map(json.loads,L.read_text().splitlines()) if x.get('status')=='ok'} if L.exists() else set()
def last_boxed(s):
 best=None
 for m in re.finditer(r'\\boxed\s*\{',s):
  start=m.end();dep=1;i=start
  while i<len(s) and dep:
   if s[i]=='{' and (i==0 or s[i-1]!='\\'):dep+=1
   elif s[i]=='}' and (i==0 or s[i-1]!='\\'):dep-=1
   i+=1
  if dep==0:best=s[start:i-1]
 return best
def save(row):
 with L.open('a',encoding='utf8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps({k:row.get(k) for k in ['model','mode','id','status','correct','boxed','expected','finish','completion_tokens','wall_seconds','speed_tok_s','reasoning_chars','error']},ensure_ascii=False),flush=True)
for r in jobs:
 if (model,mode,r['unique_id']) in done:continue
 prompt=r['problem']+'\nPlease reason step by step, and put your final answer within \\boxed{}.'
 p=dict(model='local',messages=[{'role':'user','content':prompt}],stream=True,max_tokens=32768 if mode=='thinking' else 8192,temperature=.6 if mode=='thinking' else .7,top_p=.95 if mode=='thinking' else .8,top_k=20,presence_penalty=1.5,seed=42,chat_template_kwargs={'enable_thinking':mode=='thinking'},cache_prompt=False,stream_options={'include_usage':True})
 start=time.perf_counter();first=None;final_first=None;reason=[];final=[];usage={};timings={};finish=None;last_status=start
 try:
  req=urllib.request.Request('http://127.0.0.1:8768/v1/chat/completions',data=json.dumps(p).encode(),headers={'Content-Type':'application/json'})
  with urllib.request.urlopen(req,timeout=2400) as resp:
   for b in resp:
    if not b.startswith(b'data: '):continue
    raw=b[6:].strip()
    if raw==b'[DONE]':break
    x=json.loads(raw)
    if x.get('usage'):usage=x['usage']
    if x.get('timings'):timings=x['timings']
    for c in x.get('choices',[]):
     d=c.get('delta',{});z=d.get('reasoning_content') or '';s=d.get('content') or ''
     if (z or s) and first is None:first=time.perf_counter()-start
     if s and final_first is None:final_first=time.perf_counter()-start
     if z:reason.append(z)
     if s:final.append(s)
     if c.get('finish_reason'):finish=c['finish_reason']
    if time.perf_counter()-last_status>60:
     print('running',model,r['unique_id'],'elapsed',round(time.perf_counter()-start,1),'generated_characters',sum(map(len,reason))+sum(map(len,final)),flush=True);last_status=time.perf_counter()
  wall=time.perf_counter()-start;f=''.join(final);rr=''.join(reason);all_text=rr+f;box=last_boxed(all_text);gold=r['answer'];correct=False;err=None
  if box is not None:
   try:correct=bool(verify(parse(r'\boxed{'+gold+'}'),parse(r'\boxed{'+box+'}')))
   except Exception as e:err=repr(e)
  # Keep actual final response and last boxed expression, not raw reasoning trace. Hash reasoning for provenance.
  tokens=usage.get('completion_tokens',timings.get('predicted_n'));save(dict(model=model,mode=mode,id=r['unique_id'],subject=r['subject'],level=r['level'],status='ok',input=prompt,expected=gold,boxed=box,boxed_in_final=last_boxed(f) is not None,final_output=f,correct=correct,grader_error=err,finish=finish,truncated=finish=='length',reasoning_chars=len(rr),reasoning_sha256=hashlib.sha256(rr.encode()).hexdigest(),completion_tokens=tokens,wall_seconds=wall,first_token_seconds=first,first_final_seconds=final_first,speed_tok_s=(tokens/wall if tokens else None),usage=usage,timings=timings))
 except Exception as e:save(dict(model=model,mode=mode,id=r['unique_id'],subject=r['subject'],level=r['level'],status='error',input=prompt,expected=r['answer'],error=repr(e),wall_seconds=time.perf_counter()-start))
