import time,threading,json
from run_benchmark import server,MODEL,emit,PORT
from s2s_studio.llm_client import ServerLLM
with server(MODEL,'mythos-abort') as p:
    llm=ServerLLM(PORT);llm.warm()
    history=[{'role':'user','content':'My exact measurement is 0.003 mm.'},{'role':'assistant','content':'I will remember 0.003 mm.'}]
    stop=threading.Event();raw=[];t=time.perf_counter();abort_set=None
    for s in llm.generate(history,'Tell a very long story of 200 words about a midnight railway station.',stop,max_tokens=512):
        raw.append(s)
        if len(raw)>=8 and abort_set is None:
            abort_set=time.perf_counter();stop.set()
    end=time.perf_counter()
    emit(dict(stage='active_abort',model='mythos',reply_prefix=''.join(raw),abort_ms=(end-abort_set)*1000 if abort_set else None,details=llm.last))
    t=time.perf_counter();reply=''.join(llm.generate(history,'What exact measurement did I tell you?',threading.Event(),max_tokens=64))
    emit(dict(stage='post_abort',model='mythos',reply=reply,total_ms=(time.perf_counter()-t)*1000,details=llm.last))
    llm.close()
