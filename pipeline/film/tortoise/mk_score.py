s=open('/home/claude/mm/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(10.50,10.60),(12.14,12.30),(23.08,23.20),(28.44,28.75),(36.16,36.24),(41.72,41.85)]").replace("mar=.9)","mar=.75,acc=.45,tub=.75,pic=.45,mbx=.9,vcl=.8,xyl=.65,tbn=.8)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]")
h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.4,4.6,7.5,7.8,9.8,9.9,12.1,12.4,14.6,14.75,21.0,21.15,23.1,23.3,25.1,25.3,29.9,30.0,36.1,36.3,36.85,38.9,39.0,41.9,42.1,44.4,44.55,47.8],[1.0,1.0,.95,.95,1.05,1.05,1.0,1.0,.95,.95,1.05,1.05,1.05,1.05,1.0,1.0,.95,.95,.95,1.05,1.05,.84,.84,.95,.95,1.0,1.0,.62,.66]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.184,'7':.205,'9':.190,'5':.180}.get(k,.176)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,4.4),(4.6,9.8),(9.9,12.2),(12.4,14.6),(14.8,21),(21.1,25),(25.3,29.6),(30,36.1),(36.9,38.9),(39,41.8),(42.1,47.5))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=47.8'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
