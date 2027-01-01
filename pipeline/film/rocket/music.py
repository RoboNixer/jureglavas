# THE RAIN IS THE SECOND VOICE, in G, 120 beats a minute: after every phrase of the tune, high drops answer it (harp, celesta, music box). When Mummy forgets, the answers are missing and the tune waits in the holes. When it rains again, everybody plays the answer.
IN.update(tub=58,trp=56,pic=72,acc=21,mbx=10,vcl=42,xyl=13,mar=12,tbn=57);[EV.setdefault(k,[]) for k in('tub','trp','pic','acc','mbx','vcl','xyl','mar','tbn')]
def mel(i,t0,q,seq,v,tr=0,leg=.9):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
q=.5
G_,C_c,D7,Em,Am=(43,(62,67,71)),(48,(64,67,72)),(38,(60,66,69)),(40,(64,67,71)),(45,(64,69,72))
TH=((0,74,.9),(1,79,.9),(2,83,.5),(2.5,81,.5),(3,79,.9));TB=((0,76,.9),(1,79,.9),(2,84,.5),(2.5,83,.5),(3,81,1.4))   # phrase, rest = the place where the rain answers
TC=((0,74,.9),(1,79,.9),(2,83,.5),(2.5,86,.5),(3,88,.9));TE=((0,86,.5),(.5,83,.5),(1,81,.5),(1.5,78,.5),(2,79,1.8))
def oom(t,ch,v=72,b='piz',c='piz',bars=1,st=1.0):
    r,h=ch
    for k in range(2*bars):n(b,t+k*st,.35,r if k%2==0 else r+(7 if r<42 else -5),v+10);n(c,t+k*st+st/2,.2,h,v-10)
def ans(t,v=62,w=('harp','cele'),k=6,base=(91,86,95,93,98,90,95,86),st=.11):   # the rain answers
    for j in range(k):n(w[j%len(w)],t+j*st,.3,base[j%8]-(12 if w[j%len(w)]=='harp' else 0),v-3*j)
def wetbed(t0,t1,v,ch):   # many quiet drops all over the chord
    r_=np.random.default_rng(int(t0*7));t=t0
    while t<t1:p=int(r_.choice(ch[1]))+12*int(r_.integers(1,3));n(('cele','harp','mbx')[int(r_.integers(3))],t,.3,p,v+int(r_.integers(-8,8)));t+=.0625*int(r_.integers(1,3))
# A the hook
oom(.0,G_,84);oom(1.0,C_c,78,bars=1) if 0 else None;mel('cla',.02,q,TH[:4],92);mel('piz',.02,q,TH[:4],72,12);n('fag',1.0,.3,55,70);n('piz',1.5,.3,(50,62),74)
n('fag',1.98,.22,57,92);n('fag',2.22,.20,54,90);n('tub',2.46,.45,38,96);n('fag',2.46,.45,50,90)
# B Rocket, on one slow foot; the sun clicks on; the rain
mel('tub',3.0,q,((0,43,.7),(1,47,.7),(2,45,.5),(2.5,43,.4)),88);mel('fag',3.0,q,((.5,59,.4),(1.5,62,.4)),60);n('piz',4.4,.2,(50,57),60)
for i,p,v in(('slow',(67,71,74,79),64),('glk',(91,),56),('trp',(74,79),58),('cel',(43,50),60),('harp',(79,83,86,91),66)):n(i,4.86,1.05,p,v)
mel('flt',4.86,.25,((0,86,.9),(1,91,.9),(2,95,1.8)),66)
for k,(c,m_) in enumerate(((G_,TH),(C_c,TB))):
    t=6.30+2.0*k;oom(t,c,76,'piz','piz');mel('cla',t,q,m_,84);mel('flt',t,q,m_,58,12 if k==0 else 0);n('vcl',t,1.9,(c[0]+(12 if c[0]<45 else 0),),50)
for t,c in((6.30,G_),(8.30,C_c)):wetbed(t,t+2.0,44,c)
ans(8.02,64);mel('pic',8.34,.25,((0,88,.8),(2,91,.8)),44)
oom(10.30,D7,76,bars=1,st=.5);ans(10.30,66,k=7)
# C the chart: one step up for every drop, one half step down for every question mark
for k in range(7):n('mar',11.10+k*.085,.2,67+[0,2,4,5,7,9,11][k],76+2*k);n('xyl',11.10+k*.085,.15,79+[0,2,4,5,7,9,11][k],50)
for k in range(2):n('mar',11.72+k*.085,.2,(79,81)[k],82)
for k in range(12):n('piz',12.10+k*.105,.14,77-k,74-2*k);n('fag',12.10+k*.105,.10,65-k,54)
n('tub',13.38,.3,41,72)
# D she waits: the tune, slowly, in the wrong light; nobody answers
for o,p,d in((0,74,.55),(.62,79,.55),(1.24,82,.9)):n('mbx',13.72+o,d,p,66);n('cla',13.72+o,d,p-12,38)
n('slow',13.7,2.4,(55,58,62),30)
n('fag',16.30,.5,50,58);n('fag',16.9,.5,49,58);n('fag',17.35,.35,46,60);n('tub',17.80,.35,34,84)
# E oh no ... but that's what snails do
n('trem',18.36,.95,(54,57,60),44)
for k,c in enumerate((G_,Em,Am,D7)):t=19.68+k*1.0;n('piz',t,.3,c[0]+(12 if c[0]<44 else 0),68);n('piz',t+.5,.2,c[1],52);n('slow',t,1.0,c[1],28);dr_=(83,79,81,78)[k];n('cele',t,.4,dr_,56);n('mbx',t+.5,.4,dr_+3 if k!=3 else dr_+6,44)
mel('cla',19.68,q,((0,71,.9),(1,74,.9),(2,79,.9),(3,76,.9),(4,72,.9),(5,76,.9),(6,74,1.6)),62)
for i,p,v in(('slow',(52,59,64,67,71),70),('cel',(40,52),76),('horn',(55,59,64),62),('harp',(64,67,71,76,79,83),62)):n(i,23.70,1.5,p,v)
mel('vln',23.70,.25,((0,79,1.9),(2,83,.9),(3,86,2.6)),74);[n('mar',23.70+k*.13,.12,76+(k%3)*3,48) for k in range(12)]
# F for me ... and so was she: two notes of the tune, then nothing at all
n('slow',25.32,1.5,(55,59,62),34);mel('mbx',25.36,.6,((0,74,.9),(1,79,1.3)),58)
n('mbx',27.30,1.1,74,58);n('pno',27.30,1.1,(50,),34)
# G the plan: it climbs
for k,c in enumerate((Em,C_c,G_,Am,D7)):
    t=30.14+k*1.0;n('piz',t,.3,c[0]+(12 if c[0]<41 else 0),62+3*k);n('piz',t+.5,.2,c[1],46+3*k);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][0]+12),.25,.6,42+4*k);n('slow',t,1.0,c[1],28+7*k);n('cel',t,1.0,c[0]+(12 if c[0]<41 else 0),38+7*k)
mel('cla',30.14,q,((0,71,.9),(1,74,.9),(2,76,.9),(3,79,.9),(4,79,.9),(5,83,.9),(6,81,.9),(7,84,.9),(8,86,.9),(9,84,.9),(10,86,1.0)),66)
n('trem',35.10,.56,(62,66,69,72,78),46);n('timp',35.2,.45,(38,),50)
n('trem',35.98,.50,(62,66,69,72,78,81),62);n('timp',36.10,.38,(38,),78);[n('harp',36.10+k*.033,.4,p,52+4*k) for k,p in enumerate((62,66,69,74,78,81,86,90,93))]
# H IT RAINS
T=36.50
for k,(c,m_,L) in enumerate(((G_,TH,2.0),(C_c,TB,.92))):
    t=T+2*k
    for j in range(2 if L>1 else 1):n('tub',t+j,.4,c[0]-(12 if c[0]>45 else 0) if j==0 else 38,102);n('acc',t+j+.5,.18,c[1],76);n('timp',t+j,.4,(43 if k==0 else 36,),84)
    n('bass',t,L,(c[0]-(12 if c[0]>40 else 0),),86);n('slow',t,L,[x+12 for x in c[1]]+list(c[1]),84);n('horn',t,L,c[1],82);n('cho',t,L,c[1],64);n('cel',t,L,(c[0]+(0 if c[0]>45 else 12),),78)
    mm=[x for x in m_ if x[0]*q<L];mel('vln',t,q,mm,104,0);mel('flt',t,q,mm,84,12 if k==0 else 0);mel('trp',t,q,mm[:3],78);mel('cla',t,q,mm,80)
wetbed(36.5,39.38,66,G_);ans(37.9,86,('harp','cele','glk'),8)
n('xyl',37.76,.2,(91,),80);n('xyl',38.62,.2,(95,),84)
# I forty minutes, then a sprint
for k in range(12):n('piz',39.40+k*.128,.12,62+[0,2,4,6,7,9,11,12,14,16,18,19][k],58+3*k);n('mbx',39.40+k*.128,.14,86 if k%2==0 else 83,50)
n('cel',39.4,1.5,(38,50),44)
for k in range(3):t=40.96+k*.43;n('tub',t,.16,43 if k%2==0 else 38,98);n('acc',t+.215,.10,(62,67,71),80);n('timp',t,.15,(43,),66)
mel('trp',40.96,.1075,((0,79,.9),(1,79,.7),(2,79,.7),(3,79,.9),(4,83,1.8),(6,81,.9),(7,83,.9)),92);mel('xyl',40.96,.1075,((0,91,.9),(1,91,.7),(2,91,.7),(3,91,.9),(4,95,1.8),(6,93,.9),(7,95,.9)),74)
for i,p,v in(('trp',(74,79,86),96),('tbn',(50,55,59),88),('horn',(62,67,71),84),('tub',(31,),100),('timp',(43,),98),('slow',(67,71,74,79,83),84),('glk',(91,95),60),('vln',(86,91),88),('cho',(67,71,74),60)):n(i,41.82,.56,p,v)
# J snow? on tiptoe. Daddy: a trombone that has just been told
for k,p in enumerate((67,71,74,70)):n('piz',42.56+k*.5,.2,(p,p-12),74-2*k)
for k,p in enumerate((98,95,91,94,98,95)):n('glk',42.70+k*.30,.5,p,40);n('cele',42.70+k*.30,.4,p,50)
mel('tbn',44.72,.25,((0,55,.8),(1,54,.8),(2,53,.8),(3,50,2.2)),84);n('tub',45.47,.5,38,82);[n('glk',44.5+k*.16,.5,(103,98,95,91,100,94)[k%6],34) for k in range(11)]
# K home, with the answer
T=46.30
for k,(c,m_) in enumerate(((G_,TC),)):oom(T,c,82,bars=1,st=.86);mel('cla',T,.43,m_,84);mel('flt',T,.43,m_,62,0);n('slow',T,1.7,c[1],54);n('cel',T,1.7,c[0]+12,56)
wetbed(46.3,47.9,42,G_)
for i,p,v in(('slow',(62,67,71,74,79),84),('cel',(43,50),86),('bass',(31,43),92),('timp',(43,),92),('cho',(67,71,74),70),('horn',(59,62,67),82),('trp',(74,79),74),('glk',(91,),56),('vln',(83,86),84),('tub',(31,),92)):n(i,48.02,2.2,p,v)
arp('harp',48.04,(55,59,62,67,71,74,79,83,86,91),.05,1.2,70);ans(49.3,58,('cele','mbx'),7)
