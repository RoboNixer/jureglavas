R='/home/claude/jureglavas'
s=open(R+'/pipeline/film/drawer/score.py').read();i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
h=s[i:j];tail=s[k:]
h=h.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(2.44,2.50),(4.30,4.40),(8.98,9.05)]").replace("mar=.9)","mar=.9,acc=.42,tub=.8,pic=.36,mbx=.95,vcl=.95,uke=.6,vib=1.0,xyl=.55,nyl=1.3,con=1.3,whi=.40,fid=.6,bjo=.5)").replace("bass=.6","bass=1.6")
a=h.index("au=np.interp(");b=h.index("mu*=au[:,None]");h=h[:a]+"au=np.interp(np.arange(N)/sr,[0,2.4,2.5,4.3,4.5,8.9,9.1,10,11,11.1,13,16,17],[1.0,1.0,1.0,1.15,.9,.9,1.0,1.0,1.1,1.25,1.1,1.1,1.1]);"+h[b:]
tail=tail.replace("O=.15","O=.0").replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)",".186")
C=[0,2.4,4.4,9.05,10.05,11.05,13,17]
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:float(r(*k)) for k in "+repr(list(zip(C,C[1:])))+"})\n"+tail[tail.index("\nM_=mu"):]
pre="exec(open('keys.py').read());T_K=[5.25+.105*i for i in range(len(KT))];T_C1=T_K[-1]+.22;T_C2=T_C1+.95;T_PING=10.06;T_GRAB=10.58;T_SAT=11.05\n"
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=17.0'))\n"+pre+open('music.py').read()+"\n"+h+"\n"+open('fx.py').read()+"\n"+tail)
