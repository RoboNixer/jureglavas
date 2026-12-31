s=open('/home/claude/jureglavas/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
cr=open('/home/claude/jureglavas/pipeline/film/pumpkin/fx15.py').read();cr=cr[cr.index('def creak'):cr.index('def windy')]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(13.42,14.0),(17.42,18.18),(25.12,26.60)]").replace("mar=.9)","mar=.8,acc=.42,tub=.75,trb=.5,pic=.4,mbx=.8,vcl=.8,org=.55,gtr=.8)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,1.6,1.75,4.4,4.6,11,13.9,14,15,16.4,17.5,18.2,19.5,21,22.25,22.3,23.3,23.5,26.5,28,34,35.3,37.2,37.4,38.6,39.9,40.1,44.4,44.6,45.4],[1.15,1.1,1.1,1.05,.95,1.0,1.05,1.3,1.1,1.2,1.2,1.2,1.05,1.0,1.1,1.3,1.0,1.0,1.2,1.0,.95,1.0,.9,.85,1.1,1.05,.78,.78,1.2,1.25]);"+h[b:]
tail=tail.replace("O=.15","O=.10").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'4':.176,'cta':.186,'1':.182}.get(k,.172)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,1.5),(1.6,4.4),(4.5,14),(14,15),(15,17.5),(17.5,19.5),(19.6,21.1),(21.2,23.3),(23.4,26.5),(26.5,28),(28,34),(34.2,37.2),(37.3,40),(40,45))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.4'))\n"+open('music.py').read()+"\n"+h+"\n"+cr+open('fx17.py').read()+"\n"+tail)
