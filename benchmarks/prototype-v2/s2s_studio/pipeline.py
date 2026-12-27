import asyncio,time,threading,resource,contextlib
import numpy as np
from .chunker import ClauseChunker,ThinkFilter
from .text_normalizer import normalize

class Turn:
    def __init__(self,id,eos,voice,audio_seconds):
        self.id=id;self.cancel=asyncio.Event();self.stop=threading.Event();self.eos=eos;self.voice=voice
        self.metrics={'turn_id':id,'User_Audio_s':audio_seconds,'STT_ms':None,'LLM_TTFT_ms':None,'TTS_First_Chunk_ms':None,'Voice_to_Voice_TTFA_ms':None,'Total_Turn_ms':None,'Barge_In_Abort_ms':None,'Peak_RSS_GiB':None,'transcript':'','reply':'','status':'running'}
        self.task=None;self.first_pcm=None;self.stop_at=None
    def interrupt(self):
        if not self.stop.is_set():self.stop_at=time.perf_counter();self.stop.set();self.cancel.set()

class Pipeline:
    """One session with ordered turn IDs, bounded queues, hot shared engines."""
    def __init__(self,stt,llm,tts,emit):
        self.stt=stt;self.llm=llm;self.tts=tts;self.emit=emit
        self.lang='en';self.thinking=False;self.history=[];self.current=None;self.seq=0;self.results=[];self.tasks=set();self.voice='Easton'
    async def interrupt(self):
        old=self.current
        if old and old.task:
            if not old.task.done():old.interrupt()
            # Receiver clears every scheduled source and discards packets with the old ID.
            await self.emit({'type':'interrupt','turn_id':old.id})
            return old
    async def start(self,audio,eos=None):
        await self.interrupt();self.seq+=1
        turn=Turn(self.seq,eos if eos is not None else time.perf_counter(),self.voice,len(audio)/16000)
        self.current=turn
        turn.task=asyncio.create_task(self._run(turn,np.array(audio,dtype=np.float32,copy=True)))
        self.tasks.add(turn.task);turn.task.add_done_callback(self.tasks.discard)
        return turn
    async def close(self):
        await self.interrupt()
        if self.tasks:await asyncio.gather(*list(self.tasks),return_exceptions=True)
    async def _run(self,turn,audio):
        m=turn.metrics;loop=asyncio.get_running_loop();clauses=asyncio.Queue(maxsize=8);packets=asyncio.Queue(maxsize=12)
        # Worker backpressure uses finite waits and never waits indefinitely after cancel.
        def put(q,item):
            f=asyncio.run_coroutine_threadsafe(q.put(item),loop)
            while True:
                try:f.result(timeout=.04);return True
                except TimeoutError:
                    if turn.stop.is_set():f.cancel();return False
                except Exception:return False
        async def notice(kind,**kw):
            if self.current is turn and not turn.stop.is_set():await self.emit({'type':kind,'turn_id':turn.id,**kw})
        start=time.perf_counter();workers=[]
        try:
            await notice('state',state='Transcribing')
            t=time.perf_counter();transcript=await asyncio.to_thread(self.stt.transcribe,audio,turn.stop);m['STT_ms']=(time.perf_counter()-t)*1000
            m['transcript']=transcript
            if turn.stop.is_set():return
            if not transcript.strip():m['status']='empty';return
            await notice('transcript',text=transcript);await notice('state',state='Thinking')
            def produce():
                c=ClauseChunker();filt=ThinkFilter();start_llm=time.perf_counter();first=True;reply=[]
                try:
                    it=self.llm.generate(list(self.history),transcript,turn.stop,thinking=self.thinking,max_tokens=2048 if self.thinking else 160) if getattr(self.llm,'supports_thinking',False) else self.llm.generate(list(self.history),transcript,turn.stop)
                    try:
                        for s in it:
                            if turn.stop.is_set():break
                            visible=filt.feed(s)
                            if not visible:continue
                            if first:m['LLM_TTFT_ms']=(time.perf_counter()-start_llm)*1000;first=False
                            reply.append(visible)
                            for clause in c.feed(visible):
                                if not put(clauses,clause):return
                        if not turn.stop.is_set():
                            tail=filt.finish();reply.append(tail)
                            for clause in c.feed(tail)+c.finish():
                                if not put(clauses,clause):return
                    finally:it.close()
                except BaseException as e:m['llm_error']=repr(e);turn.stop.set()
                finally:
                    m['reply']=''.join(reply).strip();m['First_Clause_Accum_ms']=c.first_clause_accum_ms
                    if turn.stop_at is not None:m['LLM_Abort_ms']=(time.perf_counter()-turn.stop_at)*1000
                    if not turn.stop.is_set():put(clauses,None)
            def synthesize():
                try:
                    while not turn.stop.is_set():
                        fut=asyncio.run_coroutine_threadsafe(clauses.get(),loop)
                        while True:
                            try:clause=fut.result(timeout=.04);break
                            except TimeoutError:
                                if turn.stop.is_set():fut.cancel();return
                        if clause is None:return
                        spoken=normalize(clause,self.lang)
                        if spoken:m['spoken_chunks']=m.get('spoken_chunks',[])+[spoken]
                        if not spoken:continue
                        t=time.perf_counter()
                        stream=self.tts.stream(spoken,turn.voice,turn.stop)
                        try:
                            for pcm in stream:
                                if turn.stop.is_set():break
                                if m['TTS_First_Chunk_ms'] is None:m['TTS_First_Chunk_ms']=(time.perf_counter()-t)*1000
                                if not put(packets,(time.perf_counter(),pcm)):return
                        finally:stream.close()
                except BaseException as e:m['tts_error']=repr(e);turn.stop.set()
                finally:
                    if turn.stop_at is not None:m['TTS_Abort_ms']=(time.perf_counter()-turn.stop_at)*1000
                    if not turn.stop.is_set():put(packets,None)
            workers=[asyncio.create_task(asyncio.to_thread(produce)),asyncio.create_task(asyncio.to_thread(synthesize))]
            spoke=False
            while not turn.stop.is_set():
                try:packet=await asyncio.wait_for(packets.get(),.04)
                except asyncio.TimeoutError:continue
                if packet is None:break
                if turn.stop.is_set() or self.current is not turn:break
                _,pcm=packet
                if not spoke:
                    turn.first_pcm=time.perf_counter();m['Voice_to_Voice_TTFA_ms']=(turn.first_pcm-turn.eos)*1000
                    await notice('state',state='Speaking');spoke=True
                await notice('pcm',pcm=pcm,sample_rate=self.tts.sample_rate)
            await asyncio.gather(*workers)
            if not turn.stop.is_set():
                m['status']='ok' if spoke else 'empty'
                if spoke:
                    self.history.extend([{'role':'user','content':transcript},{'role':'assistant','content':m['reply']}]);self.history=self.history[-8:]
                await notice('reply',text=' '.join(m.get('spoken_chunks',[])))
        except Exception as e:m['error']=repr(e);turn.stop.set()
        finally:
            if workers:await asyncio.gather(*workers,return_exceptions=True)
            if turn.stop_at is not None:
                m['status']='interrupted';m['Barge_In_Abort_ms']=(time.perf_counter()-turn.stop_at)*1000
            elif turn.stop.is_set():m['status']='error'
            m['Total_Turn_ms']=(time.perf_counter()-turn.eos)*1000
            m['Peak_RSS_GiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024*1024)
            self.results.append(m.copy())
            await self.emit({'type':'metrics','turn_id':turn.id,'metrics':m.copy()})
            if self.current is turn and not turn.stop.is_set():await notice('state',state='Listening')
