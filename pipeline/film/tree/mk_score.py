s=open('/home/claude/jureglavas/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(1.38,1.78),(4.02,4.18),(18.05,18.24),(39.24,39.38)]").replace("mar=.9)","mar=.8,acc=.42,tub=.7,pic=.45,mbx=.8,vcl=.95,stl=.8,uke=.7,sax=.5,cbl=.6)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.1,4.3,8.8,11.6,11.9,14.2,16.4,18.1,18.4,21.4,21.6,25.9,26.2,30.4,32.7,32.85,34.1,34.3,36.5,38.3,38.4,39.2,39.45,43.0,43.4,45],[1.2,1.15,1.1,1.1,1.1,1.15,1.15,1.3,1.3,1.1,1.1,1.05,1.05,1.1,1.1,1.0,.80,.80,1.1,1.1,1.05,.8,.8,.74,.74,1.15,1.2]);"+h[b:]
tail=tail.replace("O=.15","O=.03").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.180,'3':.176,'6':.182,'cta':.186}.get(k,.172)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,2.6),(2.7,4.1),(4.2,8.8),(8.9,11.6),(11.7,16),(16.4,18.2),(18.3,21.4),(21.5,26),(26,32.6),(32.8,34),(34.2,36.2),(36.6,38.3),(38.4,39.3),(39.5,45))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx16.py').read()+"\n"+tail)
