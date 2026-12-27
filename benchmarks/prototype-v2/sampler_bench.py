"""Publisher-style sampling repeat with a fixed seed; separate from greedy evidence."""
import time,threading
from run_benchmark import server,MODEL,BASE,LFM,emit,rss,PORT,EN,ML
from s2s_studio.llm_client import ServerLLM
class SampledClient(ServerLLM):
    def payload(self,messages,thinking=False,max_tokens=160,stream=True):
        p=super().payload(messages,thinking,max_tokens,stream)
        p.update(temperature=.6 if thinking else .7,top_p=.95 if thinking else .8,top_k=20,presence_penalty=1.5,seed=42)
        return p
for name,path in [('base-sampled',BASE),('mythos-sampled',MODEL),('lfm-sampled',LFM)]:
    with server(path,name) as p:
        llm=SampledClient(PORT);llm.warm()
        for lang,questions in {'en':[EN[0],EN[1],EN[4]],'hi':ML['hi'],'bn':ML['bn']}.items():
            llm.lang=lang;history=[]
            for i,q in enumerate(questions,1):
                t=time.perf_counter();answer=''.join(llm.generate(history,q,threading.Event(),max_tokens=128 if lang=='en' else 96))
                emit(dict(stage='sampled',model=name,lang=lang,case=i,ref=q,reply=answer,elapsed_ms=(time.perf_counter()-t)*1000,details=llm.last,server_rss_mib=rss(p.pid)))
                history.extend([{'role':'user','content':q},{'role':'assistant','content':answer}])
        llm.lang='en'
        for thinking in (False,True):
            q='If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.'
            t=time.perf_counter();ans=''.join(llm.generate([],q,threading.Event(),max_tokens=384 if thinking else 96,thinking=thinking))
            emit(dict(stage='sampled_reasoning',model=name,thinking=thinking,ref=q,reply=ans,elapsed_ms=(time.perf_counter()-t)*1000,details=llm.last))
        llm.close()
