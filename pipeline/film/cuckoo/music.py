# THE FOURTH CUCKOO, a waltz in C. The tune is built on his own two notes (G, E). One beat = one swing of the pendulum (.38 s). It stops where he stopped.
IN.update(acc=21,trp=56,solo=40);[EV.setdefault(k,[]) for k in('acc','trp','solo')]
q=.38;BAR=3*q
C1,F1,G7,Am,Dm,E7,Em=(48,(60,64,67)),(41,(60,65,69)),(43,(59,62,65)),(45,(60,64,69)),(50,(57,62,65)),(40,(56,62,64)),(40,(59,64,67))
def mel(i,t0,seq,v,tr=0,b=q):
    for o,p,d in seq:n(i,t0+o*b,d*b*.94,p+tr,v)
def oom(t,ch,v=72,b=q,acc=0):
    r,c=ch;n('piz',t,.24,(r,),v+10)
    for k in(1,2):n('piz',t+k*b,.14,c,v-14)
    if acc:n('acc',t+b,.15,c,acc);n('acc',t+2*b,.15,c,acc)
# A cuckoo, cuckoo, cuck...  the band falls over with him
for k,t in enumerate((.02,.40)):n('piz',t,.16,((48,60),(43,59))[k],92);n('piz',t+.19,.12,(64,67,72),70);n('acc',t,.30,(60,64,67),74)
n('piz',.78,.12,(48,60),90)
for k,p in enumerate((59,57,54,49)):n('fag',.98+k*.085,.09,p,84-4*k)
# B he hangs there: two notes, two notes... and a third time only one
T=1.52
for k,c in enumerate((C1,C1,G7)):oom(T+k*BAR,c,62)
mel('cla',T,((0,79,.9),(1,76,1.4),(3,79,.9),(4,76,1.4),(6,79,2.4)),70);n('fag',4.86,.16,55,84);n('fag',5.05,.16,52,82);n('fag',5.24,.42,48,94);n('piz',5.24,.3,(48,55),82)
oom(5.92,Am,66);oom(5.92+BAR,Dm,58,q*1.12);mel('cla',5.92,((0,72,.5),(.5,76,.5),(1,81,1),(2,76,.8),(3.1,77,1),(4.4,74,1.3)),66)
for k,p in enumerate((57,53,50)):n('fag',7.52+k*.26,.24,p,72-6*k)
# C my job: the waltz as it should be
T=8.50
for k,c in enumerate((C1,F1)):oom(T+k*BAR,c,78,acc=62);n('slow',T+k*BAR,BAR,c[1],44);n('cel',T+k*BAR,BAR,c[0],58)
W1=((0,79,1),(1,76,1),(2,79,.5),(2.5,81,.5),(3,84,1),(4,81,.5),(4.5,79,.5),(5,77,1),(6,79,.5),(6.5,81,.5),(7,79,.5),(7.5,77,.5),(8,74,1))
mel('flt',T,W1,74,0);mel('vln',T,W1,62,0);oom(T+2*BAR,G7,76,acc=58);n('glk',T,.6,91,50)
n('trem',11.80,1.35,(65,71,74),44);n('cel',11.80,1.35,43,48)
for k in range(5):n('piz',11.95+k*.19,.10,(67,71,74,77,79)[k],54+5*k)
n('fag',13.98,.16,57,90);n('fag',14.14,.14,56,86)
# D October, November, December: on tiptoe, one instrument more each month
T=14.42
for k,c in enumerate((Am,Dm,E7,Am,E7)):oom(T+k*BAR,c,72)
W2=((0,81,1),(1,76,1),(2,81,.5),(2.5,83,.5),(3,84,.5),(3.5,83,.5),(4,81,1),(5,77,1),(6,80,.5),(6.5,83,.5),(7,86,1),(8,83,1),(9,84,.5),(9.5,83,.5),(10,81,1),(11,76,1),(12,80,1),(13,83,1),(14,80,1))
mel('cla',T,W2,76,-12);mel('obo',T+2*BAR,[(o-6,p,d) for o,p,d in W2 if o>=6],64);mel('cele',T+3*BAR,[(o-9,p,d) for o,p,d in W2 if o>=9],70,12);n('slow',T+3*BAR,2*BAR,(57,60,64),36);n('glk',18.92,.8,93,58)
# E Gran: piano, hardly anything
for t,b,c in((20.38,45,(60,64,69)),(21.52,41,(60,65,69)),(22.66,43,(59,62,67))):n('pno',t,1.3,b,44);[n('pno',t+.38*(j+1),.9,p,36) for j,p in enumerate(c[:2])]
n('slow',20.38,3.5,(57,60,64),22);mel('pno',20.38,((0,76,1.6),(3,77,1.6),(6,74,2.0)),50)
# F somebody has a plan
T=25.86
for k,c in enumerate((F1,G7,C1)):n('piz',T+k*BAR,.3,c[0]+12,66);arp('harp',T+k*BAR,(c[1][0],c[1][1],c[1][2],c[1][0]+12,c[1][2],c[1][1]),.19,.7,52);n('slow',T+k*BAR,BAR,c[1],34);n('cel',T+k*BAR,BAR,c[0],46)
mel('cla',T,((0,77,1),(1,81,1),(2,84,1),(3,83,.5),(3.5,81,.5),(4,79,2),(6,79,1),(7,76,2)),70);mel('cele',T+2*BAR,((0,79,1),(1,76,2)),56,12)
# G two Sundays
n('cel',29.90,1.5,(45,52),58);n('fag',30.05,.5,57,70);n('fag',30.62,.75,52,72)
T=32.14
for k in range(9):t=T+k*.19;n('piz',t,.14,(55,59,62,65,67,71,74,77,79)[k],74+4*k);n('timp',t,.12,43,46+6*k)
for t,c,v in((T,(59,62,65),58),(T+.76,(62,65,71),72),(T+1.33,(65,71,74),86)):n('slow',t,.62,c,v);n('vln',t,.62,[x+12 for x in c],v);n('cel',t,.62,(43,55),v+8);n('horn',t,.6,c[:2],v)
n('trem',T+.76,1.05,(71,74,77),62)
# H NUMBER FOUR, with everybody
T=34.24;b=.36;BR=3*b
W3=((0,91,.9),(1,88,1.9),(3,91,.9),(4,88,1),(5,91,.5),(5.5,93,.5),(6,96,.9),(7,93,.5),(7.5,91,.5),(8,89,.9),(9,91,.5),(9.5,89,.5),(10,86,.9),(11,83,.9))
for k,c in enumerate((C1,C1,F1,G7)):
    t=T+k*BR;r,h=c;n('bass',t,.34,r,112);n('cel',t,BR,(r,r+12),100);n('timp',t,.5,48 if k!=3 else 43,104-6*k);n('horn',t,BR,h,88);n('slow',t,BR,[x+12 for x in h],92);n('cho',t,BR,[x+12 for x in h],84)
    for j in(1,2):n('acc',t+j*b,.17,[x+12 for x in h],94);n('piz',t+j*b,.14,h,80);n('horn',t+j*b,.14,h,84)
for i,v,tr in(('vln',112,0),('flt',88,12),('trp',94,-12),('glk',62,0)):mel(i,T,W3,v,tr,b)
arp('harp',T,(48,55,60,64,67,72,76,79,84,88,91,96),.045,.9,86)
# I home: the same waltz, small, with a clock that goes
T=38.56
for k,c in enumerate((C1,G7)):oom(T+k*BAR,c,66,acc=46);n('slow',T+k*BAR,BAR,c[1],40);n('cel',T+k*BAR,BAR,c[0],50)
mel('solo',T,((0,79,1),(1,76,1),(2,79,.5),(2.5,81,.5),(3,79,.5),(3.5,77,.5),(4,74,1),(5,71,1)),74);mel('cla',T,((0,67,3),(3,65,3)),48)
F0=T+2*BAR;n('piz',F0,.5,(48,60,64,67),86);n('slow',F0,1.0,(60,64,67,72),58);n('cel',F0,1.0,(48,55),66);n('solo',F0,1.0,72,72);n('glk',F0,.9,(84,88),56);arp('harp',F0,(60,64,67,72,76,79,84),.05,.9,64)
