import os,time,threading,json,resource
from s2s_studio.llm_engine import LLM
os.environ['OMP_NUM_THREADS']='4'
m=LLM('models/llm/LFM3-1.7B-Q4_K_M.gguf',4)
hist=[{'role':'user','content':'Hello.'},{'role':'assistant','content':'Hello. How can I help?'},{'role':'user','content':'Remember 0.003 mm.'},{'role':'assistant','content':'I will remember zero point zero zero three millimeters.'},{'role':'user','content':'What is a micrometer?'},{'role':'assistant','content':'A micrometer is one millionth of a meter.'},{'role':'user','content':'What is the ninety-ninth item?'},{'role':'assistant','content':'It is the item just before the hundredth.'}]
start=time.perf_counter();first=None;parts=[]
for x in m.generate(hist,'What measurement did I ask you to remember?',threading.Event()):
 if first is None:first=time.perf_counter()
 parts.append(x)
end=time.perf_counter()
assert first is not None and m.last_generated_tokens>1
print(json.dumps({'llm':'LFM3-1.7B-Q4_K_M','threads':4,'history_turns':4,'TTFT_ms':(first-start)*1000,'generated_tokens':m.last_generated_tokens,'tokens_s_after_first':(m.last_generated_tokens-1)/(end-first),'total_ms':(end-start)*1000,'reply':''.join(parts),'peak_RSS_GiB':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024*1024)}))
