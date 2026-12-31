# THE PUMPKIN POLKA, in G. The tune grows with the pumpkin: a piccolo and a glockenspiel for the marble, clarinet and tuba for the wheelbarrow, the whole brass band for the greenhouse.
# Three notes say NEXT WEEK-END and always fall down; at the door they go up for the first time.
IN.update(tub=58,trp=56,trb=57,pic=72,acc=21,mbx=10,solo=40,vcl=42,cym=0);[EV.setdefault(k,[]) for k in('tub','trp','trb','pic','acc','mbx','solo','vcl')];IN.pop('cym')
TH=((0,67,.5),(.5,71,.5),(1,74,1),(2,76,.5),(2.5,74,.5),(3,71,1),(4,72,.5),(4.5,71,.5),(5,69,.5),(5.5,72,.5),(6,71,1),(7,67,.9))
def mel(i,t0,q,seq,v,tr=0,leg=.92):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
Gc,D7,Em,Cc,Am=(43,(59,62,67)),(38,(60,62,66)),(40,(59,64,67)),(36,(60,64,67)),(45,(60,64,69))
def oom(t,q,ch,tr=0,v=72,beats=2,b='piz',c='piz'):
    r,h=ch
    for k in range(beats):n(b,t+k*q,q*.55,(r+tr if k%2==0 else r+tr+(7 if r<43 else -5)),v+10);n(c,t+(k+.5)*q,q*.32,[x+tr for x in h],v-12)
def nw(t,ins,tr=0,v=84,up=False):   # next - week - end
    for o,p,d in ((0,71,.16),(.19,69,.16),(.38,62,.42)) if not up else ((0,71,.22),(.24,74,.22),(.50,79,.9)):
        for i,k in ins:n(i,t+o,d,p+tr+k,v)
# A dusk, two windows, a door
n('slow',0,3.4,(55,59,62,67),46);n('cel',0,3.4,(43,50),52);arp('harp',.02,(55,59,62,67,71,74,79,83,86),.055,1.4,70);n('glk',.18,.8,86,62);n('cele',.18,.8,74,70);n('glk',.52,.8,91,62);n('cele',.52,.8,79,70)
mel('cla',.62,.40,TH[:6],72);mel('cele',.62,.40,TH[:6],54,12);n('horn',1.3,1.8,(59,62),40)
arp('harp',2.40,(62,66,69,74,78,81,86),.05,.9,58);n('slow',2.42,1.2,(60,62,66,69),46);n('fag',3.46,.13,54,88);n('fag',3.62,.22,50,86);n('piz',3.62,.2,(50,62),84)
# B a marble: as small as an orchestra can get
q=.33
for k,c in enumerate((Gc,Gc,D7,Gc)):oom(4.02+k*2*q,q,c,12,50)
mel('pic',4.02,q,TH,66,12,.6);mel('glk',4.02,q,TH,44,12,.6)
n('trem',6.72,.8,(66,69,72),30);oom(6.72,q,D7,0,54);n('piz',7.60,.12,(62,74),80);nw(8.22,(('piz',0),('piz',-12),('fag',-12)),0,82)
# C a wheelbarrow: clarinet, tuba, one step higher
q=.30
for k,c in enumerate((Gc,Gc)):oom(9.18+k*2*q,q,c,2,82,2,'tub','acc')
mel('cla',9.18,q,TH[:6],88,2);mel('acc',9.18,q,TH[:6],62,2)
n('timp',10.36,.5,45,100);[n('trb',10.36+k*.075,.07,p,92-5*k) for k,p in enumerate((57,55,53,50,47,45))];n('tub',10.42,.5,33,108);n('piz',10.80,.2,(45,57),80)
nw(11.30,(('piz',2),('fag',-10),('cla',2)),0,86)
# D the greenhouse: the whole village band
q=.30
for k,c in enumerate((Gc,Gc)):oom(12.02+k*2*q,q,c,5,90,2,'tub','acc');n('cel',12.02+k*2*q,.5,48,80)
mel('trp',12.02,q,TH[:5],92,5);mel('cla',12.02,q,TH[:5],84,17)
for k in range(9):n('vln',13.15+k*.055,.07,(67,69,71,72,74,76,77,79,81)[k],84+3*k);n('cla',13.15+k*.055,.07,(67,69,71,72,74,76,77,79,81)[k],80)
for i,p,v in(('trp',(72,76,79),100),('trb',(60,64,67),98),('horn',(60,64,67),96),('tub',(36,),112),('vln',(84,88),92),('slow',(60,64,67,72),80),('timp',(36,),108)):n(i,13.70,.62,p,v)
n('trp',14.40,.12,79,80);n('trp',14.62,.26,84,86);n('tub',14.62,.3,36,96);n('piz',14.62,.2,(48,60,72),84)
nw(15.16,(('trp',5),('trb',-7),('cla',5),('fag',-7)),0,84);nw(16.30,(('cla',2),('fag',-10),('piz',2)),0,72);n('fag',16.95,.5,50,64)
# E he stopped sending photos: one piano
for t,p,v in((19.30,55,40),(19.95,62,36),(20.6,59,36)):n('pno',t,2.2,p,v)
n('slow',21.9,3.2,(55,59,62),26);n('vcl',22.2,2.6,(43,),46)
mel('pno',22.16,.62,((0,67,1),(1,71,1),(2.4,74,1.6)),52);n('pno',23.62,1.6,(48,55,64),40);n('pno',23.68,1.6,76,50);n('pno',24.35,1.2,74,44);n('slow',23.6,1.6,(60,64,67),32)
# F Sunday night: too late again
n('cel',25.2,2.8,(40,47),46);n('trem',25.2,1.0,(59,64,67),30);mel('cla',25.30,.36,((0,64,1),(1,67,1),(2,71,1.4)),60);n('fag',26.58,.3,59,62);n('fag',27.02,.3,57,62);n('fag',27.46,.6,54,66)
# G a plan
q=.38
for k,c in enumerate((Cc,Cc,Gc,Gc,Am,D7)):t=28.36+k*2*q;n('piz',t,.3,c[0]+12,64);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][1]+12),.19,.7,50);n('slow',t,2*q,c[1],32);n('cel',t,2*q,c[0],42)
mel('cla',28.36,q,((0,72,1),(1,76,1),(2,79,1.5),(3.5,76,.5),(4,74,1.5),(5.5,71,.5),(6,74,2),(8,72,1),(9,76,1),(10,74,1.8)),64);mel('cele',30.26,q,((0,86,.5),(.5,83,.5),(1,79,1)),50)
# H ping: off she goes, and the snow comes off the sign
for k in range(10):t=33.32+k*.17;n('piz',t,.12,(55,59,62,59,55,59,62,66,69,72)[k],66+4*k);n('piz',t,.12,(43,43,43,43,43,43,38,38,38,38)[k]+0,60+3*k)
n('slow',33.9,1.2,(55,59,62,67),50);n('trem',34.95,1.3,(62,66,69,72),52);n('horn',35.0,1.25,(60,62),46);[n('harp',35.10+k*.075,.5,p,56+2*k) for k,p in enumerate((50,54,57,60,62,66,69,72,74,78,81,84,86,90,93))]
nw(36.28,(('vln',0),('horn',-12),('flt',12),('cla',0),('trp',-12)),0,96,True)
for i,p,v in(('slow',(55,59,62,67,71),84),('cel',(31,43),88),('cho',(67,71,74),74),('bass',(43,),96),('timp',(43,),86)):n(i,36.30,1.15,p,v)
arp('harp',36.30,(55,59,62,67,71,74,79,83,86,91),.05,1.0,74)
# I inside: the polka as a lullaby
q=.36
for k,c in enumerate((Cc,Gc,D7)):t=37.50+k*2*q;n('cel',t,2*q,c[0]+12,42);n('slow',t,2*q,c[1],36)
mel('mbx',37.50,q,TH[:10],72,12);mel('solo',37.50,q,((0,76,2),(2,74,2),(4,72,1.8)),56)
# J midnight, everybody
q=.30;T=39.82
for k,c in enumerate((Gc,Gc,D7,Gc,Cc,Gc,D7)):
    t=T+k*2*q;r,h=c;n('tub',t,.24,r,106);n('bass',t,.26,r,108);n('timp',t,.4,43 if c is not D7 else 38,96);n('cel',t,2*q,(r+12,),92);n('horn',t,2*q,h,86);n('slow',t,2*q,[x+12 for x in h],88);n('cho',t,2*q,[x+12 for x in h],80)
    for j in(.5,1.5):n('acc',t+j*q,.12,h,84);n('trb',t+j*q,.12,h,70)
    n('tub',t+q,.24,r+(7 if r<43 else -5),92)
TH2=TH[:-1]+((7,74,.9),(8,76,1),(9,79,.5),(9.5,76,.5),(10,74,1),(11,71,1),(12,69,.5),(12.5,71,.5),(13,72,.5),(13.5,74,.4))
for i,v,tr in(('vln',108,12),('trp',90,0),('flt',88,12),('glk',54,12),('cla',84,0)):mel(i,T,q,TH2,v,tr)
T=T+14*q
for i,p,v in(('slow',(67,71,74,79),84),('cel',(31,43),88),('cho',(67,71,74),76),('bass',(43,),98),('timp',(43,),92),('horn',(55,59,62),84),('vln',(79,83,91),88),('trp',(67,71),76),('glk',(91,),52)):n(i,T,1.0,p,v)
arp('harp',T,(43,55,59,62,67,71,74,79,83,86,91),.035,1.0,78)
