# A LULLABY THAT TURNS INTO A BURGLARY: the same tune, in G and in three, puts him to sleep; on tiptoe, in E minor and in two, it raids the fridge.
IN.update(tub=58,trp=56,pic=72,acc=21,mbx=10,vcl=42,xyl=13,mar=12,tbn=57);[EV.setdefault(k,[]) for k in('tub','trp','pic','acc','mbx','vcl','xyl','mar','tbn')]
def mel(i,t0,q,seq,v,tr=0,leg=.9):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
G_,D_,Am,Em,C_c,B7=(43,(59,62,67)),(38,(60,66,69)),(45,(60,64,69)),(40,(59,64,67)),(48,(60,64,67)),(47,(57,63,66))
LB=((0,71,.9),(1,74,.9),(2,79,.9),(3,78,1.7),(5,74,.9),(6,72,.9),(7,76,.9),(8,78,.9),(9,79,2.4))
SN=((0,76,.5),(.5,75,.5),(1,76,.5),(1.5,79,1.2),(3,78,.5),(3.5,76,.5),(4,75,.5),(4.5,78,.5),(5,71,.5),(5.5,75,.5),(6,76,1.4))   # the burglar
def waltz(t,q,ch,v=70,b='piz',c='piz'):r,h=ch;n(b,t,q*.9,r,v+12);[n(c,t+q*k,q*.5,h,v-12) for k in(1,2)]
def sneak(t,q,ch,v=72):   # habanera on tiptoe, two beats
    r,h=ch;n('piz',t,.2,r,v+12);n('piz',t+q*.75,.15,r+7,v-6);n('piz',t+q,.2,h,v);n('piz',t+q*1.5,.15,r+(12 if r<45 else 0),v)
# A the door opens: ta-da, and a very small passenger
for i,p,v in(('slow',(67,71,74,79),66),('glk',(91,95),54),('horn',(55,59,62),62),('trp',(74,79),60)):n(i,.10,.95,p,v)
arp('harp',.0,(55,59,62,67,71,74,79,83,86),.045,.8,62);n('timp',.10,.5,(43,),66)
q=.235
for k,c in enumerate((G_,D_,Am,G_)):waltz(1.50+3*q*k,q,c,72)
mel('cla',1.50,q,LB,84);mel('pic',1.50,q,LB[:3],46,12);n('fag',4.10,.26,(43,55),74)
# B asleep
q=.415
for k,c in enumerate((G_,D_,Am,G_)):
    t=4.55+3*q*k;n('cel' if k>1 else 'vcl',t,3*q,c[0]+12,42+4*k);[n('harp',t+q*(1+j),.5,c[1][j],46) for j in(0,1)]
    if k>1:n('slow',t,3*q,c[1],40+6*k)
mel('mbx',4.55,q,LB,72);mel('vln',7.04,q,((0,72,.9),(1,76,.9),(2,78,.9),(3,79,3.0)),58,12);[n('fag',5.15+1.3*k,.55,(38,41)[k%2],50) for k in range(3)]
n('glk',9.92,.6,91,52);n('piz',10.20,.2,(67,71),56)
# C dark. light. a hand. dark.
n('trem',11.24,.80,(66,69,72,76),40);n('piz',11.24,.2,(40,52,64),86);n('piz',11.58,.15,64,66);n('piz',11.78,.15,63,66);n('fag',11.94,.18,40,76)
# D her note: the tune asks, nobody writes it down
for o,p,d in((0,71,.45),(.45,74,.45),(.9,79,.45),(1.35,78,.8)):n('mbx',12.50+o,d,p,68);n('harp',12.50+o,d,p-12,44)
n('slow',12.5,2.0,(55,59,62),32)
# E the burglary, one step bolder every morning
q=.52;t=14.72
for k,(c,tr) in enumerate(((Em,0),(Em,0),(B7,0),(Em,0),(Em,0),(C_c,0),(B7,0),(Em,0),(Am,0),(Am,0),(B7,0),(Em,0))):
    if t+k*2*q*.5>21:break
    sneak(t+k*q,q/1.0*.5,c,72+k)
mel('fag',14.72,.26,SN,84,-24);mel('cla',16.80,.26,SN,82);mel('xyl',16.80,.26,SN[:6],46)
mel('cla',18.94,.26,SN,84);mel('pic',18.94,.26,SN,48);mel('tub',18.94,.26,((0,40,.7),(1.5,47,.5),(3,39,.7),(4.5,47,.5),(6,40,.9)),84)
for t_ in(14.74,18.96):n('timp',t_,.3,(40,),62);n('acc',t_,.35,(64,67,71),58)
n('acc',17.56,.16,(64,67,71),78);n('acc',18.10,.16,(66,69,75),80)
# F up the cucumber, top shelf
for k in range(8):n('piz',21.08+k*.105,.12,64+[0,2,3,5,7,9,11,12][k],66+3*k);n('mar',21.08+k*.105,.12,76+[0,2,3,5,7,9,11,12][k],56)
for i,p,v in(('trp',(71,76,80),86),('horn',(59,64,68),80),('timp',(40,),82),('glk',(88,92),56),('slow',(64,68,71,76),70),('tub',(40,),86)):n(i,21.93,.55,p,v)
sneak(22.55,.26,Em,74);n('fag',22.55,.25,52,74);n('fag',22.82,.2,55,74)
n('tub',24.02,.16,40,70);n('tub',24.28,.34,39,74);n('fag',24.28,.34,51,62)
# G her note was in the fridge
q=.62
for k,c in enumerate((Em,C_c,Am)):n('pno',25.34+k*1.05,1.2,(c[0]+12,)+c[1],46);n('slow',25.34+k*1.05,1.1,c[1],30)
mel('mbx',25.34,.52,((0,71,.9),(1,74,.9),(2,79,.9),(3,78,1.6),(5,74,.9)),62)
n('mbx',28.82,1.0,71,50)
# H the plan climbs
for k,c in enumerate((Em,C_c,G_,D_,Em,D_)):
    t=29.97+k*1.03;n('piz',t,.3,c[0]+(12 if c[0]<41 else 0),60+3*k);n('piz',t+.515,.2,c[1],46+3*k);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][0]+12),.255,.6,42+4*k);n('slow',t,1.03,c[1],28+6*k);n('cel',t,1.03,c[0]+(12 if c[0]<41 else 0),38+6*k)
mel('cla',29.97,.515,((0,71,.9),(1,74,.9),(2,76,.9),(3,79,.9),(4,78,.9),(5,74,.9),(6,76,.9),(7,78,.9),(8,79,.9),(9,83,.9),(10,81,.9),(11,86,.8)),64)
n('trem',36.34,.48,(62,66,69,72,78,81),60);n('timp',36.46,.36,(38,),76);[n('harp',36.44+k*.04,.4,p,52+4*k) for k,p in enumerate((62,66,69,74,78,81,86,90,93,98))]
# I the first of March: everybody plays the lullaby, as a waltz
T=36.84;q=.258
for k,(c,L) in enumerate(((G_,1),(D_,1),(Am,.66))):
    t=T+3*q*k;n('tub',t,.3,c[0],100);n('bass',t,3*q*L,(c[0]-(12 if c[0]>40 else 0),),84);n('timp',t,.3,(43 if k==0 else 38,),80);[n('acc',t+q*j,.14,c[1],74) for j in(1,2) if k<2 or j<2];n('slow',t,3*q*L,[x+12 for x in c[1]]+list(c[1]),84);n('horn',t,3*q*L,c[1],80);n('cho',t,3*q*L,c[1],60)
mm=[x for x in LB if x[0]<8];mel('vln',T,q,mm,104,12);mel('flt',T,q,mm,82,12);mel('trp',T,q,mm,80);mel('glk',T,q,mm,44,12)
for i,p,v in(('slow',(67,71,74,79,83),84),('trp',(74,79,83),88),('horn',(59,62,67),84),('tub',(43,),98),('timp',(43,),92),('vln',(83,91),96),('cho',(67,71,74),62),('glk',(91,95),58)):n(i,38.13,.80,p,v)
# J back to sleep
q=.30
for k,c in enumerate((G_,D_,Am)):waltz(39.02+3*q*k,q,c,58,'harp','harp')
mel('mbx',39.02,q,LB[:8],72);n('slow',39.02,2.6,(55,59,62),34);n('fag',40.1,.5,38,46)
# K is it March yet
n('piz',42.36,.2,(62,74),70);n('xyl',42.36,.2,86,62);n('piz',42.72,.2,(66,78),70);n('xyl',42.72,.2,90,62)
for k,p in enumerate((71,74,78)):n('fag',43.0+k*.22,.2,p-12,70)
for i,p,v in(('slow',(62,67,71,74,79),84),('cel',(43,50),86),('bass',(31,43),92),('timp',(43,),92),('cho',(67,71,74),70),('horn',(59,62,67),82),('trp',(74,79),74),('glk',(91,),56),('vln',(83,86),84),('tub',(31,),92)):n(i,44.50,2.0,p,v)
arp('harp',44.52,(55,59,62,67,71,74,79,83,86,91),.05,1.2,70)
for o,p in((0,71),(.3,74),(.6,79)):n('mbx',46.5+o,.6,p,64)
