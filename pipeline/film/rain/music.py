# THE DRIP IS THE METRONOME, in D, 120 beats a minute: one drip a second = the first and the third beat of every bar. When the plumber has been, the tune has no beat left and stops in the middle; it comes back with the watering can, with everybody.
IN.update(tub=58,trp=56,pic=72,acc=21,mbx=10,vcl=42,xyl=13,mar=12);[EV.setdefault(k,[]) for k in('tub','trp','pic','acc','mbx','vcl','xyl','mar')]
def mel(i,t0,q,seq,v,tr=0,leg=.9):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
q=.5
TH=((0,69,.5),(.5,71,.5),(1,74,.9),(2,78,.9),(3,76,.5),(3.5,74,.5),(4,79,1.4),(5.5,78,.5),(6,76,.9),(7,71,.9))            # goes up, looks out of the window, comes back
TA=((0,69,.5),(.5,71,.5),(1,74,.9),(2,81,.9),(3,78,.5),(3.5,76,.5),(4,74,.5),(4.5,76,.5),(5,73,.9),(6,74,1.8))             # the answer that ends at home
D_,Bm,G_,A7,Em=(38,(62,66,69)),(35,(62,66,71)),(43,(62,67,71)),(45,(61,64,67)),(40,(59,64,67))
def oom(t,ch,v=72,b='piz',c='piz',tr=0,bars=1):   # low on the drip, chord after it
    r,h=ch
    for k in range(2*bars):n(b,t+k*1.0,.35,(r if k%2==0 else r+(7 if r<42 else -5))+tr,v+10);n(c,t+k*1.0+.5,.2,[x+tr for x in h],v-10)
def dr(t,p,v=58):n('mar',t,.3,p,v);n('cele',t,.4,p,v-22)
# A the hook, 0-5.5
n('harp',.02,.4,(62,69),52);n('piz',.02,.3,(50,62),66)
for k,c in enumerate((D_,G_)):oom(.5+2*k,c,80)
oom(4.5,A7,60)
mel('cla',.5,q,TH,86);mel('piz',.5,q,TH,72,12);n('fag',4.5,.35,57,84);n('fag',5.0,.4,52,86)
for k,p in enumerate((74,81,79,83,85)):dr(.5+k,p)
# B January: a teacup that fills up, one note higher every second
for k,p in enumerate((69,71,74,76,78)):dr(5.5+k,p+12,72);n('glk',5.5+k,.5,p+12,44)
for k,c in enumerate((D_,Bm)):n('piz',5.5+2*k,.35,c[0]+12,66);n('piz',6.5+2*k,.2,c[1],54);n('slow',5.5+2*k,1.9,c[1],26)
n('piz',9.5,.3,45,62);mel('fag',7.0,q,((0,57,.5),(1,54,.5),(2,55,.5),(3,52,.8)),64)
# C the year: one instrument more in every month, one step higher
mel('cla',10.5,q,((0,69,.5),(.5,71,.5),(1,74,.9),(2,78,.9),(3,76,.5),(3.5,74,.4)),88);mel('flt',10.5,q,((0,81,.5),(.5,83,.5),(1,86,.9),(2,90,.9),(3,88,.5),(3.5,86,.4)),62);oom(10.5,D_,84);n('vcl',10.5,1.9,(50,57),60);dr(10.5,81);dr(11.5,86)
mel('cla',12.5,q,((0,81,1.2),(1.5,79,.5),(2,78,.9),(3,74,.4)),90,-2);mel('acc',12.5,q,((0,81,1.2),(1.5,79,.5),(2,78,.9)),60,-2);oom(12.5,G_,88,'tub','acc');n('vcl',12.5,1.5,(55,62),64);dr(12.5,83);dr(13.5,86)
n('trem',14.05,.42,(64,67,73),46);n('piz',14.42,.2,(81,69),90);[n('harp',14.42+k*.045,.4,p,54) for k,p in enumerate((62,66,69,74,78,81,86,90))]
for i,p,v in(('tub',(38,),100),('slow',(62,66,69,74),72),('horn',(57,62,66),76),('timp',(38,),84),('trp',(74,78),76),('glk',(86,),52)):n(i,14.80,.42,p,v)
mel('trp',15.0,.25,((0,69,.8),(1,71,.8),(2,74,1.4)),66);mel('xyl',15.0,.25,((0,81,.8),(1,83,.8),(2,86,1.4)),66);oom(15.0,A7,70,bars=1) if 0 else n('piz',15.5,.3,(45,57),80)
# D and I did mean to: a guilty bassoon; three sticky notes
for t,p in((15.98,57),(16.30,58),(16.62,60)):n('piz',t,.2,(p,p+12),76)
mel('fag',16.5,q,((0,54,.5),(.5,52,.5),(1,50,.5),(1.5,49,.5),(2,47,.7)),76);n('slow',16.4,1.2,(55,59,62),30)
# E a hundred and eighty: runs up with the number, stops on top
for k in range(15):n('piz',18.05+k*.117,.12,50+[0,2,4,7,9,12,14,16,19,21,24,26,28,31,33][k],58+3*k);n('xyl',18.05+k*.117,.12,62+[0,2,4,7,9,12,14,16,19,21,24,26,28,31,33][k],44+3*k)
n('trem',18.0,1.75,(62,67,71),44);n('cel',18.0,1.75,(43,50),50)
for i,p,v in(('timp',(45,),88),('horn',(61,64,69),76),('slow',(61,67,69,76),70),('tub',(33,),92),('glk',(88,),52),('trp',(76,),70)):n(i,19.80,.55,p,v)
n('fag',20.5,.35,57,76);n('fag',21.0,.35,54,78);n('fag',21.5,.5,50,84);n('tub',21.5,.4,38,78);dr(21.5,74,60)
# F the plan
for k,c in enumerate((Bm,G_,Em,A7)):t=22.5+k*1.0;n('piz',t,.3,c[0]+(12 if c[0]<44 else 0),64);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][0]+12),.25,.7,46);n('slow',t,1.0,c[1],30+3*k);n('cel',t,1.0,c[0]+(12 if c[0]<41 else 0),42);dr(t,(78,79,83,85)[k],46)
mel('cla',22.5,q,((0,71,.9),(1,74,.9),(2,78,.9),(3,79,.9),(4,76,.9),(5,79,.9),(6,81,1.4)),66)
n('trem',26.5,.55,(61,64,67,73),40)
# G fixed by lunch: a tidy little cadence ... and one drip that doesn't come
for i,p,v in(('slow',(62,66,69,74),62),('tub',(38,),80),('horn',(57,62,66),58),('glk',(86,),50)):n(i,27.12,.35,p,v)
mel('piz',27.12,.25,((0,69,.8),(1,71,.8),(2,74,.8),(3,78,.8)),82);mel('flt',27.12,.25,((0,81,.8),(1,83,.8),(2,86,.8),(3,90,.8)),66);n('piz',28.12,.3,(74,62,50),86)
# H quiet: a music box looks for the tune, with holes where the drips were
for t,p in((30.75,69),(31.25,71),(31.75,74),(33.0,78)):n('mbx',t,1.5,p+12,56)
n('slow',32.4,1.8,(50,57),16)
# I a new reminder: it gets going again
for k,c in enumerate((G_,A7)):t=34.75+k*1.0;n('slow',t,1.0,c[1],38+12*k);n('cel',t,1.0,c[0],46+12*k);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][0]+12),.25,.6,50+8*k);n('piz',t,.3,c[0],62+8*k)
mel('cla',34.75,.25,((0,67,.9),(1,71,.9),(2,74,.9),(3,79,.9),(4,76,.9),(5,79,.9),(6,81,1.0)),70);n('trem',36.4,.62,(61,64,67,73,76),58);n('timp',36.55,.45,(45,),70);[n('harp',36.62+k*.037,.4,p,50+4*k) for k,p in enumerate((57,61,64,67,69,73,76,79,81,85,88))]
# J IT RAINS: everybody, and the drips come down as a shower
T=37.04
for k,c in enumerate((D_,G_)):
    t=T+2*k;n('tub',t,.4,c[0],104);n('tub',t+1,.35,c[0]+(7 if c[0]<42 else -5),92);n('timp',t,.4,(38 if k==0 else 43,),92);n('bass',t,1.8,(c[0]-12 if c[0]>40 else c[0],),88);n('slow',t,1.95,[x+12 for x in c[1]]+list(c[1]),84);n('horn',t,1.9,c[1],84);n('cho',t,1.9,[x+0 for x in c[1]],66);n('cel',t,1.9,(c[0]+12,),80);[n('acc',t+j,.18,c[1],78) for j in(.5,1.5)]
mel('vln',T,q,TH,104,12);mel('flt',T,q,TH,84,12);mel('trp',T,q,TH[:6],80);mel('cla',T,q,TH,84)
r_=np.random.default_rng(8)
for k in range(30):n('glk',T+k*.0667,.25,int(r_.choice((86,88,90,93,95,98))),34);n('harp',T+k*.0667+.03,.2,int(r_.choice((74,76,78,81,83,86))),46)
# K two of them: on tiptoe, in two voices
for i in EV:pass
for k,c in enumerate((Em,A7)):oom(39.04+2*k if 0 else 39.5+k*1.5 if 0 else 39.04+k*2.0,c,74) if k==1 else None
mel('piz',40.04,q,((0,76,.4),(1,79,.4),(2,81,.4),(3,85,.4)),88);mel('xyl',40.04,q,((.5,64,.4),(1.5,67,.4),(2.5,69,.4),(3.5,73,.4)),70,12);dr(40.5,83,50);dr(41.5,85,50)
# L home
T=42.30
for k,(c,L) in enumerate(((D_,1.0),(A7,1.1))):t=T+k*1.0;n('piz',t,.35,c[0],84);n('piz',t+.5,.2,c[1],70);n('slow',t,L,c[1],52);n('cel',t,L,c[0]+(12 if c[0]<41 else 0),56);n('acc',t+.5,.18,c[1],62)
mel('cla',T,q,((0,69,.5),(.5,71,.5),(1,74,.9),(2,81,.9),(3,78,.5),(3.5,76,.4)),82);mel('flt',T,q,((0,81,.5),(.5,83,.5),(1,86,.9),(2,93,.9),(3,90,.5),(3.5,88,.4)),60)
for i,p,v in(('slow',(62,66,69,74,78),84),('cel',(38,50),88),('bass',(26,38),94),('timp',(38,),92),('cho',(62,66,69),72),('horn',(57,62,66),84),('trp',(69,74),78),('glk',(86,),58),('vln',(78,81,86),86),('tub',(38,),92)):n(i,44.30,1.4,p,v)
arp('harp',44.32,(50,57,62,66,69,74,78,81,86),.05,1.2,70);dr(45.45,86,56)
