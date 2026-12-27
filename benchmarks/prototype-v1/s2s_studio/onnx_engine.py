import pathlib
import numpy as np
import onnxruntime as ort
ort.disable_telemetry_events()
class Q4:
 def __init__(self,processor,dir='models/nano-onnx/onnx',threads=6):
  self.p=processor; o=ort.SessionOptions();o.intra_op_num_threads=threads;o.inter_op_num_threads=1
  self.enc=ort.InferenceSession(str(pathlib.Path(dir)/'encoder_model_q4.onnx'),sess_options=o,providers=['CPUExecutionProvider'])
  self.dec=ort.InferenceSession(str(pathlib.Path(dir)/'decoder_model_merged_q4.onnx'),sess_options=o,providers=['CPUExecutionProvider'])
 def transcribe(self,a,max_tokens=96,stop=None):
  x=self.p.apply_transcription_request(a,language='en',transcript_mode='clean'); features=x['input_features'].numpy(); ids=x['decoder_input_ids'].numpy(); output=list(ids[0])
  h=self.enc.run(['last_hidden_state'],{'input_features':features})[0]; cache={i.name:np.zeros((1,4 if '.decoder.' in i.name else 8,0,128),np.float32) for i in self.dec.get_inputs() if i.name.startswith('past_key_values.')}
  for i in range(max_tokens):
   if stop is not None and stop.is_set():break
   outs=self.dec.run(None,{'input_ids':ids,'encoder_hidden_states':h,**cache});tok=int(outs[0][0,-1].argmax());output.append(tok)
   if tok==self.p.tokenizer.eos_token_id:break
   for info,value in zip(self.dec.get_outputs()[1:],outs[1:]):
    key=info.name.replace('present.','past_key_values.')
    if value.shape[2] or cache[key].shape[2]==0:cache[key]=value
   ids=np.array([[tok]],np.int64)
  return self.p.tokenizer.decode(output,skip_special_tokens=True).strip()
