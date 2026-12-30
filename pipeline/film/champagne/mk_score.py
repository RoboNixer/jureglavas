R='/home/claude/jureglavas/pipeline/film/drawer/score.py'
s=open(R).read()
G=s[s.index("G=dict(piz="):s.index("# I Gran's")] if 0 else ''
i=s.index("G=dict(piz=");j=s.index("slide(.0,.42,.20)");k=s.index("fx+=.10*verb(fx,.9,5000,5)")
helpers=s[i:j];tail=s[k:]
helpers=helpers.replace("CUTS=[(17.78,18.4),(29.32,29.42)]","CUTS=[(8.74,8.96),(10.76,10.98),(12.78,13.0),(15.05,15.28),(24.22,28.3),(36.60,37.27)]")
helpers=helpers.replace('mar=.9)','mar=.8,vc=1.25,clv=.5)').replace('trp=.45','trp=.34')
a=helpers.index("au=np.interp(");b=helpers.index("mu*=au[:,None]")
helpers=helpers[:a]+"au=np.interp(np.arange(N)/sr,[0,5,7,7.3,15.4,16,20,20.2,24.1,28.4,34.5,34.7,36.6,37.1,38.1,38.35,41.6,41.9,45.6],[1.1,1.0,1.0,.70,.66,.95,.95,1.1,1.1,1.0,1.0,1.1,1.2,1.35,1.3,.92,.85,1.0,1.1]);"+helpers[b:]
tail=tail.replace("{'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162)","{'1':.168,'4':.172,'6':.176}.get(k,.165)")
tail=tail[:tail.index("print({k:r(*k)")]+"print({k:r(*k) for k in((0,5.7),(5.8,16),(16,20),(20.1,24.2),(24.3,28.3),(28.4,34.5),(34.6,36.6),(37.1,38.2),(38.2,41.7),(41.9,45.5))})\n"+tail[tail.index("\nM_=mu"):]
music=open('music.py').read();fx=open('fx.py').read()
open('score.py','w').write("exec(open('score_chess.py').read().split(\"# GRANDAD'S CHESS\")[0].replace('END=36.0','END=45.6'))\n"+music+"\n"+helpers+"\n"+fx+"\n"+tail)
