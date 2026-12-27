import contextlib,os,json,time,threading,re
PROMPT="You are a voice assistant. Speak natural English, one to three concise sentences unless asked for a story or deep explanation. Never emit markdown, code fences, emoji, or thinking. Read numbers precisely, especially decimal zeros. Remember the conversation. If unclear, ask rather than guess."
@contextlib.contextmanager
def pin(mask):
    prior=None
    if mask and hasattr(os,'sched_getaffinity'):
        prior=os.sched_getaffinity(0);os.sched_setaffinity(0,mask)
    try:yield
    finally:
        if prior:os.sched_setaffinity(0,prior)
class LLM:
    def __init__(self,model,threads=4,backend='local',context=4096):
        self.backend=backend;self.lock=threading.Lock();self.ctx=context
        if backend=='local':
            from llama_cpp import Llama
            self.model=Llama(model_path=str(model),n_ctx=context,n_threads=threads,n_threads_batch=threads,n_gpu_layers=0,verbose=False)
        elif backend=='openai':
            import httpx
            self.client=httpx.Client(timeout=httpx.Timeout(20,connect=5),trust_env=True)
            self.url=os.environ['OPENAI_COMPAT_BASE_URL'].rstrip('/')+'/chat/completions'
            self.name=os.environ['OPENAI_COMPAT_MODEL'];self.key=os.environ.get('OPENAI_COMPAT_API_KEY','')
        else:raise ValueError('invalid backend')
    def generate(self,history,utterance,stop,max_tokens=160):
        prompt_text=PROMPT if not getattr(self,'fast',False) else PROMPT+' Start with a complete sentence of at most seven words, then only add essential detail. Use no more than two sentences for ordinary questions. For conversions, do not state imprecise equivalents.'
        messages=[{'role':'system','content':prompt_text},*history[-8:],{'role':'user','content':utterance[:2000]}]
        with self.lock, pin(getattr(self,"affinity",None)):
            if stop.is_set():return
            if self.backend=='local':
                from llama_cpp import StoppingCriteriaList,LogitsProcessorList
                # Official LFM3 text-only chat template defaults to thinking ON.
                # Explicit empty think block is the template's enable_thinking=False branch.
                prompt=''
                for item in messages:
                    content=re.sub(r'<\|[^|]{1,64}\|>|</?think>', '', item['content'])
                    prompt+='<|im_start|>'+item['role']+'\n'+('<think></think>' if item['role']=='assistant' else '')+content+'<|im_end|>\n'
                prompt+='<|im_start|>assistant\n<think></think>'
                tokens=self.model.tokenize(prompt.encode(),add_bos=True,special=True)
                if len(tokens)+max_tokens>=self.ctx:raise ValueError('conversation context limit; start a new session')
                self.last_generated_tokens=0
                import codecs
                decoder=codecs.getincrementaldecoder('utf-8')('replace')
                prior=[];ends={self.model.token_eos(),*self.model.tokenize(b'<|im_end|>',add_bos=False,special=True)}
                blocked=set()
                for tag in ('<think>','</think>'):
                    ids=self.model.tokenize(tag.encode(),add_bos=False,special=True)
                    if len(ids)==1:blocked.add(ids[0])
                def no_think(ids,scores):
                    for i in blocked:scores[i]=-float('inf')
                    return scores
                abort_cb=None
                if getattr(self,'fast',False):
                    import llama_cpp.llama_cpp as capi
                    abort_cb=capi.ggml_abort_callback(lambda _:stop.is_set())
                    capi.llama_set_abort_callback(self.model._ctx.ctx,abort_cb,None)
                s=self.model.generate(tokens,temp=.2,top_k=40,top_p=.9,repeat_penalty=1.12,reset=True,logits_processor=LogitsProcessorList([no_think]),stopping_criteria=StoppingCriteriaList([lambda ids,scores:stop.is_set()]))
                try:
                    for token in s:
                        if stop.is_set() or token in ends:break
                        self.last_generated_tokens+=1
                        part=decoder.decode(self.model.detokenize([token],prev_tokens=prior,special=False));prior.append(token)
                        if part:yield part
                        if self.last_generated_tokens>=max_tokens:break
                    if not stop.is_set():
                        tail=decoder.decode(b'',final=True)
                        if tail:yield tail
                except RuntimeError:
                    if not stop.is_set():raise
                finally:
                    s.close()
                    if abort_cb is not None:
                        capi.llama_set_abort_callback(self.model._ctx.ctx,capi.ggml_abort_callback(),None)
                        if stop.is_set():self.model.reset()
            else:
                headers={'Authorization':'Bearer '+self.key} if self.key else {}
                with self.client.stream('POST',self.url,headers=headers,json={'model':self.name,'messages':messages,'temperature':.25,'max_tokens':max_tokens,'stream':True,'chat_template_kwargs':{'enable_thinking':False}}) as resp:
                    resp.raise_for_status()
                    for line in resp.iter_lines():
                        if stop.is_set() or line=='data: [DONE]':break
                        if line.startswith('data: '):
                            d=json.loads(line[6:])['choices'][0]['delta'];part=d.get('content','')
                            if part:yield part
