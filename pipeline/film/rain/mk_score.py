s=open('/home/claude/mm/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(28.42,28.6),(19.9+.5,20.45),(39.02,39.12)]").replace("mar=.9)","mar=.75,acc=.40,tub=.75,pic=.5,mbx=.85,vcl=.8,xyl=.7)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]")
h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,5.4,5.6,10.3,10.6,14.7,14.9,15.9,16,17.9,19.8,20.4,20.5,22.4,22.6,27,28.3,28.6,30.6,34.4,34.7,36.4,37.0,39.0,39.1,42.2,42.4,44.2,44.35,46],[1.0,1.0,.95,.95,1.1,1.2,1.2,1.1,1.0,1.05,1.2,1.1,1.0,1.0,1.0,1.05,1.0,.9,.9,.8,.95,1.0,.92,.88,1.0,1.0,1.0,1.0,.74,.78]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.180,'7':.200,'8':.176,'cta':.186}.get(k,.172)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,5.4),(5.6,10.5),(10.6,15.9),(16,22.3),(22.4,28.4),(28.6,34.4),(34.6,37),(37,39),(39.1,42.2),(42.3,45.9))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=46.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fxr.py').read()+"\n"+tail)
