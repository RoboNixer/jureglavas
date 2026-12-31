# WHO PUTS THE BINS OUT, F major. One little march that everybody hums; a whodunnit in D minor; a lullaby = the same march, slowly, in a music box
IN.update(solo=40,trp=56,mar=12,mbx=10,wbl=115);[EV.setdefault(k,[]) for k in('solo','trp','mar','mbx','wbl')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.94,p+tr,v)
F1,C7,Bb,Dm,Gm,A7=(41,(57,60,65)),(36,(58,60,64)),(46,(58,62,65)),(38,(57,62,65)),(43,(58,62,67)),(45,(57,61,64))
TU=((0,65,.5),(.5,69,.5),(1,72,1),(2,74,.5),(2.5,72,.5),(3,69,1),(4,70,.5),(4.5,67,.5),(5,64,1),(6,67,.5),(6.5,64,.5),(7,65,.9))
def oom(t,q,ch,v=72,beats=4):
    b,c=ch
    for k in range(beats):
        if k%2==0:n('piz',t+k*q,.2,(b if k%4==0 else b+7,),v+8)
        else:n('piz',t+k*q,.14,c,v-14)
# A a year on wheels: every season one step higher
q=.33
for k,(tr,ins) in enumerate(((0,'cla'),(2,'flt'),(4,'obo'),(5,'trp'))):
    t=.02+k*.66;c=[p+tr for p in(57,60,65)];n('piz',t,.2,(41+tr,53+tr),90);n('piz',t+q,.15,c,72);mel(ins,t,q*.98,[(0,65,.5),(.5,69,.5),(1,72,.9)],86,tr+(12 if ins in('flt',) else 0));n('mar',t+q/2,.1,72+tr,60);n('mar',t+q*1.5,.1,69+tr,60);n('slow',t,.62,c,46+5*k)
n('piz',2.44,.3,(41,53,65,69,72),104);n('timp',2.44,.4,41,84);n('glk',2.46,.6,(89,93),52);n('cel',2.44,.35,(41,53),92)
# HIM? ME? two bassoon question marks
n('fag',3.06,.14,53,84);n('fag',3.22,.24,59,86);n('cla',3.66,.12,65,76);n('cla',3.80,.30,71,78);n('piz',3.22,.2,(53,59),84);n('piz',3.80,.2,(59,65),84)
# B how nice of him: the march, cosy
q=.41
for k,c in enumerate((F1,F1,C7,F1,Bb)):oom(4.44+k*2*q,q,c,68,2)
mel('cla',4.44,q,TU,78);mel('cele',4.44,q,[z for z in TU if z[0]%1==0],46,12)
n('slow',4.44,3.9,(57,60,65),30)
n('fag',7.80,.18,50,74);n('fag',8.05,.25,48,74)
for k,p in enumerate((60,65,69,72,77,81,84,89)):n('harp',8.50+k*.055,1.1,p,62)
n('slow',8.5,1.2,(65,69,72),46);n('glk',9.02,.7,(89,96),46)
# C snow: everything goes quiet
n('slow',9.84,1.7,(62,65,69),30);n('cel',9.84,1.7,50,36)
for t,p in((9.95,93),(10.25,88),(10.55,86),(10.85,81),(11.2,77)):n('cele',t,1.4,p,50)
# D the detective: tiptoe in D minor
q=.36
def tip(t,seq,v=80):
    for k,p in enumerate(seq):
        if p:n('piz',t+k*q,.16,(p,p+12),v+(8 if k%2==0 else 0))
tip(11.45,(50,53,56));n('fag',11.45,.16,50,84);n('fag',11.81,.16,53,82);n('fag',12.17,.34,56,88);n('trem',12.30,.68,(62,65,68),46)
n('piz',13.06,.2,(50,57,62),88);n('fag',13.42,.30,62,90);n('piz',13.42,.2,(50,62,69),84);n('trem',13.6,.42,(62,65,69),36)
n('piz',14.10,.2,(46,58),84);n('wbl',14.62,.1,76,96);n('wbl',14.90,.1,71,74);n('fag',14.62,.4,56,86);n('trem',14.6,.9,(61,64,67),42)
tip(15.62,(50,53,57,62));mel('fag',15.62,q,((0,50,.4),(.5,52,.4),(1,53,.4),(1.5,55,.4),(2,57,.4),(2.5,58,.4),(3,61,.4),(3.5,62,.7)),88);mel('cla',15.62,q,((1,69,.9),(3,73,.4),(3.5,74,.6)),60)
# his doormat: the riddle is solved, softly
n('slow',17.2,1.7,(58,62,65,69),48);n('cel',17.2,1.7,(46,53),48);n('horn',17.3,1.5,(65,),46);n('horn',18.0,.8,(67,),42)
# E January: the march as a lullaby
q=.46
for o,p,d in TU[:6]:n('mbx',18.95+o*q,1.6,p+12,72);n('cele',18.95+o*q,1.2,p,36)
for o,p,d in ((4,70,.5),(4.5,67,.5),(5,64,1.0),(6,65,1.6)):n('mbx',18.95+o*q,2.0,p+12,66);n('solo',18.95+o*q,d*q*1.6,p,34)
for t,b,c,d in((18.95,41,(60,65,69),1.75),(20.79,46,(62,65,70),.88),(21.7,41,(60,65,69),.85)):n('cel',t,d,b,46);n('slow',t,d,c,36)
# F our turn: boots on
n('piz',22.66,.2,(41,53,65),104);n('timp',22.66,.2,41,72);n('piz',22.88,.2,(48,60,64),98);n('fag',22.66,.16,53,92);n('fag',22.88,.3,48,90)
q=.40
for k in range(6):oom(23.54+k*2*q,q,(F1,F1,C7,F1,Bb,C7)[k],66,2)
mel('cla',23.54,q,TU,72);mel('mar',23.54+4*q,q,[(o-4,p,d) for o,p,d in TU if o>=4],46,12);n('slow',23.54,4.7,(57,60,65),28)
mel('flt',26.74,q,((0,70,.5),(.5,74,.5),(1,77,1),(2,76,.5),(2.5,74,.5),(3,72,.9)),66,0)
# G Wednesday, one minute to seven
for k in range(5):n('piz',28.42+k*.29,.15,(48,55,60) if k%2==0 else (58,64),62+4*k);n('timp',28.42+k*.29,.1,36,34+6*k)
n('trem',28.42,1.4,(58,60,64),36);n('trem',29.1,.72,(64,67,70),48);n('cel',28.42,1.4,36,52)
n('glk',29.87,1.0,(89,96),84);n('harp',29.88,.8,(77,84),60)
for k,p in enumerate((60,64,67,70,72,76,79,82)):n('vln',30.27+k*.056,.07,p,66+5*k);n('piz',30.27+k*.056,.07,p-12,70+4*k)
for k in range(7):n('timp',30.32+k*.06,.05,36,50+7*k)
# H two bins, one band
q=.35;T0=30.75
for k,(b,c) in enumerate((F1,F1)):
    t=T0+k*2*q
    n('bass',t,2*q,b,112);n('cel',t,2*q,(b,b+12),104);n('horn',t,2*q,c,92);n('slow',t,2*q,[x+12 for x in c],92);n('cho',t,2*q,[x+12 for x in c],70);[n('timp',t+j*q,.3,(41,36)[j],98) for j in(0,1)];[n('piz',t+(j+.5)*q,.12,c,92) for j in(0,1)]
for i,v,tr in(('vln',112,12),('flt',84,24),('trp',96,0),('horn',90,0),('glk',54,24)):mel(i,T0,q,TU[:6],v,tr)
# I and Walter?
n('piz',32.20,.2,(48,58,64),84);n('fag',32.95,.16,60,84);n('fag',33.20,.40,58,86);n('trem',32.2,1.6,(58,60,64),36);n('cla',33.45,.14,67,60);n('cla',33.62,.2,70,60)
# J he thinks it's the council
n('fag',33.90,.14,57,92);n('fag',34.10,.14,55,90);n('fag',34.30,.14,52,90);n('fag',34.52,.38,53,96);n('piz',34.52,.3,(41,53,65),92);n('slow',33.9,1.0,(57,60,65),36)
q=.41;T1=35.12
for k,(b,c) in enumerate((F1,F1,C7)):t=T1+k*2*q;oom(t,q,(b,c),72,2);n('slow',t,2*q,[x+(12 if x<60 else 0) for x in c],50);n('cel',t,2*q,(b,b+12),66);n('horn',t,2*q,c[1:],44);arp('harp',t,c+(c[0]+12,),q/2,.9,50)
mel('vln',T1,q,TU,78,12);mel('cla',T1,q,TU,70);mel('cele',T1,q,TU,44,12)
F0=T1+7*q;n('timp',F0,.6,41,80)
n('bass',F0,1.6,41,92);n('cel',F0,1.6,(41,53),88);n('slow',F0,1.7,(57,60,65,69),80);n('vln',F0,1.7,(77,81,84),78);n('horn',F0,1.6,(60,65),60);n('piz',F0,.4,(41,53,65),100);arp('harp',F0,(53,57,60,65,69,72,77,81,84,89),.055,1.0,82);n('glk',F0,1.0,(89,101),70);n('cele',F0+.7,1.0,(93,96),50)
