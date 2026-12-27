import subprocess,pathlib,json,wave,random,math,array
root=pathlib.Path('samples'); rows=[]
def gen(name,txt,voice='slt',sr=16000):
 p=root/(name+'.txt');p.write_text(txt)
 waw=root/(name+'.wav');subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','lavfi','-i',f'flite=textfile={p}:voice={voice}','-ar',str(sr),str(waw)],check=True)
 rows.append({'name':name,'path':str(waw),'reference':txt,'voice':voice})
 return waw
def fx(name,infile,reference,args):
 out=root/(name+'.wav');subprocess.run(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-i',str(infile),*args,str(out)],check=True);rows.append({'name':name,'path':str(out),'reference':reference});return out
ref='The quick brown fox jumps over the lazy dog. This is a speech recognition test.'
p=gen('clean',ref);gen('male',ref,'kal');gen('numbers','At nine thirty on Tuesday, Doctor Morgan ordered three hundred and forty two books for the library.');gen('short','Good morning.');gen('disfluencies','Uh, I, I think we should, um, start the meeting now.');gen('technical','The Python function returns a JSON object. The server uses HTTPS and a PostgreSQL database.');long_ref=' '.join(['The morning was calm and the sky was blue. We walked to the library and read a book about science. Then we discussed our plans for next week.']*5);gen('long',long_ref)
fx('fast',p,ref,['-af','atempo=1.6']);fx('slow',p,ref,['-af','atempo=0.7']);fx('quiet',p,ref,['-af','volume=0.03']);fx('telephone',p,ref,['-ar','8000','-af','highpass=f=300,lowpass=f=3400']);fx('stereo44100',p,ref,['-ar','44100','-ac','2']);fx('clip',p,ref,['-af','volume=15']);fx('padded',p,ref,['-af','adelay=2000,apad=pad_dur=2'])
with wave.open(str(p),'rb') as f: params=f.getparams(); a=array.array('h',f.readframes(f.getnframes()))
rms=math.sqrt(sum(x*x for x in a)/len(a)); rng=random.Random(123)
for db in [20,10,0,-5]:
 name=f'noise_{db}db'; sigma=rms/10**(db/20); b=array.array('h',(max(-32768,min(32767,round(x+rng.gauss(0,sigma)))) for x in a)); out=root/(name+'.wav')
 with wave.open(str(out),'wb') as f:f.setparams(params);f.writeframes(b.tobytes())
 rows.append({'name':name,'path':str(out),'reference':ref,'nominal_snr_db':db})
for name,vals in [('silence',[0]*48000),('noise_only',[round(rng.gauss(0,1000)) for _ in range(48000)])]:
 out=root/(name+'.wav');
 with wave.open(str(out),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(16000);f.writeframes(array.array('h',vals).tobytes())
 rows.append({'name':name,'path':str(out),'reference':''})
(root/'manifest.json').write_text(json.dumps(rows,indent=2)); print('Generated',len(rows),'fixtures')
