# THE ROUND. 'Frere Jacques' (traditional, 18th century) is a canon: everybody plays the same thing at a different time. Four rooms, four phrases, four instruments; when all clocks say six, everybody finally plays it together.
IN.update(tub=58,pic=72,acc=21,mbx=10,solo=40,vcl=42,mar=12,uke=24,trp=56,mut=59,tbn=57,vib=11,sax=66,hps=6,tbl=14,xyl=13);[EV.setdefault(k,[]) for k in IN]
PA=((0,65,1),(1,67,1),(2,69,1),(3,65,1));PB=((0,69,1),(1,70,1),(2,72,2));PC=((0,72,.5),(.5,74,.5),(1,72,.5),(1.5,70,.5),(2,69,1),(3,65,1));PD=((0,65,1),(1,60,1),(2,65,2))
def fj(i,t0,q,ph,v,tr=0,leg=.88,t1=99):
    for o,p,d in ph:
        t=t0+o*q
        if t<t1-.03:n(i,t,min(d*q*leg,t1-t),p+tr,v+(6 if o%2==0 else 0))
def oom(t0,t1,q,v,tr=0,hi='uke',lo='tub',c=(57,60,65)):
    k=0
    while t0+k*q<t1-.05:
        t=t0+k*q;n(lo,t,q*.42,(41 if k%2==0 else 36)+tr,v+10);n('bass',t,q*.5,(41 if k%2==0 else 36)+tr,v+6);n(hi,t+q/2,q*.34,tuple(p+tr for p in c),v-4);n('piz',t+q/2,q*.3,tuple(p+tr+12 for p in c[:2]),v-22);k+=1
Q=.285
# 0 the house: one phrase for every room
n('cla',.04,.16,65,58);n('tub',.04,.2,29,60)
T=.50;oom(T,4.50,Q,74);fj('cla',T,Q,PA,92);fj('flt',T,Q,PA,70,12)
T=.50+3.85*Q;fj('hps',T,Q,PB,112);fj('hps',T,Q,PB,92,12);fj('obo',T,Q,PB,70)
T=.50+7.3*Q;fj('sax',T,Q,PC,74,0);fj('vib',T,Q,PC,80,12);fj('uke',T,Q,PC,70,0)
T=.50+10.9*Q;fj('mbx',T,Q,PD,104,12);fj('cele',T,Q,PD,92,12);fj('glk',T,Q,PD,60,12);n('slow',T,1.0,(65,69,72),40)
# 1 the clock goes back: the tune runs backwards
for k,p in enumerate((65,69,67,65,64,62,60)):n('cla',4.84+k*.165,.14,p,70);n('fag',4.84+k*.165,.14,p-24,72);n('piz',4.84+k*.165,.12,p-12,62)
n('hps',6.02,.5,(60,65),84);n('tub',6.02,.3,29,76);n('glk',6.02,.6,89,54)
# 2 the oven: three guesses and a shrug
for t,p in((6.95,62),(7.38,63),(7.82,64)):n('fag',t+.06,.16,p-12,84);n('piz',t+.06,.14,(p-12,p),70);n('mut',t+.06,.14,p,54)
n('fag',8.28,.14,53,84);n('fag',8.42,.14,52,80);n('fag',8.56,.16,48,84);n('piz',8.56,.14,(36,48),74)
# 3 the living room goes back, twice: the same bar, a step lower each time
T=8.95;fj('acc',T,.235,PB,88,0);fj('sax',T,.235,PB,50,0);oom(T,T+.94,.235,64)
T=10.42;fj('acc',T,.235,PB,90,-2);fj('vib',T,.235,PB,66,-2);oom(T,T+.94,.235,66,-2);n('fag',11.34,.2,46,74)
# 4 always six: the music box is stuck on one note; 5 love
for k in range(4):n('mbx',11.66+k*.5,.5,77,80);n('fag',11.91+k*.5,.14,41,40)
T=13.55;q=.50
fj('solo',T,q,PA,64,0,1.02);fj('vcl',T,q,((0,53,2),(2,50,2)),62,0,1.0);n('harp',T,.8,(53,57,60,65,69,72),50);n('slow',T,2.0,(60,65,69),42);n('mbx',T+1,.6,81,44);n('mbx',T+1.5,.6,77,44);n('solo',T+2.0,.5,74,62);n('slow',T+2.0,.5,(62,65,70),42)
# 6 7 8 three dinners: a canon with one voice, two voices, three voices, a step higher every time
q=.245
T=16.10;oom(T,18.3,q,62,0);fj('cla',T,q,PA,80);fj('cla',T+4*q,q,PB,82);n('cla',T+8*q,.2,77,76)
T=18.40;oom(T,20.7,q,66,2);fj('cla',T,q,PA,76,2);fj('cla',T+4*q,q,PB,78,2);fj('hps',T+2*q,q,PA,94,14);fj('hps',T+6*q,q,PB,92,14,t1=20.7)
T=20.82;oom(T,23.2,q,70,4);fj('cla',T,q,PA,74,4);fj('cla',T+4*q,q,PB,76,4);fj('hps',T+2*q,q,PA,86,16);fj('hps',T+6*q,q,PB,86,16,t1=23.2);fj('sax',T+4*q,q,PA,70,4);fj('trp',T+6*q,q,PA,64,4,t1=23.2);fj('pic',T+4*q,q,PC,52,16)
# 9 the vet: on tiptoe; One! One! One!
for k,p in enumerate((41,48,41,48,40,48,40)):n('piz',23.42+k*.30,.2,(p,p+12),72);n('fag',23.42+k*.30,.12,p+12,54) if k%2==0 else None
n('cla',24.6,.14,68,54);n('cla',24.9,.3,67,52)
for t,p in((25.76,(53,60,65)),(25.98,(57,65,69)),(26.20,(60,69,72))):n('trp',t,.14,tuple(x for x in p),92);n('tbn',t,.14,tuple(x-12 for x in p[:2]),88);n('piz',t,.14,p,84);n('tub',t,.14,p[0]-24,86)
# 10 silence, then two small notes for a guilty dog
n('fag',28.74,.20,56,54);n('fag',29.02,.55,53,52);n('mbx',29.62,.8,77,34)
# 11 Memopai: the wheels start to turn
q=.285;T=30.32;oom(T,33.35,q,44,hi='vib',lo='cel');fj('vib',T,q,PA,84,0);fj('vib',T+4*q,q,PB,84,0);fj('vib',T+8*q,q,PC,84,0,t1=33.4);fj('cla',T,q,PA,42,-12);fj('cla',T+4*q,q,PB,42,-12);n('slow',T,3.0,(65,69,72),30);n('glk',32.55,.5,84,50);n('glk',32.98,.5,(84,89),56)
# 12 the dog has understood
[n(i,33.64,.18,p,86) for i,p in(('tbn',(44,50)),('fag',(38,44)),('piz',(38,50,56)))];n('trem',33.66,.95,(56,62,65),34);n('fag',34.18,.16,47,62);n('fag',34.36,.28,46,62)
# 13 ping
n('vcl',34.74,.8,(41,),48);n('slow',34.74,.8,(60,65),28);[n('cele',35.56+k*.11,.7,p,86) for k,p in enumerate((77,81,84))]
# 14 the oven: a polka that fights with the buttons
q=.155;T=36.05;fj('xyl',T,q,PC,104,0);fj('pic',T,q,PC,62,0);fj('fag',T,q,PC,80,-24);oom(T,36.8,q,76)
[n(i,36.86,.5,p,92) for i,p in(('glk',(84,89)),('tbl',(65,77)),('trp',(65,69,72)),('tub',29),('piz',(41,53)))];n('fag',37.16,.12,48,66);n('fag',37.28,.14,41,70)
# 15 six o'clock, everywhere: bells
[n(i,37.52,.85,p,96) for i,p in(('tbl',(53,65)),('mbx',(77,89)),('hps',(53,60,65,77)),('horn',(53,60)),('slow',(65,69,72,77)),('cel',(41,53)))];n('timp',37.52,.4,41,92);[n('tbl',37.52+k*.30,.6,65,84) for k in(1,2)]
# 16 all together now, in the same bar at last
q=.245;T=38.46
for ph,o in((PA,0),(PB,4)):
    for i,v,tr in(('cla',84,0),('hps',84,12),('sax',62,0),('trp',84,0),('flt',74,12),('vln',66,12),('tbn',76,-12),('xyl',60,12),('mbx',60,12)):fj(i,T+o*q,q,ph,v,tr,t1=40.48)
oom(T,40.40,q,92);n('horn',T,.95,(60,65),62);n('horn',T+4*q,.9,(62,65),62);n('timp',T,.3,41,90);n('timp',T+4*q,.3,46,86);n('glk',39.57,.5,(89,93),54)
n('fag',40.52,.14,48,50);n('piz',40.86,.3,65,60);n('mbx',40.86,.7,77,66);n('mbx',41.20,.6,72,46)
# 17 the bedroom: the tune, slowly, on his own clock
q=.46;T=41.64;fj('mbx',T,q,PA,70,12,1.4);fj('solo',T,q,PA,54,0,1.02);fj('vcl',T,q,((0,53,2),(2,48,2)),56);n('slow',T,1.9,(60,65,69),36)
# 18 your oven: the round starts again, then the bells
q=.212;T=43.72;oom(T,45.5,q,62);fj('cla',T,q,PA,76);fj('flt',T,q,PA,56,12);fj('hps',T+2*q,q,PA,80,12);fj('cla',T+4*q,q,PB,78);fj('hps',T+6*q,q,PB,80,12,t1=45.5)
T=45.62;q=.285;fj('trp',T,q,PD,84,0);fj('trp',T,q,PD,74,4);fj('tbn',T,q,PD,78,-12);fj('tbl',T,q,PD,92,0);fj('glk',T,q,PD,60,24);fj('vln',T,q,PD,66,12);[n('tub',T+k*2*q,q,(29,24,29,24)[k],88) for k in range(4)];n('timp',T,.3,41,94);n('timp',T+2*q,.3,41,80)
T=45.62+4*q;fj('trp',T,q,PD,86,0);fj('trp',T,q,PD,76,4);fj('tbn',T,q,PD,78,-12);fj('tbl',T,q,PD,96,0);fj('glk',T,q,PD,62,24);fj('vln',T,q,PD,68,12);n('slow',T,1.9,(65,69,72,77),58);n('horn',T,1.9,(60,65),58);n('cel',T,1.9,(41,53),62);arp('harp',T+2*q,(53,57,60,65,69,72,77,81,84,89),.045,1.1,62);n('timp',T+2*q,.5,41,92)
n('mbx',48.05,.7,77,60);n('piz',48.32,.2,(41,53,65,77),88);n('tub',48.32,.2,29,90);n('timp',48.32,.3,41,84)
