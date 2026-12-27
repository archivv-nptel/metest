class PCM16 extends AudioWorkletProcessor {
 constructor(){super();this.step=sampleRate/16000;this.remaining=this.step;this.sum=0;this.buf=new Int16Array(320);this.i=0;}
 process(inputs){const a=inputs[0]?.[0];if(!a)return true;
  for(let v of a){let left=1;while(left>1e-7){let weight=Math.min(left,this.remaining);this.sum+=v*weight;this.remaining-=weight;left-=weight;if(this.remaining<1e-7){this.buf[this.i++]=Math.round(Math.max(-1,Math.min(1,this.sum/this.step))*32767);this.sum=0;this.remaining=this.step;if(this.i===320){this.port.postMessage(this.buf.buffer,[this.buf.buffer]);this.buf=new Int16Array(320);this.i=0;}}}}
  return true;}
}
registerProcessor('pcm16',PCM16);
