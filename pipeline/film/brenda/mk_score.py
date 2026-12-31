s=open('/home/claude/w/r/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(5.30,5.50),(10.90,11.25),(21.95,22.0),(35.60,36.5)]").replace("mar=.9)","mar=.8,acc=.42,tub=.7,pic=.45,mbx=.8,vcl=.95,uke=.7,whi=.42,ocr=.5)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,5.3,5.5,6.7,6.8,8.5,11,11.3,12.1,13.2,14.7,14.9,21.0,22.6,22.8,28.3,28.5,31.3,31.5,33.0,33.2,35.6,36.5,38,38.2,41.6,41.8,45.2,46.4],[1.2,1.2,1.2,1.2,1.0,1.0,1.1,1.25,1.25,1.2,1.2,1.35,1.35,1.35,1.15,1.15,1.1,1.1,1.05,1.05,.76,.78,1.3,1.3,1.08,1.08,.80,.86,.95]);"+h[b:]
tail=tail.replace("O=.15","O=.03").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.180,'3':.176,'6':.182,'cta':.186}.get(k,.172)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,3.5),(3.6,5.3),(5.4,6.7),(6.8,8.5),(8.6,12),(12.2,14.7),(14.8,21.5),(22.7,28.3),(28.4,31.3),(31.4,33),(33.1,35.6),(35.7,38),(38.2,41.7),(41.8,46.3))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=46.4'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx17.py').read()+"\n"+tail)
