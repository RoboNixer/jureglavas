s=open('/home/claude/jureglavas/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(10.90,11.05),(17.55,18.6),(24.95,25.15),(27.95,28.3),(33.02,33.25)]").replace("mar=.9)","mar=.8,acc=.42,tub=.75,trb=.5,pic=.5,mbx=.8,vcl=.8)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,3.8,4,9,9.2,12,12.1,15,15.3,17.5,19,22,25,25.3,28.2,28.5,33,33.9,36.2,36.3,37.15,37.3,37.5,39.7,39.85,43.4,43.7,45],[1.25,1.15,1.0,1.0,1.05,1.05,1.15,1.15,1.0,.95,1.1,1.25,1.25,1.1,1.05,1.1,1.05,1.0,.85,.52,.60,1.25,1.1,1.0,.72,.72,1.25,1.3]);"+h[b:]
tail=tail.replace("O=.15","O=.10").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'4':.172,'6':.186,'cta':.186,'1':.176}.get(k,.168)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,3.9),(4,9.1),(9.2,12),(12.1,15),(15.1,17.6),(17.7,25),(25.2,28.2),(28.3,33),(33,36.2),(36.3,37.4),(37.5,39.7),(39.8,45))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx15.py').read()+"\n"+tail)
