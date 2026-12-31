s=open('/home/claude/jureglavas/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(9.72,9.84),(12.96,13.04),(22.50,22.64),(32.14,32.20)]").replace("mar=.9)","mar=.8,mbx=1.1,wbl=.8)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,2.4,2.8,4.4,9.7,9.9,13,17,18.9,22.4,22.6,29.8,30.5,30.75,32.1,32.3,35.1,37.8,40],[1.15,1.15,1.0,1.0,1.0,1.1,1.1,1.1,1.45,1.45,1.05,1.05,1.12,1.18,1.18,1.0,1.0,1.12,1.15]);"+h[b:]
tail=tail.replace("O=.15","O=.10").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'5':.176}.get(k,.168)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,2.8),(2.8,4.4),(4.4,9.8),(9.8,13),(13,15.5),(15.5,18.8),(18.8,22.5),(22.6,28.3),(28.3,30.7),(30.7,32.1),(32.1,35.1),(35.1,40.0))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=40.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+tail)
