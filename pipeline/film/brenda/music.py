# MORNING (after Grieg's 'Morning Mood', 1875, public domain; own arrangement). The tune starts every New Year and breaks off every time; it only gets to its end when the sun really comes up.
IN.update(tub=58,pic=72,acc=21,mbx=10,solo=40,vcl=42,mar=12,uke=24,trp=56,whi=78,ocr=79);[EV.setdefault(k,[]) for k in IN]
B1=((0,83),(1,80),(2,78),(3,76),(4,78),(5,80));B2=((0,83),(1,80),(2,78),(3,76),(4,78,.5),(4.5,80,.5),(5,78,.5),(5.5,80,.5));B3=((0,83),(1,80),(2,83),(3,85),(4,80),(5,85));B4=((0,83),(1,80),(2,78),(3,76,2.6))
def mel(i,t0,q,seq,v,tr=0,leg=1.0,mi=False):
    for e in seq:o,p=e[:2];d=e[2] if len(e)>2 else 1;p=p-1 if mi and p%12==8 else p;n(i,t0+o*q,d*q*leg,p+tr,v+(8 if o in(0,3) else 0))
E_,A_,B7,CM=(40,(64,68,71)),(45,(64,69,73)),(47,(63,66,69)),(49,(64,68,73))
# hook: flute, harp, strings; a real sunrise
q=.298
for k,c in enumerate((E_,E_,CM)):t=.04+k*6*q;d=6*q if k<2 else 5.30-t;n('slow',t,d,c[1],58);n('cel',t,d,c[0]+0,60);n('horn',t,d,c[1][0]-12,38);arp('harp',t,(c[0]+12,*c[1],c[1][0]+12,c[1][1]+12),q,1.0,54)
mel('flt',.04,q,B1,92);mel('flt',.04+6*q,q,B2,92);mel('flt',.04+12*q,q,B3[:5],90);mel('obo',.04+6*q,q,B2,48,-12);mel('glk',.04,q,B1[:1],36)
# Brenda turns round
n('piz',5.54,.1,(40,52),88);n('piz',5.70,.1,(47,59),80);n('fag',5.54,.14,40,92);n('fag',5.72,.14,47,88);n('fag',6.52,.13,52,80);n('fag',6.62,.10,51,60)
# lunch: the tune on ukulele and tin whistle, much too cheerful
q=.133;mel('whi',6.80,q,B1,84);mel('uke',6.80,q,B1,92,-12);mel('whi',6.80+6*q,q,B2[:4],82)
for k in range(4):n('bass',6.80+k*3*q,q*1.4,(40,47,40,47)[k],92);n('uke',6.80+k*3*q+q,.12,(64,68,71),78);n('uke',6.80+k*3*q+2*q,.12,(64,68,71),70)
n('fag',8.28,.16,47,80);n('fag',8.42,.10,46,70)
# my alarm
for k in range(4):n('piz',8.62+k*.155,.08,(52,54,56,58)[k],58+5*k)
n('tub',10.93,.30,28,96);n('timp',10.93,.3,40,84)
q=.20;mel('fag',11.30,q,B1[:4],72,-36+0)
# his alarm: a music box, wound up wrong
q=.145;mel('mbx',12.18,q,B1,70);n('piz',12.18,.1,40,60)
# six in the evening: minor, bassoon and celesta, an owl's hour
q=.175;mel('fag',13.24,q,B1,90,-24,1,True);mel('cele',13.24,q,B1,64,0,1,True);n('trem',13.24,1.35,(64,67,71),50);n('cel',13.24,1.35,(28,40),62);n('piz',14.42,.12,(40,52),84);n('piz',14.60,.10,(35,47),74)
# the flask: slow piano and a cello
q=.40
for k,(t,c) in enumerate(((14.95,E_),(17.35,A_),(19.1,CM),(20.55,B7))):d=(2.4,1.75,1.45,.95)[k];n('slow',t,d,c[1],34);n('cel',t,d,c[0],38)
mel('pno',14.95,q,B1,56,-12);mel('vcl',17.35,.29,B1,60,-24);mel('pno',19.1,.29,((0,83),(1,80),(2,83),(3,85),(4,80)),48,-12);n('pno',21.02,1.0,78,42)
n('pno',22.05,.8,71,24)
# Memopai
q=.222
for k,c in enumerate((E_,A_,E_,B7)):
    t=22.76+k*6*q
    if t>28.1:continue
    n('piz',t,.2,c[0],66);n('piz',t+3*q,.2,c[0]+7,58);arp('harp',t,(*c[1],c[1][1]+12,c[1][2],c[1][1]),q,.6,48);n('slow',t,6*q,c[1],34)
mel('cla',22.76,q,B1,66,-12);mel('cla',22.76+6*q,q,((0,85),(1,81),(2,80),(3,78),(4,80),(5,81)),62,-12);mel('cla',22.76+12*q,q,B2,66,-12);mel('cele',22.76+18*q,q,((0,83),(1,81),(2,78),(3,75),(4,78),(5,81)),52)
for k in range(5):n('piz',28.45+k*.13,.09,(59,61,63,64,66)[k],52+6*k)
for k,p in enumerate((76,80,83,88)):n('cele',29.20+k*.07,.7,p,66);n('harp',30.12+k*.06,.7,p+4,60)
n('trem',30.15,1.25,(59,63,66,69),58);n('piz',30.52,.12,(64,76),88);n('piz',30.70,.12,(68,80),90);[n('harp',30.9+k*.045,.4,p,56+3*k) for k,p in enumerate((59,63,66,69,71,75,78,81,83))]
# the sun: a long low E, the horns climb, and then everybody
n('cel',31.40,1.75,(28,40),74);n('bass',31.40,1.75,28,80);n('slow',31.40,1.75,(52,59,64),46);n('horn',31.75,.45,52,56);n('horn',32.15,.45,59,66);n('horn',32.55,.62,64,78);[n('timp',31.6+k*.0625,.06,40,24+3*k) for k in range(24)];n('trem',32.0,1.15,(64,68,71,76),62);[n('harp',32.75+k*.036,.5,p,66+2*k) for k,p in enumerate((52,56,59,64,68,71,76,80,83,88))]
q=.268;T=33.16
for k,c in enumerate((E_,)):n('timp',T,.5,40,104);n('bass',T,6*q,c[0]-12,100);n('cel',T,6*q,(c[0],c[0]+12),92);n('horn',T,6*q,c[1],88);n('slow',T,6*q,[x+12 for x in c[1]],86);n('cho',T,6*q,[x+12 for x in c[1]],78);arp('harp',T,(52,56,59,64,68,71),q,1,64)
c=A_;t=T+6*q;d=35.60-t;n('bass',t,d,33,92);n('cel',t,d,(45,57),84);n('horn',t,d,c[1],80);n('slow',t,d,[x+12 for x in c[1]],80);n('cho',t,d,[x+12 for x in c[1]],70);n('timp',t,.4,45,80)
for i,v,tr in(('vln',106,0),('flt',92,0),('trp',74,-12),('glk',44,0),('pic',60,0)):mel(i,T,q,B1,v,tr);mel(i,T+6*q,q,B3[:3],v-6,tr)
# Brenda sleeps
q=.235;mel('fag',36.55,q,B1,64,-36);n('piz',36.55,.15,40,50);n('piz',36.55+3*q,.15,35,46)
# tonight: celesta and harp, a warm bed of strings
q=.30
for k,c in enumerate((E_,A_)):t=38.26+k*6*q;d=1.8 if k==0 else 1.55;n('slow',t,d,c[1],46);n('cel',t,d,c[0],46);arp('harp',t,(*c[1],c[1][1]+12,c[1][2],c[1][1]),q,.8,46)
mel('mbx',38.26,q,B1,66);mel('mbx',38.26+6*q,q,((0,85),(1,81)),58);n('piz',40.62,.14,(40,52,64),88);n('glk',40.64,.8,(88,95),52);n('fag',40.64,.16,40,78)
# midnight: the whole tune, to the very end
q=.232;T=41.80
for k,c in enumerate((E_,E_)):
    t=T+k*6*q;n('timp',t,.4,40,100);n('bass',t,3*q,c[0]-12,100);n('bass',t+3*q,3*q,c[0]-5,88);n('tub',t,2*q,c[0],80);n('cel',t,6*q,(c[0],c[0]+12),86);n('horn',t,6*q,c[1],84);n('slow',t,6*q,[x+12 for x in c[1]],82);n('cho',t,6*q,[x+12 for x in c[1]],74);arp('harp',t,(52,56,59,64,68,71),q,.8,60)
for i,v,tr in(('vln',104,0),('flt',90,0),('trp',76,-12),('glk',44,0),('pic',58,0)):mel(i,T,q,B1,v,tr);mel(i,T+6*q,q,B2,v,tr);mel(i,T+12*q,q,B4[:3],v,tr)
c=B7;t=T+12*q;n('bass',t,3*q,35,96);n('cel',t,3*q,(47,59),84);n('horn',t,3*q,c[1],80);n('slow',t,3*q,[x+12 for x in c[1]],80);n('timp',t,.4,47,88)
T=T+15*q;arp('harp',T-.25,(40,47,52,56,59,64,68,71,76,80,83,88),.04,1.0,68)
for i,p,v in(('slow',(64,71,76,80),84),('cel',(28,40,52),88),('cho',(64,68,71,76),76),('bass',(28,),100),('timp',(40,),104),('horn',(52,59,64,68),84),('vln',(76,88),92),('trp',(64,71),74),('glk',(88,),52)):n(i,T,1.05,p,v)
