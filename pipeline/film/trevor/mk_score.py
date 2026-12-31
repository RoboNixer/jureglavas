import os
s=open(os.environ.get('R','/home/claude/w/r')+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(4.60,4.65),(14.95,15.1),(17.80,18.35),(26.24,26.31),(40.35,40.60),(45.56,46.42)]").replace("mar=.9)","mar=.95,acc=.42,tub=.7,pic=.40,mbx=.8,vcl=.95,uke=.8,whi=.42,ocr=.5,mut=.5,tbn=.5,vib=.8,sax=.4)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.6,4.7,11.7,12.7,15,15.2,18.2,18.4,21.4,21.7,24.9,25,26.3,26.7,29.5,29.8,35,35.2,36.4,36.45,37.7,37.8,42.55,42.6,47.25],[1.3,1.3,1.15,1.15,1.1,1.1,1.3,1.3,1.15,1.15,1.0,1.2,.85,.80,.95,1.05,1.15,1.15,1.2,1.2,1.0,1.0,1.4,1.4,1.0,1.0]);"+h[b:]
tail=tail.replace("O=.15","O=.85").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.180,'5b':.180,'6':.178,'cta':.186}.get(k,.172)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,.9),(1,2.4),(2.5,4.6),(4.7,8.4),(8.5,11.7),(12,15),(15.2,18),(18.3,21.4),(21.6,24.9),(25,26.2),(26.8,29.5),(29.8,35),(35.2,36.4),(36.5,37.7),(37.8,40.2),(40.6,42.5),(42.7,45.5),(45.7,47.2))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=47.25'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx18.py').read()+"\n"+tail)
