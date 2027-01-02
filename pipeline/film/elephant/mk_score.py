R='/home/claude/mm'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(2.57,2.62),(16.42,16.55),(34.38,34.48),(38.52,38.72)]").replace("mar=.9)","mar=.9,acc=.42,whi=.62,brs=.35,tub=.7,pic=.36,mbx=.85,vcl=.95,uke=.8,ocr=.5,mut=.5,vib=.95,sax=1,tbl=.55,xyl=.55,nyl=1.15,tbn=.5)").replace("bass=.6","bass=1.5")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,2.5,2.7,5.2,5.4,9.1,11.4,16.4,16.6,20.8,21,23.2,25,29.6,30.7,32.5,32.6,34.3,34.5,36.3,38.6,40.6,40.8,43.2],[1.1,1.15,1.05,.95,1.05,1.15,.82,.80,.72,.72,.55,.5,.9,1.1,1.2,1.15,1.3,1.3,1.25,1.2,1.1,1.05,1.2,1.25]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.184,'5':.180,'7':.184,'8':.190,'8b':.186,'cta':.188}.get(k,.176)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,2.5),(2.7,4),(4.2,5.2),(5.4,7),(7.3,9),(9.2,11.4),(11.6,16.3),(16.6,20.5),(21,22.5),(23.4,25),(25.1,29.5),(30.8,32.5),(32.6,34.3),(34.5,36.2),(36.5,38.5),(38.9,41.7))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=43.2'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
