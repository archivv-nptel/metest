import json,pathlib,shutil
D=pathlib.Path(__file__).resolve().parent;W=D.parent;refs=D/'references';refs.mkdir(exist_ok=True)
base=json.loads((W/'asr-benchmark/phonon40/cases.json').read_text());cases=[]
for c in base:
 if 'turns' in c:
  for i,t in enumerate(c['turns']):cases.append({'id':f"{c['id']}-turn{i}",'group':c['id'],'lang':'en','category':c['category'],'text':t['text'],'gender':'m' if t['voice']=='Easton' else 'f'})
 else:cases.append({'id':c['id'],'group':c['id'],'lang':'en','category':c['category'],'text':c['text'],'gender':'m' if c['voice'] in ('Easton','The Thing Under the Stairs') else 'f'})
langs={'hi': [('hi-intro','नमस्ते। मेरा नाम आरव है और मुझे विज्ञान पढ़ना बहुत पसंद है। आज हम प्रकाश संश्लेषण के बारे में बात करेंगे।'),('hi-numbers','मेरे पास पाँच सौ रुपये हैं। तीन किताबें साठ रुपये की और दो पेंसिल पंद्रह रुपये की हैं। कुल दो सौ दस रुपये हुए, और दो सौ नब्बे रुपये बचे।')], 'bn':[('bn-intro','নমস্কার। আমার নাম মীরা, আমি আজ গ্রন্থাগারে এসেছি। বিজ্ঞান নিয়ে একটি বই এবং বাংলায় লেখা একটি গল্প খুঁজছি।'),('bn-numbers','গ্রন্থাগার সকাল নয়টা থেকে বিকেল চারটা পর্যন্ত খোলা থাকে। নিয়মিত টিকিট আশি টাকা, আর ছাত্রদের টিকিট পঞ্চাশ টাকা। তফাত ত্রিশ টাকা।')], 'zh':[('zh-intro','你好，我叫小明。我喜欢学习科学。今天我们来讨论植物如何通过光合作用制造自己的食物。'),('zh-numbers','我有五百元。三本笔记本每本六十元，两支铅笔每支十五元。一共二百一十元，还剩二百九十元。')], 'de':[('de-science','Guten Morgen. Mein Name ist Anna. Pflanzen nutzen Sonnenlicht, Wasser und Kohlendioxid, um Zucker herzustellen. Das nennt man Photosynthese.')], 'es':[('es-science','Buenos días. Me llamo Ana. Las plantas usan la luz del sol, el agua y el dióxido de carbono para producir azúcar mediante la fotosíntesis.')], 'fr':[('fr-science','Bonjour. Je m’appelle Camille. Les plantes utilisent la lumière du soleil, l’eau et le dioxyde de carbone pour fabriquer du sucre par photosynthèse.')], 'ja':[('ja-science','こんにちは。私は美咲です。植物は太陽の光と水、二酸化炭素を使って糖を作ります。この働きを光合成といいます。')], 'ko':[('ko-science','안녕하세요. 제 이름은 지민입니다. 식물은 햇빛과 물, 이산화탄소를 이용해 당을 만듭니다. 이를 광합성이라고 합니다.')], 'ru':[('ru-science','Здравствуйте. Меня зовут Анна. Растения используют солнечный свет, воду и углекислый газ для получения сахара в процессе фотосинтеза.')], 'pt':[('pt-science','Bom dia. Meu nome é Ana. As plantas usam a luz do sol, a água e o dióxido de carbono para produzir açúcar pela fotossíntese.')], 'it':[('it-science','Buongiorno. Mi chiamo Anna. Le piante usano la luce del sole, l’acqua e l’anidride carbonica per produrre zucchero attraverso la fotosintesi.')]}
for lg,ls in langs.items():
 for id,text in ls:cases.append({'id':id,'group':id,'lang':lg,'category':'Native language factual talk','text':text,'gender':'f'})
cases += [{'id':'quick-en','group':'quick-en','lang':'en','category':'Exact decimal (raw)','text':'The tolerance is 0.003 millimeters.','gender':'f'},{'id':'spelled-en','group':'spelled-en','lang':'en','category':'Exact decimal (spelled)','text':'The tolerance is zero point zero zero three millimeters, not zero point zero three millimeters.','gender':'f'}]
priority=['quick-en','zh-intro','hi-intro','bn-intro','spelled-en','01-horror-story','02-horror-character','03-technical-explanation','04-science-explanation','05-numbers-structured','06-names-and-homophones']
cases.sort(key=lambda x:priority.index(x['id']) if x['id'] in priority else (1000 if x['id']=='10-long-horror-explainer' else 100))
orig=next(x for x in base if x['id']=='07-dialogue');reftexts={'f':orig['turns'][0]['text'],'m':orig['turns'][1]['text']}
for g,i in [('f',0),('m',1)]:shutil.copyfile(W/'asr-benchmark/phonon40'/f'07-dialogue-turn{i}.wav',refs/f'{g}.wav')
(refs/'transcripts.json').write_text(json.dumps(reftexts,indent=2))
for which in ['omni','ming','qwen06','qwen17','breeze']:
 al={'omni':set(x['lang'] for x in cases),'ming':set('en zh ja ko de fr es'.split()),'qwen06':set('en zh ja ko de fr ru pt es it'.split()),'qwen17':set('en zh ja ko de fr ru pt es it'.split()),'breeze':{'en','zh'}}[which];r=[]
 for c in cases:
  if c['lang'] not in al:continue
  g=c['gender'];lang=c['lang'];row={'id':c['id'],'text':c['text'],'language':lang,'seed':42}
  if which=='omni':
   if lang in ('en','zh'):row['options']={'instruct':('female' if g=='f' else 'male')+(', american accent' if lang=='en' else '')}
   row['num_inference_steps']=16;row['guidance_scale']=2.;row.setdefault('options',{})['audio_chunk_duration_sec']=15.0
  elif which=='ming':
   row['guidance_scale']=2. # runtime-native fixed 10 flow intervals; unsupported num_inference_steps omitted
   if lang=='en':row['options']={'template_name':'ip','voice_id':'US_Emma' if g=='f' else 'US_James'}
   elif lang=='zh':row['options']={'template_name':'voice_design','instruct':'年轻女性，声音自然清晰' if g=='f' else '成年男性，声音清晰自然'}
   else:row.update({'voice_ref':str(refs/'f.wav'),'reference_text':reftexts['f'],'options':{'template_name':'multilingual','language':lang}})
   row['options']['text_chunk_size']=230
  elif which.startswith('qwen'):
   row.update({'voice_ref':str(refs/f'{g}.wav'),'reference_text':reftexts[g],'do_sample':True,'max_tokens':4096 if c['id'] in ('quick-en','zh-intro','spelled-en') else 512});row['options']={'text_chunk_size':240}
  r.append(row)
 if which=='omni':
  row=dict(r[0]);row['id']='omni-precision-32';row['num_inference_steps']=32;r.insert(1,row)
  r.insert(2,{'id':'omni-clone-en','text':r[0]['text'],'language':'en','seed':42,'num_inference_steps':16,'guidance_scale':2.0,'voice_ref':str(refs/'f.wav'),'reference_text':reftexts['f']})
 (D/(which+'-requests.json')).write_text(json.dumps({'requests':r},ensure_ascii=False,indent=2));print(which,len(r))
cases.extend([{'id':'omni-precision-32','group':'omni-precision-32','lang':'en','category':'Omni step-32 paired precision','text':'The tolerance is 0.003 millimeters.','gender':'f'},{'id':'omni-clone-en','group':'omni-clone-en','lang':'en','category':'Omni clone synthetic voice control','text':'The tolerance is 0.003 millimeters.','gender':'f'}]);(D/'cases.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2))
