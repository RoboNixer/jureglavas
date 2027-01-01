R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(3.18,3.30),(4.84,4.95),(25.36,25.46),(29.05,29.25),(33.30,33.38),(46.20,46.34)]").replace("mar=.9)","mar=.9,acc=.42,tub=.7,pic=.36,mbx=.85,vcl=.95,uke=.8,ocr=.5,mut=.5,vib=.95,sax=1,tbl=.55,xyl=.55,nyl=1.15,tbn=.5)").replace("bass=.6","bass=1.5")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,3,3.3,4.9,8,11.6,17.4,21.3,21.5,24,24.2,25.3,25.6,29,30.9,33.3,33.5,38.3,39,39.9,40,42.9,43.1,46.2,46.4,48,48.1,49.7,49.8,52.4],[1.15,1.15,1.0,1.05,1.1,1.1,1.15,1.1,1.2,1.2,1.1,1.1,1.35,1.3,1.1,1.05,1.2,1.25,1.1,1.1,.78,.78,1.15,1.15,1.3,1.3,1.05,1.05,.85,.9]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.182,'5':.184,'8':.182,'cta':.188}.get(k,.176)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,2.9),(3.5,4.6),(5,7.7),(8,11.4),(11.8,17.3),(17.6,21.3),(21.5,25.2),(25.6,29),(29.4,32.8),(33.6,38.3),(38.6,39.8),(40,42.8),(43.2,45.9),(46.5,47.6),(48.1,51),(51,52))})\n"+tail[tail.index("\nM_=mu"):]
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=52.4'))\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
