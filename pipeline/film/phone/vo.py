import numpy as np,soundfile as sf,os
from kokoro_onnx import Kokoro
K=Kokoro(os.path.expanduser('~/tts/kokoro-fp32.onnx'),os.path.expanduser('~/tts/voices.npz'))
for t,x,v,s in [('1',"This phone hasn't rung in sixty-one Sundays.",'af_heart',.92),('2',"But every week, she still sets a place for him.",'af_heart',.95),('3',"He's not a bad son.",'af_heart',.92),('4',"He just keeps thinking... I'll call her later.",'af_heart',.92),('5',"Hi Mum! It's me.",'am_michael',.92),('6',"Don't leave it for later. Memo Pie reminds you, on WhatsApp.",'af_heart',.97)]:
    a,sr=K.create(x,voice=v,speed=s,lang='en-us');a=np.asarray(a,'f4');i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-600):i[-1]+1800];sf.write(f'l_{t}.wav',a/abs(a).max()*.85,sr);print(t,round(len(a)/sr,2))
