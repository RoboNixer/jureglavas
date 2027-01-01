R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(4.58,4.78),(11.30,11.42),(18.15,18.55),(28.05,28.65),(40.93,41.05),(45.35,45.5)]").replace("mar=.9)","mar=.9,acc=.42,tub=.7,pic=.36,mbx=.85,vcl=.95,uke=.8,whi=.42,ocr=.5,mut=.5,tbn=.5,vib=.8,sax=2.3)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h.replace("bass=.6","bass=1.7").replace("trem=.6","trem=1.2");a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.5,4.8,6.4,8.2,9.7,12,17,17.05,18.2,18.5,28,28.7,34.5,34.9,37.6,38.3,39,40.9,41.1,42.7,42.9,45,46.3,48.3,48.44,50.3],[1.08,1.08,1.0,.92,.82,.95,.92,1.0,.95,1.0,1.1,1.3,1.1,1.1,1.0,1.0,.95,.64,.64,.78,.85,1.0,.90,.66,.66,.80,.9]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.180,'4':.178,'4b':.180,'5':.178,'6':.178,'cta':.186}.get(k,.173)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,1.5),(2.2,4.3),(4.8,6),(6.5,7.8),(8.2,9.3),(9.6,11.6),(12.1,14.9),(15.3,17),(17.05,18),(18.5,20),(20.3,24.1),(24.6,27.9),(28.7,34.4),(34.9,37.5),(37.8,38.6),(39,40.7),(41.1,42.5),(43.1,45.9),(46.3,49.3))})\n"+tail[tail.index("\nM_=mu"):]
import re
fx=open('fx19.py').read()
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=50.3'))\n"+open('music.py').read()+"\n"+h+"\n"+fx+"\n"+tail)
