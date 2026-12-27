"""Local llama-server voice client. No remote URL or proxy; no reasoning is spoken."""
import json,time,threading,httpx
from .chunker import ThinkFilter
PROMPTS={
'en':'You are a fast, friendly voice assistant. Answer in one or two short sentences, at most 30 words for normal turns. Expand only for requested stories. Start with a short useful sentence. Remember the user and exact numbers, never identify your model unless asked. No closing filler, markdown, or emoji.',
'hi':'आप एक तेज़ और स्वाभाविक वॉइस असिस्टेंट हैं। देवनागरी में एक या दो छोटे वाक्य में उत्तर दें। नाम और पसंदीदा रंग याद रखें।',
'bn':'আপনি দ্রুত ও স্বাভাবিক ভয়েস অ্যাসিস্ট্যান্ট। এক বা দুইটি ছোট বাংলা বাক্যে উত্তর দিন। ব্যবহারকারীর নাম এবং পছন্দের রং মনে রাখুন।',
'es':'Eres un asistente de voz natural. Responde en español en una o dos frases breves. Recuerda el nombre y color favorito del usuario.',
'fr':'Vous êtes un assistant vocal naturel. Répondez en français en une ou deux phrases courtes. Retenez le prénom et la couleur préférée.'}
class ServerLLM:
    supports_thinking=True
    def __init__(self,port=8081,lang='en',sampling='greedy'):
        self.url=f'http://127.0.0.1:{int(port)}';self.lang=lang;self.lock=threading.Lock();self.client=httpx.Client(trust_env=False,timeout=httpx.Timeout(60,connect=5));self.last={};self.sampling=sampling
        if sampling not in ('greedy','user'):raise ValueError('Invalid sampler')
    def payload(self,messages,thinking=False,max_tokens=160,stream=True):
        p=dict(model='local',messages=messages,stream=stream,max_tokens=max_tokens,temperature=0.0,top_p=.95,top_k=20,cache_prompt=True,id_slot=0,chat_template_kwargs={'enable_thinking':thinking})
        if self.sampling=='user':p.update(temperature=.6 if thinking else .7,top_p=.95 if thinking else .8,presence_penalty=1.5,seed=42)
        return p
    def warm(self):
        with self.lock:
            t=time.perf_counter();r=self.client.post(self.url+'/v1/chat/completions',json=self.payload([{'role':'system','content':PROMPTS[self.lang]},{'role':'user','content':'OK'}],False,1,False));r.raise_for_status();return (time.perf_counter()-t)*1000
    def generate(self,history,utterance,stop,max_tokens=160,thinking=False):
        messages=[{'role':'system','content':PROMPTS[self.lang]},*history[-8:],{'role':'user','content':utterance}]
        with self.lock:
            self.last={};filt=ThinkFilter()
            if stop.is_set():return
            t=time.perf_counter();full=[];first=None;reason_chars=0
            with self.client.stream('POST',self.url+'/v1/chat/completions',json=self.payload(messages,thinking,max_tokens)) as resp:
                resp.raise_for_status()
                try:
                    for line in resp.iter_lines():
                        if stop.is_set():break
                        if not line.startswith('data: '):continue
                        if line[6:]=='[DONE]':break
                        chunk=json.loads(line[6:]);self.last.update({k:chunk[k] for k in ('timings','usage') if k in chunk})
                        for choice in chunk.get('choices',[]):
                            delta=choice.get('delta',{});reason_chars+=len(delta.get('reasoning_content') or '')
                            s=filt.feed(delta.get('content') or '')
                            if s:
                                if first is None:first=(time.perf_counter()-t)*1000
                                full.append(s);yield s
                    if not stop.is_set():
                        tail=filt.finish()
                        if tail:full.append(tail);yield tail
                finally:self.last.update(first_ms=first,total_ms=(time.perf_counter()-t)*1000,reply=''.join(full),reasoning_chars=reason_chars,aborted=stop.is_set())
    def close(self):self.client.close()
