import sys,json,soundfile as sf;sys.path.insert(0,'/home/claude/mm/pipeline/film')
import narr;from narr import *
narr.MOOD=dict(hook=(1.20,1.38,1.0),tell=(1.21,1.30,0.0),low=(1.08,1.18,-1.2),up=(1.20,1.42,1.2))
exec(open('script.py').read())
x,m=narrate([('8b',"Now he's back in there.",'tell',.5),('9',"So don't leave the note in the fridge. Text Memopai! Memopai dot com.",'up',.5)],LANG,VOICE);print(m)
t,a,b=m[1];y=x[int(a*SR):int(b*SR)];T,_=sf.read('talk.wav');T=np.concatenate([T[:int(42.152*SR)],y,np.zeros(int(.5*SR))]);sf.write('talk.wav',T,SR);sf.write('l_9.wav',resample_poly(y,80,147),24000)
P=json.load(open('parts.json'));P['9']=[42.152,round(42.152+b-a,3)];json.dump(P,open('parts.json','w'));print(P['9'],len(T)/SR)
