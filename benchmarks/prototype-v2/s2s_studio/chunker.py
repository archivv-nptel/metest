import re,time
class ClauseChunker:
    """Bound first speech latency without cutting a partial token or decimal."""
    def __init__(self,first_min_words=4,first_max_words=8,next_max_words=22):
        self.buf='';self.first=True;self.first_min=first_min_words;self.first_max=first_max_words;self.next_max=next_max_words
        self.first_token_at=None;self.first_clause_accum_ms=None
    def _mark(self):
        if self.first:
            self.first=False
            if self.first_token_at is not None:self.first_clause_accum_ms=(time.perf_counter()-self.first_token_at)*1000
    def feed(self,token):
        if self.first_token_at is None and token.strip():self.first_token_at=time.perf_counter()
        self.buf+=token;out=[]
        while self.buf.strip():
            cut=None
            # A following whitespace disambiguates internal decimal points.
            for m in re.finditer(r'[.!?;,:।॥](?=\s)', self.buf):
                words=len(self.buf[:m.end()].split())
                if self.first and words>=self.first_min or not self.first and (m.group() in '.!?।॥' and words>=10 or words>=self.next_max):
                    cut=m.end();break
            words=list(re.finditer(r'\S+\s+',self.buf))
            cap=self.first_max if self.first else self.next_max+6
            if len(words)>=cap:
                capcut=words[cap-1].end()
                if cut is None or capcut<cut:cut=capcut
            if cut is None:break
            out.append(self.buf[:cut].strip());self.buf=self.buf[cut:].lstrip();self._mark()
        return out
    def finish(self):
        r=self.buf.strip();self.buf=''
        if r:self._mark()
        return [r] if r else []
class ThinkFilter:
    """Streaming filter: hold possible tag prefixes until disambiguated."""
    def __init__(self): self.pending='';self.thinking=False
    def feed(self,s):
        self.pending+=s;out=''
        while self.pending:
            tag='</think>' if self.thinking else '<think>'
            if not self.thinking and '</think>' in self.pending.lower() and ('<think>' not in self.pending.lower() or self.pending.lower().find('</think>')<self.pending.lower().find('<think>')):
                self.pending=self.pending[self.pending.lower().find('</think>')+8:];continue
            i=self.pending.lower().find(tag)
            if i>=0:
                if not self.thinking:out+=self.pending[:i]
                self.pending=self.pending[i+len(tag):];self.thinking=not self.thinking;continue
            keep=next((n for n in range(min(len(tag)-1,len(self.pending)),0,-1) if tag.startswith(self.pending[-n:].lower()) or (not self.thinking and '</think>'.startswith(self.pending[-n:].lower()))),0)
            end=len(self.pending)-keep
            if not self.thinking:out+=self.pending[:end]
            self.pending=self.pending[end:];break
        return out
    def finish(self):return '' if self.thinking else self.pending
