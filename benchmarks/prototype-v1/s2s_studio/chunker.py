import re
class ClauseChunker:
    def __init__(self):
        self.buf='';self.first=True
    def feed(self,token):
        self.buf+=token;out=[]
        while True:
            # Wait for a following character to distinguish decimal and url punctuation.
            matches=list(re.finditer(r'[.!?;,:](?=\s)', self.buf))
            cut=None
            for m in matches:
                s=self.buf[:m.end()];words=len(s.split())
                if (m.group() in '.!?' and words>=3) or (self.first and words>=7 and m.group() in ',;:') or (words>=30):
                    cut=m.end();break
            if cut is None:
                # Hard bound for intentionally long punctuation-free replies.
                words=list(re.finditer(r'\S+\s+',self.buf))
                if len(words)>=30:cut=words[29].end()
                else:break
            out.append(self.buf[:cut].strip());self.buf=self.buf[cut:].lstrip();self.first=False
        return out
    def finish(self):
        r=self.buf.strip();self.buf='';return [r] if r else []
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
