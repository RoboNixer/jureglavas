s=open('/home/claude/mm/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(4.24,4.34),(8.04,8.09),(10.72,10.95),(11.74,11.93),(19.22,19.36),(28.48,28.6),(31.02,31.12),(38.86,39.0)]").replace("mar=.9)","mar=.75,acc=.42,tub=.75,pic=.42,mbx=.95,vcl=.8,xyl=.55,uke=.75,tbn=.6,mut=.5,sax=.4)")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]")
h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.2,4.4,6.1,6.3,13,13.2,17.6,17.7,19.2,19.4,22.8,23,28.3,29,31,31.1,33.5,33.8,36.4,36.6,39,40.4,41.1,41.2,43.2,43.5,46.9],[1.15,1.1,1.05,1.05,1.1,1.1,1.1,1.1,1.15,1.15,1.2,1.2,1.0,1.0,1.0,1.0,.70,.80,1.05,1.05,1.1,1.1,1.05,1.0,.80,.80,.78,.78]);"+h[b:]
tail=tail.replace("O=.15","O=.05").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.182,'5':.180,'cta':.190}.get(k,.172)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,4.2),(4.4,6.2),(6.3,9.9),(10,13),(13.2,17.6),(17.8,19.2),(19.4,22.8),(23,28.4),(28.6,31),(31.1,32),(32.1,36.5),(36.7,41),(41.3,46.2))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=46.4'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx19.py').read()+"\n"+tail)
