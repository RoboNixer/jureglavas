import sys,json,soundfile as sf;sys.path.insert(0,'/home/claude/mm/pipeline/film')
import narr;from narr import *
narr.MOOD=dict(hook=(1.17,1.38,1.0),tell=(1.16,1.30,0.0),low=(1.04,1.18,-1.2),up=(1.15,1.42,1.2))
exec(open('script.py').read());x,m=narrate(PARTS,LANG,VOICE);sf.write('talk.wav',x,SR);json.dump({t:[round(a,3),round(b,3)] for t,a,b in m},open('parts.json','w'))
for t,a,b in m:sf.write(f'l_{t}.wav',resample_poly(x[int(a*SR):int(b*SR)],80,147),24000)
print('talk',round(len(x)/SR,1))
