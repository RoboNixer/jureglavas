# HERS, GERALD'S... A holiday waltz in C with a little call of three notes: E (hers), G (Gerald's)... and the third one, the high C, is always missing. Until there are three of them.
IN.update(nyl=24,acc=21,con=23,whi=78,tub=58,uke=24,mar=12,vcl=42,solo=40,pic=72,trp=56,xyl=13,mbx=10,vib=11,fid=110,std=114,shk=75,mut=59);[EV.setdefault(k,[]) for k in IN]
CH=dict(C=(36,(60,64,67)),F=(41,(60,65,69)),G=(43,(59,62,67)),G7=(43,(59,62,65)),Am=(45,(60,64,69)),Dm=(38,(57,62,65)),E=(40,(59,64,68)),Fm=(41,(60,65,68)),Em=(40,(59,64,67)),Ddb=(38,(57,62,66)),Eb=(39,(58,63,67)),D=(38,(57,62,66)),A=(45,(61,64,69)),Bb=(46,(58,62,65)))
def jig(t0,e,seq,v=62,t1=99,hi='nyl',ba='piz',man=True):   # tarantella: bass on 1 and 4, mandolin chords between
    for i,c in enumerate(seq):
        b,ch=CH[c];T=t0+i*6*e
        for o,p in((0,b),(3,b+7 if b<43 else b-5)):
            if T+o*e<t1-.05:n(ba,T+o*e,e*1.6,p+(12 if p<38 else 0),v+14);n('bass',T+o*e,e*1.5,p,v)
        for o in(1,2,4,5):
            if T+o*e<t1-.05:n(hi,T+o*e,e*.6,ch,v-10+(6 if o in(2,5) else 0));man and n('uke',T+o*e,e*.5,[x+12 for x in ch],v-20)
def mel(i,t0,q,ph,v,tr=0,leg=.9,t1=99):
    for o,p,d in ph:
        t=t0+o*q
        if t<t1-.03:n(i,t,min(d*q*leg,t1-t),p+tr,v+(6 if o%3==0 else 0))
def mando(t0,q,ph,v,tr=0,t1=99):   # a mandolin: every long note is a tremolo
    for o,p,d in ph:
        t=t0+o*q;L=min(d*q*.95,t1-t);k=max(1,int(L/.062))
        if t<t1-.04:
            for z in range(k):n('nyl',t+z*.062,.07,p+tr,v-(0 if z==0 else 16)+4*(z%2));z%2==0 and n('harp',t+z*.062,.08,p+tr,v-42)
M1=((0,76,2),(2,77,1),(3,79,2),(5,76,1),(6,81,2),(8,79,1),(9,76,2.6))
M2=((0,74,2),(2,76,1),(3,77,2),(5,74,1),(6,79,1),(7,77,1),(8,76,1),(9,74,2.6))
M3=((0,76,1),(1,79,1),(2,84,1),(3,83,1),(4,84,1),(5,81,1),(6,79,1),(7,77,1),(8,74,1),(9,72,2.6))
def call(i,t,v,three=False,st=.22,tr=0):   # hers, Gerald's, (and mine)
    n(i,t,.20,76+tr,v);n(i,t+st,.20,79+tr,v+4);three and n(i,t+2*st,.7,84+tr,v+10)
e_=.160
# 0 1 2 the world
jig(.02,e_,('C','F','G7','C'),64,4.15);mando(.04,e_,M1,92);mel('acc',.04,e_,M1,70,-12);mando(.04+12*e_,e_,M2,90,0,2.10+1.9);mel('acc',.04+12*e_,e_,M2,70,-12,t1=3.98);[n(i,.02,.5,p,80) for i,p in(('glk',88),('tub',36))]
# 3 4 two tickets; the phone: light, a question
jig(4.22,.165,('F','G7'),48,6.5,man=False);call('cele',4.34,82);call('vib',5.9,70);mel('cla',4.34,.165,((3,81,2),(5,79,1),(6,77,1),(7,76,1),(8,74,2)),64)
jig(6.58,.165,('C','Am','Dm'),50,9.2,man=False);mel('cla',6.60,.165,((0,79,1),(1,79,1),(2,84,2.4),(6,76,1),(7,76,1),(8,81,2)),74);n('fag',8.40,.16,55,84);n('fag',8.62,.16,53,82);n('fag',8.84,.34,50,88)
# 5 bed, in the dark
n('slow',9.28,.5,(57,62,65),30);n('vcl',9.28,1.5,38,40);[n('xyl',9.68+k*.045,.06,p,70) for k,p in enumerate((72,77,83,89))];n('trem',9.72,1.0,(65,68,71),48);n('piz',10.45,.25,(43,55),84)
# 6 so she took Gerald: a small pompous entrance
mel('fag',10.90,.17,((0,48,1),(1,52,1),(2,55,1),(3,60,2)),92);n('tub',10.90,.2,36,84);n('tub',11.41,.3,43,86);n('piz',T_CL:=11.72,.3,(48,60,64),96);n('glk',11.74,.5,91,60);call('cele',12.02,72,st=.17)
# 7 beach: steel drum and ukulele
jig(12.44,.154,('F',),66,13.32,'uke');mel('std',12.44,.154,((0,81,1),(1,84,1),(2,81,1),(3,79,1),(4,77,1),(5,79,1)),96);mel('vib',12.44,.154,((0,81,1),(1,84,1),(2,81,1),(3,79,1),(4,77,1),(5,79,1)),60)
# 8 pyramids: the same bar through an oboe in the sand
n('vcl',13.37,1.0,(38,45),64);[n('timp',13.38+k*.154,.1,38 if k%3==0 else 45,(70,40,52)[k%3]) for k in range(6)];mel('obo',13.38,.154,((0,81,1),(1,82,1),(2,81,1),(3,78,1),(4,75,1),(5,74,1.3)),104);mel('nyl',13.38,.154,((0,69,1),(1,70,1),(2,69,1),(3,66,1),(4,63,1),(5,62,1.3)),84)
# 9 10 in bed again, faster every time
n('vcl',14.42,1.2,38,38);[n('xyl',14.62+k*.04,.06,p,72) for k,p in enumerate((74,79,85,91))];n('trem',14.68,.95,(66,69,72),48);n('fag',15.30,.25,47,90)
[n('xyl',15.76+k*.035,.06,p,76) for k,p in enumerate((76,81,87,93))];n('trem',15.82,.85,(68,71,74),54);n('piz',16.30,.25,(40,52),88);n('fag',16.50,.24,40,96)
# 11 the photos
n('slow',16.80,2.1,(57,60,64),36);n('vcl',16.80,2.1,45,44);n('pno',17.0,1.5,76,44);n('pno',17.9,1.6,72,40)
# 12 13 14 three ice creams: two notes... and the third one, very softly, a minor chord under it
n('slow',18.92,1.3,(57,60,65),34);n('vcl',18.92,1.3,41,44);[n('pno',19.08+k*.30,1.2,p,50) for k,p in enumerate((76,79))]
n('pno',20.38,1.5,76,56);n('pno',20.86,1.6,79,58);n('slow',20.24,1.3,(60,64,67),32);n('vcl',20.24,1.3,36,42)
n('pno',21.76,2.4,(72,84),58);n('slow',21.62,2.1,(56,60,65),42);n('vcl',21.62,2.1,41,52);n('solo',22.5,1.15,84,58);n('pno',22.9,1.2,80,42)
# 15 just in case: nothing but one held note
n('pno',23.94,1.4,(60,67),40);n('solo',23.75,1.3,79,44)
# 16 Memopai: the mandolin tunes up again
e2=.168;jig(25.56,e2,('C','Am','F','G7'),48,30.0,man=False);mel('vib',25.58,e2,M1,80);mel('vib',25.58+12*e2,e2,M2,80);mel('mar',25.58+12*e2,e2,M2,62);n('slow',25.56,4.3,(60,64,67),26);n('glk',T_C1,.5,84,50);n('glk',T_C2,.6,(84,88),56)
# 17 ping: all three notes
n('trem',30.12,.5,(62,65,71),36);[n('cele',30.34+k*.11,.9,p,90) for k,p in enumerate((76,79,84))];[n('timp',30.60+k*.05,.06,43,44+8*k) for k in range(7)]
# 18 I'm coming
[n(i,30.96,.7,p,92) for i,p in(('trp',(60,64,67)),('timp',36),('tub',36),('glk',96),('bell',72))];jig(30.98,.165,('C','G7'),70,32.45);mando(31.0,.165,M3,92,0,32.45);mel('acc',31.0,.165,M3,76,-12,t1=32.45);mel('fid',31.0,.165,M3,52,t1=32.45)
# 19 20 the plane
jig(32.52,.163,('F','C'),66,34.38);mando(32.54,.163,((0,81,2),(2,81,1),(3,84,2),(5,81,1),(6,79,2),(8,76,1),(9,79,2.4)),92,0,34.38);mel('whi',32.54,.163,((0,81,2),(2,81,1),(3,84,2),(5,81,1),(6,79,2),(8,76,1),(9,79,2.4)),74,t1=34.38);n('slow',32.5,1.9,(60,65,69),36)
n('slow',34.44,1.6,(60,64,67),36);n('vcl',34.44,1.6,36,42);mel('mbx',34.50,.20,((0,76,1),(1,79,1),(3,76,1),(4,79,1),(6,74,1.4)),84);n('fag',35.55,.35,43,76)
# 21 22 Pisa again, and the hand that finds nothing
jig(36.08,.160,('C','F'),70,37.9);mando(36.10,.160,M1,96,0,37.9);mel('acc',36.10,.160,M1,78,-12,t1=37.9);mel('vln',36.10,.160,M1,62,t1=37.9);n('slow',36.08,1.2,(60,64,67),44)
n('trem',37.92,.72,(62,65,71),40);n('fag',38.02,.15,55,84);n('fag',38.26,.15,53,84)
# 23 Gerald ate it
mel('fag',38.84,.15,((0,48,1),(1,52,1),(2,55,1),(3,60,2)),104);n('tub',38.84,.2,36,96);n('tub',39.29,.3,48,96);n('xyl',39.30,.1,(84,91),80);n('cla',39.50,.16,84,70);n('piz',39.72,.2,(43,55),92)
# 24 the three of us: hers, Gerald's, and mine
[n(i,40.10,.8,p,84) for i,p in(('timp',36),('glk',96),('bell',72))];n('slow',40.08,5.0,(60,64,67),46);n('vcl',40.08,2.4,36,50);n('vcl',42.5,2.4,36,50);e3=.168
jig(40.10,e3,('C','F','G7','C'),62,44.2);mando(40.12,e3,M1,86);mel('vln',40.12,e3,M1,62);mel('acc',40.12,e3,M1,68,-12);mando(40.12+12*e3,e3,M3,90);mel('vln',40.12+12*e3,e3,M3,66);mel('acc',40.12+12*e3,e3,M3,72,-12)
call('cele',44.28,92,True,.20);call('nyl',44.28,92,True,.20);call('vln',44.28,60,True,.20);[n(i,44.68,.85,p,90) for i,p in(('piz',(48,60,64)),('tub',36),('glk',96),('acc',(60,64,67)),('harp',(72,76,79,84)))]
