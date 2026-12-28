import numpy as np,soundfile as sf,os
from kokoro_onnx import Kokoro
K=Kokoro(os.path.expanduser('~/tts/kokoro-fp32.onnx'),os.path.expanduser('~/tts/voices.npz'))
L=[('1',"My mum baked her own birthday cake.",.92),('2',"And she set a place... for each of us.",.92),('3',"This one was mine.",.90),('4',"She waited all day.",.90),('5',"We all forgot. Each of us thought... someone else had called.",.92),('6',"At midnight, she turned off the light.",.92),('7',"She never said a word.",.86),('8',"So this year, I texted Memo Pie.",.95),('9',"And it reminded all of us.",.93),('10',"Never forget the people... who never forget you.",.90),('11',"Memo Pie. Reminders, on WhatsApp.",.96)]
for t,x,s in L:
    a,sr=K.create(x,voice='af_heart',speed=s,lang='en-us');a=np.asarray(a,'f4');i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-600):i[-1]+1800];sf.write(f'l_{t}.wav',a/abs(a).max()*.85,sr);print(t,round(len(a)/sr,2))
