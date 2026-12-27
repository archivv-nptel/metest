import requests,pathlib,json,concurrent.futures
p=pathlib.Path('real');p.mkdir(exist_ok=True)
def go(lang):
 try:
  r=requests.get('https://datasets-server.huggingface.co/first-rows',params={'dataset':'google/fleurs','config':lang,'split':'test'},timeout=60);r.raise_for_status();rows=r.json()['rows']; out=[]
  for row in rows[:2]:
   data=row['row']; audio=data['audio'][0];url=audio['src'];name=f'{lang}-{row["row_idx"]}.wav';q=requests.get(url,timeout=60);q.raise_for_status();(p/name).write_bytes(q.content);out.append({'lang':lang,'file':name,'text':data['raw_transcription'],'source':'google/fleurs test','row_idx':row['row_idx']})
  (p/(lang+'.json')).write_text(json.dumps(out,ensure_ascii=False)); print('OK',lang,flush=True)
 except Exception as e:print('ERROR',lang,repr(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(go,['hi_in','bn_in','es_419','fr_fr']))
