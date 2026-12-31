s=open('/home/claude/jureglavas/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(1.34,1.50),(8.33,8.46),(13.18,13.40),(24.02,25.7),(33.98,34.22)]").replace("mar=.9)","mar=.8,acc=.42)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,1.2,1.5,8.3,8.5,11.6,14.4,20,20.4,25.8,29.8,32.1,33.9,34.2,34.66,34.86,35.95,36.05,36.2,37.85,38.1,38.5,42],[1.2,1.1,1.0,1.0,1.05,1.0,1.0,1.05,1.15,1.05,1.0,.8,.95,1.6,1.55,.85,.85,1.1,.85,.85,1.15,.95,1.15]);"+h[b:]
tail=tail.replace("O=.15","O=1.15").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'4':.172,'7':.188,'1':.176}.get(k,.168)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,1.2),(1.2,5.8),(6,8.3),(8.5,11.6),(14.4,20),(20.4,24),(24.9,25.6),(25.8,29.5),(29.9,31.6),(32.2,33.9),(34.2,36),(36.2,38),(38.3,41.8))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=42.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx14.py').read()+"\n"+tail)
