R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(4.80,4.90),(8.86,8.95),(20.60,20.78),(28.10,28.30),(40.15,40.26),(48.2,48.45)]").replace("mar=.9)","mar=.9,acc=.42,tub=.7,pic=.36,mbx=.85,vcl=.95,uke=.8,ocr=.5,mut=.5,vib=.95,sax=1,tbl=.55,xyl=.55,nyl=1.0,tbn=.5,con=1.6,whi=.42,fid=.5)").replace("bass=.6","bass=1.5")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.7,5,8.5,8.9,10.3,10.5,13.5,13.7,16.8,17,20.6,20.8,28,28.3,33.1,33.3,34.5,34.6,36.8,37,42.6,42.7,44.4,44.5,48.2,48.5,51],[1.15,1.15,1.05,1.05,.9,.9,1.15,1.15,1.0,1.0,1.15,1.15,1.3,1.3,1.1,1.2,1.1,1.1,1.1,1.1,1.15,1.15,1.2,1.2,1.05,1.05,.9,.95]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.182,'5':.184,'8':.184,'cta':.188}.get(k,.176)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,4.5),(4.9,8.6),(9,10.3),(10.5,13.5),(13.8,16.7),(17,20.5),(20.8,28),(28.3,33),(33.3,34.4),(34.6,36.8),(37,40),(40.3,44.3),(44.5,48.2),(48.3,50.8))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=51.0'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
