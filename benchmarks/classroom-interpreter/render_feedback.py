import run_lesson as run,json
D=run.D
run.load()
rows=json.loads((D/'lesson.json').read_text());feedback=json.loads((D/'feedback.json').read_text())
assert len(feedback)==len(rows)
for i,(subject,question,key,hint) in enumerate(rows,1):
 k=f'{i:02d}';r=feedback[k];a=run.prev()[f'lesson-{k}b-answer']
 run.speak(f'lesson-{k}c-feedback','Teacher',r['feedback'],{'subject':subject,'grade':r['grade'],'answer_key':key,'student_actual_asr':a['transcript'],'feedback_origin':'Dot-authored factual correction grounded in the actual recognized student answer'})
run.speak('lesson-99-outro','Teacher',"That's the end of today's lesson. You have explored science, mathematics, language, history and practical reasoning. Remember that finding and correcting a mistake is just as valuable as answering correctly the first time. Keep practising, and well done for taking part!")
