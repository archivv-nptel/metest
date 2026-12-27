import run_lesson as run,json,sys
from pathlib import Path
D=run.D;run.L=D/'application-turns.jsonl';run.load()
r=run.prev()['app-01-reply'];txt=r['text'].replace('10:00 to 17:00','ten in the morning until five in the afternoon');txt=txt.rsplit(' You can plan a leisurely walk through the',1)[0]
run.speak('app-01-reply-clean','Teacher',txt,{'repair_of':r['id'],'repair':'Spell out the numeric times; remove only unfinished final clause caused by token cap. Raw model response remains in log.','llm_seconds':r['llm_seconds'],'llm_input':r['llm_input'],'llm_raw':r['llm_raw'],'translation_recognized':r['translation_recognized']})
run.speak('app-07-verification','Teacher',"Interpreter check before you leave: I need to correct a few details from our conversation. Saturday opening time is ten in the morning, and closing time is five in the afternoon. The regular ticket costs eight pounds, and the student ticket costs five pounds with a student ID. That's a three-pound discount, not five. The accessible entrance is on Oak Street. Please ask at reception for help.",{'origin':'Dot-authored fact check against the fictional museum facts, not an uncorrected Mythos reply.'})
