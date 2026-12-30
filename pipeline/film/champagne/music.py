# DAD'S CHAMPAGNE, D major. A toasting waltz. Every party winds the orchestra up to the big chord... and the chord never comes (bassoon: warm). It comes once: with the cork.
IN.update(trp=56,mar=12,vc=42,clv=58);[EV.setdefault(k,[]) for k in('trp','mar','vc','clv')]
D_=(38,(62,66,69));A7=(45,(61,64,67));Em=(40,(59,64,67));G_=(43,(59,62,67));Bm=(47,(59,62,66));A4_=(45,(62,64,69))
WZ=((0,69,1),(1,74,1),(2,78,1),(3,81,2),(5,78,1),(6,79,2),(8,76,1),(9,73,2),(11,69,1),(12,71,1),(13,76,1),(14,79,1),(15,83,2),(17,79,1),(18,81,1),(19,78,1),(20,76,1),(21,74,2.6))
CH=[D_,D_,A7,A7,Em,Em,A7,D_]
def mel(i,t0,q,seq,v,tr=0,a=0,b=99):
    for o,p,d in seq:
        if a<=o<b:n(i,t0+(o-a)*q,d*q*.94,p+tr,v)
def pah(t,q,ch,v,tr=0,low=0):
    b,c=ch;n('piz',t,.25,b+tr,v+12);[n('piz',t+k*q,.14,[x+tr for x in c],v-12) for k in(1,2)]
    if low:n('bass',t,q*2.6,b+tr-(12 if b>43 else 0),v+low);n('cel',t,q*2.8,b+tr,v)
# A the doors open: harp up, then the waltz on tiptoe
arp('harp',.0,(50,57,62,66,69,74,78,81,86),.055,1.0,66);n('glk',.52,1.2,(86,90),52)
q=.262
for k in range(7):
    pah(.55+k*3*q,q,CH[k],66)
mel('cla',.55,q,WZ,72,0,0,20.5);mel('cele',.55,q,WZ,46,12,0,20.5)
n('slow',.55,5.2,(62,66),26)
n('fag',5.62-.02,.14,45,70)
# B the tag: "for a special occasion"
for t,(b,c) in((5.92,G_),(6.62,A7)):n('slow',t,.72,c,46);n('cel',t,.72,b,52);arp('harp',t,(b+12,)+c,.11,.9,52)
for t,p in((5.92,83),(6.20,81),(6.48,79),(6.76,81)):n('cele',t,.8,p,60)
# C four parties: wind up... and nothing
def windup(t0,t1,tr,lev):
    m=t1-t0;k=int(m/.105)
    sc=[62,64,66,67,69,71,73,74,76,78,79,81,83,85,86,88,90,91,93]
    for i in range(k):u=i/k;n('vln',t0+i*.105,.10,sc[i%len(sc)]+tr,58+44*u+lev);n('mar',t0+i*.105,.10,sc[i%len(sc)]+tr,40+30*u);n('timp',t0+i*.105,.07,45+tr,40+50*u+lev);n('timp',t0+i*.105+.052,.07,45+tr,36+46*u+lev)
    n('trem',t0,m,[x+tr for x in(61,64,67)],54+lev);n('horn',t0+m*.45,m*.55,[x+tr for x in(57,64)],56+lev);n('cel',t0,m,45+tr,60);n('trp',t0+m*.7,m*.3,69+tr,58+lev)
def warm(t,tr,long=0):
    n('fag',t,.17,54+tr,96);n('fag',t+.20,.45+long,49+tr,100);n('piz',t+.20,.25,(37+tr,49+tr),84)
for a,b_,tr,w,lv in((7.28,8.74,0,8.98,0),(9.40,10.76,1,11.0,3),(11.42,12.78,2,13.02,7),(13.42,15.05,3,15.42,10)):windup(a,b_,tr,lv);warm(w,tr,.25 if tr==3 else 0)
# D the fridge, the glasses: two bars on tiptoe
q=.285
for k,c in enumerate((D_,A7,Em,A7)):pah(16.02+k*3*q,q,c,58)
mel('cele',16.02,q,WZ,62,12,0,12);mel('cla',16.02,q,WZ,58,0,0,12)
n('slow',19.45,.5,(61,64),30)
# E Dad's own glass: the waltz slowly, one cello, one piano, and it goes home
q=.44
for k,c in enumerate((D_,Bm,Em)):
    t=20.10+k*3*q;n('pno',t,q*3,c[0],52);[n('pno',t+j*q,q*1.6,c[1],36) for j in(1,2)];n('slow',t,q*3,c[1],32)
mel('vc',20.10,q,((0,69,1),(1,74,1),(2,78,1),(3,81,2),(5,78,1),(6,79,2),(8,76,1)),78,-12);mel('pno',20.10,q,((0,69,1),(1,74,1),(2,78,1),(3,81,2),(5,78,1),(6,79,2),(8,76,1)),46)
# (24.2-28.3: nothing. a clock.)
# F the text: the waltz finds its feet
q=.30
for k,c in enumerate((D_,G_,D_,A7,Em,Em,A7)):
    if 28.46+k*3*q<34.4:pah(28.46+k*3*q,q,c,60+2*k)
mel('cla',28.46,q,((0,69,1),(1,74,1),(2,78,1),(3,79,2),(5,78,1),(6,78,2),(8,74,1),(9,76,2),(11,73,1),(12,71,1),(13,76,1),(14,79,1),(15,83,2),(17,79,1),(18,81,2)),70);n('slow',30.2,4.2,(62,66),30);n('flt',32.9,.8,(88,),46)
# G tomorrow at four: two pings, and this time the wind-up goes on and on
windup(35.35,36.60,5,14);n('cho',35.6,1.0,(66,69,73),70);n('bass',35.4,1.2,45,90)
# H the cork: finally the chord
T0=37.28;q=.262
n('bass',T0,1.0,(38,),122);n('timp',T0,.8,38,122);n('horn',T0,.9,(62,66,69),108);n('trp',T0,.6,(74,78,81),100);n('cho',T0,1.4,(66,69,74,78),92);n('vln',T0,.9,(78,81,86,90),116);n('slow',T0,1.0,(62,66,69,74),100);n('glk',T0,1.2,(86,90,93),84);arp('harp',T0,(50,57,62,66,69,74,78,81,86,90,93),.04,1.2,88)
for k in range(8):
    t=T0+k*3*q
    if t>43.4:break
    v=94 if t<39.9 else 74 if t<41.7 else 62
    pah(t,q,CH[k],v,0,16 if v>80 else 4);n('slow',t,q*2.9,CH[k][1],v-26)
    if v>70:n('horn',t+q,q*1.8,CH[k][1][:2],v-24)
    if v>80:[n('timp',t+j*q,.2,(38,45,45)[j] if j else CH[k][0],v-(6 if j==0 else 30)) for j in range(3)]
for i,v,tr in(('vln',112,0),('vln',100,12),('flt',84,12),('trp',84,0),('glk',62,12)):mel(i,T0,q,WZ,v,tr,0,12)
T1=T0+12*q;mel('vln',T1,q,WZ,72,0,12,23.5);mel('cla',T1,q,WZ,64,0,12,23.5);mel('cele',T1,q,WZ,56,12,12,23.5)
T2=T0+24*q
for k,c in enumerate((G_,A7)):pah(T2+k*.66,.22,c,62);n('slow',T2+k*.66,.66,c[1],42);n('cel',T2+k*.66,.66,c[0],54)
mel('cla',T2,.22,((0,79,1),(1,81,1),(2,83,1),(3,81,1),(4,79,1),(5,76,1)),64);mel('cele',T2,.22,((0,79,1),(1,81,1),(2,83,1),(3,81,1),(4,79,1),(5,76,1)),54,12)
F0=T2+1.32;n('bass',F0,.9,38,92);n('cel',F0,.9,(38,50),88);n('slow',F0,.95,(62,66,69,74),76);n('piz',F0,.4,(38,50,62),100);n('timp',F0,.6,38,82);n('vln',F0,.9,(78,86),74);arp('harp',F0,(50,57,62,66,69,74,78,81,86),.05,.9,76);n('glk',F0+.4,.5,(86,90),64)
