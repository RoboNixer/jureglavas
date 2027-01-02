R='/home/claude/mm'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(4.80,4.85),(6.38,6.44),(13.62,13.72),(21.38,21.62),(40.98,41.2)]").replace("mar=.9)","mar=.9,acc=2.3,mut=.24,gtr=.95,dst=.62,pbs=.55,mbx=.85,vcl=.95,vib=.95,xyl=.5,nyl=1.15,tub=.7,pic=.36,org=.3)")
a=h.index("au=np.interp(") if "au=np.interp(" in h else None
DRM='''
def kit_(L):
    s=sy;s.program_select(9,fid,0,0,True);ev=sorted([(t,1,p,v) for t,p,v in L]+[(t+.10,0,p,0) for t,p,v in L],key=lambda e:(e[0],e[1]));out=[];pos=0
    for t,on,p,v in ev+[(END,2,0,0)]:
        k=max(pos,int(max(0,t)*sr))
        if k>pos:out.append(np.frombuffer(bytes(s.generate(k-pos)),dtype='f4').reshape(-1,2).copy());pos=k
        if on==1:s.noteon(9,p,int(min(127,v)))
        elif on==0:s.noteoff(9,p)
    s.generate(sr*3);x=np.concatenate(out)[:N];return np.pad(x,((0,N-len(x)),(0,0)))
_d=kit_(DR_);print('drums',abs(_d).max());_d=_d+sosfilt(butter(2,1400,'high',fs=sr,output='sos'),_d,axis=0)*1.3-sosfilt(butter(2,110,fs=sr,output='sos'),_d,axis=0)*.35;mu+=_d*1.05
_u=kit_(DU);_u=sosfilt(butter(3,230,fs=sr,output='sos'),_u,axis=0)*2.1+sosfilt(butter(2,[230,900],'band',fs=sr,output='sos'),_u,axis=0)*.12;print('upstairs',abs(_u).max());mu+=_u*.72
'''
b=h.index("mu*=au[:,None]") if "mu*=au[:,None]" in h else None
print('au',a,b)
if a is not None:h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.8,4.9,6.4,6.5,9.6,13.4,13.7,15.5,17.5,19.69,19.72,21.3,21.6,25.3,28.6,32.2,33.6,34.3,39.2,39.45,40.9,41.1,43.5,43.9,44.1,46.3,46.6,49.2],[1.1,1.1,.9,.9,1.1,1.1,1.1,1.1,1,1,1,.95,.95,1,1.15,1.1,1,1,1.0,1.0,1.35,1.35,.9,.9,.9,1.05,1.05,1.15,1.1]);"+h[b:]
h=h.replace("dry=mu.copy()",DRM+"dry=mu.copy()")
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.184,'4b':.186,'5':.188,'7':.188,'8':.196,'8b':.205,'cta':.188}.get(k,.178)")
tail=tail.replace("mu*.68","mu*.92").replace("1-.76*np.clip","1-.70*np.clip")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in zip([0,2.1,4.85,6.42,7.96,9.62,12.1,13.72,15.55,17.42,19.72,21.4,23.6,25.4,27.02,28.66,32.24,33.62,34.5,36.3,39.24,40.88,43.95],[2.1,4.85,6.42,7.96,9.62,12.1,13.72,15.55,17.42,19.72,21.4,23.6,25.4,27.02,28.66,32.24,33.62,34.5,36.3,39.24,40.88,43.95,49.2])})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=49.2'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
