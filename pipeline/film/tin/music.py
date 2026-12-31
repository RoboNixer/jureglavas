# THE DIGGING SONG, in C minor. The tune goes DOWN one step of the ladder every time he digs (bassoon, tuba, pizzicato; the spade is the drum). It only climbs once somebody has written down where the tin is.
IN.update(tub=58,trp=56,trb=57,pic=72,acc=21,mbx=10,solo=40,vcl=42,org=19,gtr=24,cym=0);[EV.setdefault(k,[]) for k in('tub','trp','trb','pic','acc','mbx','solo','vcl','org','gtr')];IN.pop('cym')
def mel(i,t0,q,seq,v,tr=0,leg=.9):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
Cm,G7,Fm,Ab=(36,(60,63,67)),(43,(59,62,65)),(41,(60,65,68)),(44,(60,63,68));CC,GG,FF,Am,DD=(36,(60,64,67)),(43,(59,62,67)),(41,(60,65,69)),(45,(60,64,69)),(38,(60,65,69))
DIG=((0,72,.5),(.5,71,.5),(1,72,.5),(1.5,67,.5),(2,68,.5),(2.5,67,.5),(3,63,.9),(4,65,.5),(4.5,63,.5),(5,62,.5),(5.5,59,.5),(6,60,1.4))
def oom(t,q,ch,tr=0,v=72,beats=2,b='piz',c='piz'):
    r,h=ch
    for k in range(beats):n(b,t+k*q,q*.5,(r+tr if k%2==0 else r+tr+(7 if r<43 else -5)),v+10);n(c,t+(k+.5)*q,q*.3,[x+tr for x in h],v-14)
# A everybody blamed the mole: tiptoe; then the spade starts
q=.40
n('fag',.02,.25,48,92);n('piz',.02,.25,(36,48),92);mel('fag',.02,q,((0,60,.45),(.5,59,.45),(1,60,.45),(1.5,55,.45),(2,56,.45),(2.5,55,.45),(3,51,.9)),92);[n('piz',.02+k*q,.12,(48,43,48,43)[k],70) for k in range(4)]
n('trem',1.12,.55,(59,62,65),40);n('harp',1.15,.6,48,50);[n('harp',1.15+k*.06,.5,p,54) for k,p in enumerate((48,51,55,60,63,67,72,75))]
for k,c in enumerate((Cm,G7,Cm,Fm)):oom(1.70+k*2*.34,.34,c,0,84,2,'tub','acc')
mel('cla',1.70,.34,DIG[:7],88);mel('fag',1.70,.34,DIG[:7],76,-12);n('slow',3.0,1.3,(60,63,67),40);n('timp',1.70,.5,36,88);n('fag',3.06,.3,55,80);mel('cele',3.45,.34,((0,79,.5),(.5,84,1.4)),64)
# B 2016: sunny, C major, a guitar and a clarinet; so sure of themselves
q=.42
for k,c in enumerate((CC,FF,GG,CC,Am,FF)):
    t=4.52+k*2*q;n('cel',t,2*q,c[0]+12,42);[n('gtr',t+j*q/2,.6,(c[0]+12,)+c[1] if j==0 else c[1][j%3]+0,62 if j==0 else 50) for j in range(4)]
mel('cla',4.52,q,((0,67,.5),(.5,72,1),(1.5,74,.5),(2,76,1.5),(3.5,77,.5),(4,74,1),(5,71,1),(6,72,1.8),(8,76,.5),(8.5,79,1),(9.5,76,.5),(10,72,1.4)),70)
mel('cele',7.34,q,((0,84,.4),(1.75,88,.4)),60);n('timp',9.42,.5,43,86);n('piz',9.42,.3,(43,55,67),96);n('trp',9.45,.3,(67,72,76),58)
for k,c in enumerate((GG,CC)):oom(9.80+k*2*.36,.36,c,0,60)
mel('cla',9.80,.36,((0,79,.5),(.5,77,.5),(1,76,.5),(1.5,74,.5),(2,72,1)),62)
for k,c in enumerate((FF,GG)):t=11.45+k*.95;n('slow',t,.95,c[1],46);n('cel',t,.95,c[0]+12,48);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][0]+12),.22,.7,52)
mel('flt',11.45,.24,((0,81,1),(1,79,1),(2,77,1),(3,76,1),(4,74,1),(5,76,1),(6,77,1.6)),64)
# C ten years later: three holes, three thumps
for t,p in zip((14.02,14.32,14.62),(48,47,46)):n('tub',t,.2,p-12,112);n('timp',t,.3,43,96);n('fag',t,.18,p,96);n('trb',t,.18,p+7,76)
# D the finds: the tune one step lower each time
q=.33
for k,c in enumerate((Cm,Cm)):oom(15.04+k*2*q,q,c,0,86,2,'tub','acc')
mel('cla',15.04,q,DIG[:4],90);mel('fag',15.04,q,DIG[:4],84,-12)
[n('pic',16.52+k*.045,.06,p,84) for k,p in enumerate((72,74,76,77,79,81,83,84,86,88,89,91,93,95,96))];n('trem',16.52,.85,(70,73,76),66);n('timp',16.52,.5,41,100);n('trp',16.60,.5,(70,73,77),70)
# E Gerald: a very small funeral
n('org',18.22,.50,(48,55,60,63),58);n('org',18.72,.50,(43,55,59,62),56);n('org',19.20,.42,(48,55,60,64),58);n('bell',18.20,1.0,60,46)
q=.34
[n('piz',19.62+k*q,.12,(43,38,43,38)[k],70) for k in range(4)];mel('fag',19.62,q,((0,55,.5),(.5,54,.5),(1,55,.5),(1.5,50,.5),(2,51,.5),(2.5,50,.5),(3,46,.9)),86);mel('mbx',19.62,q,((0,79,.5),(1,78,.5),(2,75,.5),(3,70,.9)),46)
# F October: one last climb
for k in range(8):n('tub',21.16+k*.14,.1,36+(k%2)*7,70+5*k);n('trem',21.16+k*.14,.14,[p+k//2 for p in (60,63,67)],44+6*k);n('timp',21.16+k*.14,.1,36,50+6*k);n('cla',21.16+k*.14,.12,72+k,60+4*k)
for i,p,v in(('trp',(67,72,76),96),('trb',(55,60,64),92),('horn',(60,64,67),92),('tub',(36,),110),('slow',(60,64,67,72),84),('vln',(84,88),88),('timp',(36,),104)):n(i,22.30,.9,p,v)
arp('harp',22.32,(60,64,67,72,76,79,84,88,91),.05,.9,70);mel('cele',23.44,.30,((0,79,1),(1,84,1),(2,88,1),(3,91,2)),68);n('slow',23.4,1.65,(60,64,67),40);n('cel',23.4,1.65,48,42);[n('harp',24.36+k*.05,.6,p,60) for k,p in enumerate((67,72,76,79,84,88,91,96))];n('glk',24.80,.4,96,60)
# ... silence; then the bassoon that has understood
n('fag',26.62,.22,55,88);n('fag',26.88,.22,54,86);n('fag',27.14,.7,48,92);n('piz',27.14,.4,(36,48),84)
# G write it down: C major, and now the tune climbs
q=.40;UP=((0,67,.5),(.5,69,.5),(1,71,.5),(1.5,72,.5),(2,74,1),(3,76,1),(4,77,.5),(4.5,79,.5),(5,81,1),(6,79,1.8),(8,76,.5),(8.5,77,.5),(9,79,1),(10,84,1.8))
n('timp',28.30,.4,36,84);n('piz',28.30,.3,(36,48,60),90)
for k,c in enumerate((CC,GG,Am,FF,CC,GG,FF)):t=28.42+k*2*q;n('piz',t,.3,c[0]+12,64);[n('gtr',t+j*q/2,.6,c[1][(0,1,2,1)[j]],52) for j in range(4)];n('slow',t,2*q,c[1],34);n('cel',t,2*q,c[0]+12,42)
mel('cla',28.42,q,UP,68);mel('cele',30.88,.2,((0,84,1),(1,88,1)),60);mel('cele',32.90,.14,((0,84,1),(1,88,1),(2,91,2)),62)
n('slow',34.2,1.1,(59,62,65,67),44);n('trem',34.5,.8,(71,74),36)
# H ping! one hole
[n('harp',35.34+k*.04,.5,p,66) for k,p in enumerate((55,60,64,67,72,76,79,84,88,91))];n('slow',35.34,.75,(60,64,67),56);n('cel',35.34,.75,48,62)
n('tub',36.02,.18,36,104);n('timp',36.02,.4,36,88);n('piz',36.02,.2,(48,60,64,67),94)
for i,p,v in(('trp',(67,72,76),88),('horn',(60,64),82),('tub',(36,),104),('timp',(36,),94),('vln',(79,84),84),('slow',(60,64,67,72),70)):n(i,36.74,.45,p,v)
# I his letter: solo violin, quite serious
for t,c in((37.30,FF),(38.25,CC),(39.15,GG)):n('slow',t,.95,c[1],46);n('cel',t,.95,c[0]+12,50);arp('harp',t,(c[1][0],c[1][1],c[1][2]),.28,.8,42)
mel('solo',37.60,.42,((0,72,1),(1,76,.5),(1.5,77,.5),(2,79,1.6),(3.6,76,.5),(4.1,74,.8),(4.9,71,.9)),72)
# J the lawn is green, the mole is home: everybody, upwards
q=.37;T=40.10
for k,c in enumerate((CC,GG,Am,FF,CC,GG)):
    t=T+k*2*q;r,h=c;n('tub',t,.24,r,100);n('bass',t,.28,r,100);n('timp',t,.4,36 if k%2==0 else 43,84);n('cel',t,2*q,(r+12,),84);n('slow',t,2*q,[x+12 for x in h],72);n('horn',t,2*q,h,72)
    for j in(.5,1.5):n('acc',t+j*q,.12,h,78);n('piz',t+j*q,.12,h,80)
    n('tub',t+q,.24,r+(7 if r<43 else -5),86)
for i,v,tr in(('vln',98,12),('trp',76,0),('flt',80,12),('glk',46,12),('cla',80,0)):mel(i,T,q,UP[:-2]+((9,81,.5),(9.5,83,.5),(10,81,1),(11,83,.9)),v,tr)
n('fag',43.12,.14,48,94);n('piz',43.12,.12,(36,48),92)
F0=T+12*q
for i,p,v in(('slow',(67,72,76,79),82),('cel',(36,48),90),('cho',(67,72,76),72),('bass',(36,),98),('timp',(36,),92),('horn',(60,64,67),84),('vln',(84,88),88),('trp',(67,72,76),78),('tub',(36,),100),('glk',(96,),52)):n(i,F0,.75,p,v)
arp('harp',F0,(48,55,60,64,67,72,76,79,84,88,91,96),.03,.8,76)
