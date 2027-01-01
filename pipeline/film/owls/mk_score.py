R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(2.06,2.20),(4.14,4.28),(17.24,17.38),(23.5,24.16),(37.10,37.40)]").replace("mar=.9)","mar=.9,acc=.42,tub=.75,pic=.36,mbx=.85,vcl=.95,uke=.8,vib=.95,xyl=.55,nyl=1.15,tbn=.5,oca=.5,whi=.5,bcl=1)").replace("bass=.6","bass=1.3")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,2,2.2,4.1,4.3,12,15.5,17.2,17.4,20,20.2,23.5,24.2,27.5,27.6,32.9,33,34.2,34.25,37.1,37.4,39.6,39.7,41.4,41.6,45.4],[1.15,1.15,1.1,1.1,1.05,1.1,1.1,1.15,1.05,1.05,1.2,1.2,1.5,1.5,1.25,1.3,1.1,1.1,.66,.66,1.05,1.1,1.15,1.1,1.2,1.25]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.184,'5':.184,'cta':.188}.get(k,.178)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,1.9),(2.2,3.9),(4.3,7),(7.1,9.1),(9.7,11.8),(12.2,15.5),(15.6,17),(17.4,19.8),(20.2,23.4),(24.2,26.8),(27.6,32.6),(33,34),(34.3,37),(37.3,39.2),(39.7,41.2),(41.5,43.5),(43.6,45))})\n"+tail[tail.index("\nM_=mu"):]
tail=tail.replace('duck=1-.76*','duck=1-.81*');tail=tail.replace('mu*.68','mu*.64')
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.4'))\nimport json\n"+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
