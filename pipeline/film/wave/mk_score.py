R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(3.44,3.52),(5.02,5.10),(10.56,10.66),(15.95,16.02),(33.93,33.97),(36.68,36.77)]").replace("mar=.9)","mar=.9,acc=.42,tub=.7,pic=.36,mbx=.95,vcl=.95,uke=.8,ocr=.5,mut=.5,vib=.95,sax=1,tbl=.55,xyl=.55,nyl=1.0,tbn=.5,con=1.5,whi=.42,fid=.5)").replace("bass=.6","bass=1.5")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,3.4,3.6,5,5.1,7.8,10.5,10.7,13.3,13.5,15.9,16.1,19.3,20.9,24.3,24.5,26,26.3,31,31.1,32.3,32.4,33.9,34,35,35.2,36.7,36.8,38.6,38.8,43],[1.0,1.0,.92,.92,1.1,1.1,1.1,1.2,1.2,.95,.95,.85,.95,1.2,1.25,1.3,1.3,1.1,1.1,1.1,1.2,.80,.80,1.3,1.3,1.1,1.1,1.1,1.05,1.05,.95]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.182,'5':.184,'8':.184,'cta':.188}.get(k,.176)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,3.4),(3.5,5),(5.1,7.7),(7.9,10.5),(10.7,13.3),(13.5,15.9),(16,19.3),(19.5,20.8),(21,24.3),(24.5,26),(26.3,31),(31.1,32.3),(32.4,33.9),(34,35),(35.2,36.7),(36.8,38.6),(38.8,43.2))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=43.4'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
