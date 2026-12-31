s=open('/home/claude/jureglavas/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(7.86,8.28),(16.62,16.68),(21.88,22.0),(24.30,24.6),(36.63,36.66),(38.62,38.76)]").replace("mar=.9)","mar=.8,acc=.42,tub=.75,trb=.45,pic=.5,mbx=.8,vcl=.8,xyl=.8,lyr=.9,pan=.75)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,5.4,5.6,9.3,9.4,10.8,14.0,14.2,16.6,16.7,19.3,20.5,21.9,22,24.4,24.6,30.4,31.4,31.5,33.7,33.9,36.5,36.65,38.6,38.7,40.8,41,43.0,43.1,45],[.95,.85,1.0,1.0,1.0,1.1,1.15,1.2,1.15,1.05,1.05,1.25,1.25,1.0,1.0,1.0,1.1,1.0,.34,.38,.80,.80,.62,.62,1.1,1.1,.95,.9,.68,.8]);"+h[b:]
tail=tail.replace("O=.15","O=.06").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.178,'5':.176,'7':.198,'cta':.184}.get(k,.170)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,5.4),(5.6,9.2),(9.3,14),(14,16.6),(16.7,21.8),(22,24.5),(24.6,30.4),(30.5,31.4),(31.5,33.7),(33.8,36.5),(36.6,38.6),(38.7,40.8),(41,45))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx16.py').read()+"\n"+tail)
