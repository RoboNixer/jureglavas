# CHA-CHA-CHA. The phone alarm (three quick beeps and a rest, on G) IS the tune: everything the band plays grows out of it, and the last word is three beats of the whole orchestra.
IN.update(tub=58,pic=72,acc=21,mbx=10,solo=40,vcl=42,mar=12,uke=24,trp=56,mut=59,tbn=57,vib=11,sax=66);[EV.setdefault(k,[]) for k in IN]
U=.155
C_,Dm,G7,F_,Am,E7=(36,(60,64,67)),(38,(57,62,65)),(43,(59,62,65)),(41,(60,65,69)),(45,(57,60,64)),(40,(56,62,64))
M1=((0,79),(1,79),(2,79),(4,81,2),(6,79,2),(8,76),(9,76),(10,76),(12,72,3));M2=((0,77),(1,77),(2,77),(4,79,2),(6,77,2),(8,74),(9,74),(10,74),(12,71,3));M3=((0,79),(1,79),(2,79),(4,81,2),(6,83,2),(8,84),(9,84),(10,84),(12,88,3));M4=((0,77),(1,77),(2,77),(4,74,2),(6,71,2),(8,72),(9,72),(10,72))
def mel(i,t0,seq,v,tr=0,u=U,t1=99,mi=False,leg=.9):
    for e in seq:
        o,p=e[:2];d=e[2] if len(e)>2 else 1;t=t0+o*u
        if t<t1-.03:n(i,t,min(d*u*leg,t1-t),(p-1 if mi and p%12 in(4,9) else p)+tr,v+(7 if o%4==0 else 0))
def groove(t0,t1,ch,v=70,u=U,uke=True,bass='bass'):   # bass tumbao, ukulele on the off-beats, one bar = 16 u
    k=0
    while t0+k*u<t1-.04:
        t=t0+k*u;c=ch[(k//16)%len(ch)];q=k%16
        if q in(0,6,8,14):n(bass,t,u*1.7,c[0]+(7 if q in(6,14) else 0),v+14);n('piz',t,.12,c[0]+12+(7 if q in(6,14) else 0),v-8)
        if uke and q in(2,4,7,10,12,15):n('uke',t,u*.8,c[1],v-2)
        k+=1
# 2 through the wall: marimba joins the parrot, the band creeps in
n('fag',1.06,.13,43,78);n('fag',1.30,.13,42,72);n('fag',1.54,.30,41,80);n('piz',1.54,.2,(41,53),70)
groove(2.44,4.60,(C_,G7),62)
for b in range(4):
    for j in(0,1,2):n('mar',2.44+b*.62+j*U,.12,(79,76,77,74)[b] if b else 79,76)
n('trp',4.08,.10,67,70);n('trp',4.235,.10,71,74);n('trp',4.39,.14,72,82)
# 3-5 October, all is well
T=4.66;groove(T,8.42,(C_,F_),72);mel('mar',T,M1,86,0);mel('mar',T+16*U,M3,86,0,t1=8.42);mel('flt',T,M1,62,0);mel('flt',T+16*U,M3,64,0,t1=8.42);[n('glk',a,.5,p,46) for a,p in((4.72,88),(5.38,91),(6.02,96))]
n('harp',7.12,.4,(72,76,79),60);n('cla',8.0,.10,76,60);n('cla',8.155,.10,77,62);n('cla',8.31,.12,79,66)
T=8.50;groove(T,11.70,(Dm,G7),66);mel('cla',T,M2,72,0,t1=11.7);mel('cla',T+16*U,M4,72,0,t1=11.7);[n('mar',8.72+.21*k,.1,72+k,50+3*k) for k in range(1,6)];n('glk',10.62,.6,(84,88),56)
# 6 nine alarms run up the scale, then the groove shrugs
[n('mar',11.80+.095*k,.12,(72,74,76,77,79,81,83,84,86)[k],80+2*k) for k in range(9)];[n('uke',11.80+.095*k,.12,(60,62,64,65,67,69,71,72,74)[k],76) for k in range(9)]
groove(12.78,14.95,(Dm,G7),62);mel('fag',12.78,M2,80,-24,t1=14.9);n('mar',13.75,.2,(79,83),84);n('piz',14.72,.14,(43,55),78)
# 7 what was that one? on tiptoe
for k,p in enumerate((48,51,54,57,54,51)):n('piz',15.29+k*.23,.12,(p,p+12),58)
n('trem',15.2,1.45,(63,66,69),40);n('fag',16.78,.13,48,86);n('fag',16.98,.13,47,80);n('fag',17.18,.13,45,78);n('fag',17.38,.30,43,84);n('piz',17.38,.2,(31,43),80);n('uke',17.75,.3,(59,62,65),44)
# 8 the empty bowl: the same three notes in a music box, too slow
for k,(o,p) in enumerate(((0,79),(.42,79),(.84,79),(1.55,76),(1.97,76),(2.39,75))):n('mbx',18.45+o,1.0,p,66)
n('vcl',18.4,2.5,(48,),50);n('slow',18.4,1.5,(60,63),34);n('slow',19.9,1.15,(56,60),32);n('cel',19.9,1.15,44,42)
# 9 the whole building
for k,(t,c) in enumerate(((21.75,(60,63,67)),(22.25,(61,64,67)),(22.75,(62,65,68)),(23.30,(63,66,69)),(23.85,(65,68,71,74)))):
    e=(22.25,22.75,23.30,23.85,24.92)[k];n('trem',t,e-t,c,50+9*k);n('cel',t,e-t,36+k,58+7*k);n('mar',t,.1,(79+k,),74+4*k);n('mar',t+.155,.1,(79+k,),74+4*k);n('mar',t+.31,.1,(79+k,),74+4*k)
    if k>1:n('horn',t,e-t,c[:2],50+10*k)
for k in range(14):n('timp',23.85+k*.0775,.07,43,40+4*k)
# 10 it was Trevor!
for b in(0,1):
    for j in(0,1,2):t=25.0+b*.62+j*U;n('trp',t,.11,(67,71,74,79),104-34*b);n('tbn',t,.11,(43,50,55),104-34*b);n('timp',t,.12,43,96);n('piz',t,.1,(55,67),90)
n('fag',26.32,.12,55,84);n('fag',26.48,.16,54,80)
# 11 he was reminding me: the three beeps turn into the kindest tune in the film
n('slow',26.80,1.5,(57,60,64),50);n('cel',26.80,1.5,45,54);[n('vib',26.86+k*.31,.7,p,60) for k,p in enumerate((76,76,76,79,77))]
n('slow',28.36,1.25,(60,64,67,72),66);n('cel',28.36,1.25,(36,48),66);n('horn',28.36,1.25,(60,64),50);arp('harp',28.36,(48,55,60,64,67,72,76,79),.07,1.0,60);[n('vln',28.40+k*.31,.32 if k<3 else .5,p,74) for k,p in enumerate((79,79,79,84))];[n('vib',28.40+k*.31,.7,p,64) for k,p in enumerate((79,79,79,84))]
# 12 Memopai
T=29.78;groove(T,35.02,(C_,Am,Dm,G7),58);mel('vib',T,M1,70);mel('cla',T,M1,50,-12);mel('vib',T+16*U,M2,70);mel('cla',T+16*U,M2,50,-12);n('slow',T,2.4,(64,67),28);n('slow',T+2.48,2.6,(62,65),28);mel('vib',T+32*U,M4,60,t1=35.0);n('glk',33.55,.5,84,46);n('glk',34.45,.5,(88,91),50)
# 13 ping, 14 breakfast
[n('cele',35.29+k*.155,.6,p,80) for k,p in enumerate((79,79,79))];n('cele',35.76,.8,84,76);n('harp',35.76,.8,(60,64,67,72),58);[n('harp',36.05+k*.04,.4,p,54+3*k) for k,p in enumerate((60,64,67,72,76,79,84,88))]
T=36.42;groove(T,37.66,(C_,),88);mel('mar',T,M3,98,t1=37.66);mel('trp',T,M3,82,-12,t1=37.66);mel('flt',T,M3,74,t1=37.66);n('slow',T,1.2,(72,76,79),64);n('timp',T,.3,36,86);n('horn',T,1.2,(60,64),62)
# 15 three alarms, then nobody knows
n('fag',37.84,.12,48,80);n('fag',38.02,.20,55,84);n('piz',38.02,.14,(43,55),70)
[n('piz',a,.12,(43,55),80) for a in(38.75,39.25,39.75)];n('fag',40.62,.12,48,56);n('trem',40.75,1.3,(62,65,68),34);n('fag',42.24,.12,55,88);n('fag',42.40,.14,54,80)
# 16 everybody: the tune, and cha-cha-cha
T=42.62;groove(T,45.55,(C_,G7),92);mel('mar',T,M1,100);mel('trp',T,M1,84,-12);mel('flt',T,M1,76);mel('pic',T,M1,50);mel('mar',T+16*U,((0,77),(1,77),(2,77)),100);mel('trp',T+16*U,((0,77),(1,77),(2,77)),88,-12);mel('flt',T+16*U,((0,77),(1,77),(2,77)),78)
n('slow',T,2.48,(72,76,79),62);n('horn',T,2.48,(60,64),58);n('slow',T+2.48,.48,(71,74,77),66);n('timp',T,.3,36,84)
for j in(0,1,2):
    t=46.44+j*U;d=.11 if j<2 else .50;n('trp',t,d,(67,72,76,79),100);n('tbn',t,d,(48,55,60),100);n('timp',t,.3,36,104);n('bass',t,d,(36,),110);n('mar',t,d,(72,79,84),104);n('slow',t,d,(72,76,79,84),86);n('piz',t,.1,(48,60,72),96)
n('glk',46.75,.4,(84,96),60)
