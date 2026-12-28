import numpy as np,soundfile as sf,os,json
from kokoro_onnx import Kokoro
K=Kokoro(os.path.expanduser('~/tts/kokoro-fp32.onnx'),os.path.expanduser('~/tts/voices.npz'))
import parselmouth
from parselmouth.praat import call
def ps(x,sr,semi):
    s=parselmouth.Sound(x.astype(float),sr);m=call(s,"To Manipulation",.01,75,500);p=call(m,"Extract pitch tier");call(p,"Shift frequencies",0,99,semi,"semitones");call([p,m],"Replace pitch tier");return call(m,"Get resynthesis (overlap-add)").values[0].astype('f4')
L=[('b','R','Who texts you... every night at eight?','bf_emma',.95,-1),
('c','F',"Rose... please. Don't read that.",'bm_george',.95,-1.5),
('d','R',"Tell Rose, she's beautiful.",'bf_emma',.88,-1),
('e','R',"You need a reminder... to love me?",'bf_emma',.86,-1.5),
('f','F',"No... I never forget that I love you.",'bm_george',.9,-1.5),
('g','F',"I just forget... to say it.",'bm_george',.82,-2),
('h','R',"There. Now I have one too.",'bf_emma',.93,-1),
('n','N',"Say it tonight. Memopai will remind you, on WhatsApp.",'af_heart',1.0,0)]
out={}
for t,w,x,v,s,p in L:
    x=x.replace('Memopai','Memo Pie')
    a,sr=K.create(x,voice=v,speed=s,lang='en-gb' if v[0]=='b' else 'en-us')
    a=np.asarray(a,'f4');i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-600):i[-1]+1500]
    if p:a=ps(a,sr,p)
    a=a/abs(a).max()*.85;sf.write(f'l_{t}.wav',a,sr);out[t]=round(len(a)/sr,2)
print(out,sum(out.values()))
