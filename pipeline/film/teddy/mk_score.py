R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(4.15,4.22),(9.22,9.28),(14.38,14.42),(16.74,16.80),(25.10,25.55),(30.02,30.12),(38.70,38.80)]").replace("mar=.9)","mar=.9,acc=.42,tub=.7,pic=.36,mbx=.95,vcl=.95,uke=.55,obo=.9,std=1.0,ocr=.5,mut=.5,vib=.95,sax=1,xyl=.55,nyl=1.15,tbn=.5,con=1.5,whi=.42,fid=.5)").replace("obo=.5,","").replace("bass=.6","bass=1.5")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,4.1,4.3,9.2,9.3,10.8,12.4,14.4,16.7,16.9,18.9,21.5,23.7,25.4,25.6,30,30.3,31,32.4,34.4,34.5,36,36.1,38,38.8,40,40.2,42,45.6],[1.05,1.05,.9,.9,1.05,1.05,1.0,1.0,1.05,.85,.85,.95,.9,.9,.9,.95,1.0,1.15,1.15,1.1,.95,.95,1.15,1.1,1.1,1.1,1.05,1.1,1.15]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.182,'5':.184,'5b':.186,'8':.182,'cta':.188}.get(k,.177)")
C=[0,4.2,9.27,10.85,12.42,13.35,14.4,16.75,18.9,21.55,23.7,25.45,30.1,30.95,32.5,34.42,36.05,38.72,40.05,45.6]
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in "+repr(list(zip(C,C[1:])))+"})\n"+tail[tail.index("\nM_=mu"):]
pre="exec(open('keys.py').read());T_K=[25.75+.16*i for i in range(len(KT))];T_C1=T_K[-1]+.35;T_C2=T_C1+.75;T_M3=8.35;T_W2=31.75\n"
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.6'))\n"+pre+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
