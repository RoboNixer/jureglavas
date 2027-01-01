# RUNG BY RUNG. A hornpipe in D for a captain on a roof: the tune climbs the ladder D E F# G A B and never gets to the top D, until there are two of them up there.
IN.update(nyl=24,acc=21,con=23,whi=78,tub=58,uke=24,mar=12,vcl=42,solo=40,pic=72,trp=56,xyl=13,mbx=10,vib=11,fid=110);[EV.setdefault(k,[]) for k in IN]
CH=dict(D=(38,(57,62,66)),G=(43,(59,62,67)),A=(45,(57,61,64)),A7=(33,(55,61,64)),Bm=(47,(59,62,66)),Em=(40,(59,64,67)),Gm=(43,(58,62,67)),Dm=(38,(57,62,65)),Bb=(46,(58,62,65)),F=(41,(57,60,65)))
e_=.170
def jig(t0,e,seq,v=62,t1=99,hi='acc',ba='piz',nyl=True):   # 6/8: bass on 1 and 4, chords on 3 and 6
    for i,c in enumerate(seq):
        b,ch=CH[c];T=t0+i*6*e
        for o,p in((0,b),(3,b+7 if b<43 else b-5)):
            if T+o*e<t1-.05:n(ba,T+o*e,e*1.6,p,v+14);n('bass',T+o*e,e*1.5,p,v)
        for o in(2,5):
            if T+o*e<t1-.05:n(hi,T+o*e,e*.7,ch,v-8);nyl and n('nyl',T+o*e,e*.9,ch,v-2)
def mel(i,t0,q,ph,v,tr=0,leg=.9,t1=99):
    for o,p,d in ph:
        t=t0+o*q
        if t<t1-.03:n(i,t,min(d*q*leg,t1-t),p+tr,v+(6 if o%3==0 else 0))
R1=((0,74,2),(2,74,1),(3,76,2),(5,78,1),(6,79,2),(8,81,1),(9,83,2.6))            # six rungs up, and there it stops
R2=((0,83,1),(1,81,1),(2,79,1),(3,81,2),(5,78,1),(6,76,1),(7,78,1),(8,79,1),(9,76,2.6))
R3=((0,74,1),(1,78,1),(2,81,1),(3,79,2),(5,76,1),(6,78,1),(7,76,1),(8,73,1),(9,74,2.6))
# 0 the roof, then the ladder next door
n('slow',0,2.3,(62,66,69),40);jig(.02,e_,('D','G','D','A'),64,3.95,'acc');mel('whi',.02,e_,R1,92,0);mel('con',.02,e_,R1,70,-12);mel('whi',.02+12*e_,e_,R2,90,0,t1=3.9);mel('con',.02+12*e_,e_,R2,68,-12,t1=3.9)
n('fag',3.98,.16,57,92);n('fag',4.20,.16,54,90);n('fag',4.42,.38,50,96);n('piz',4.42,.3,(38,50,54),86)
# 1 April: the ladder tiptoes away
jig(4.94,e_,('D','A'),58,6.45,'nyl',nyl=False);mel('cla',4.94,e_,R3,84,0,t1=6.4)
for k in range(8):n('piz',6.62+k*.245,.16,(62,61,60,59,58,57,56,55)[k],76+2*k);k%2 and n('fag',6.62+k*.245,.16,(62,61,60,59,58,57,56,55)[k]-12,86)
n('tub',8.60,.3,38,80);n('piz',8.60,.3,(38,50),84)
# 2 the phone: only the ring and a held breath
n('trem',8.9,1.45,(61,64,67),34);n('fag',10.02,.14,50,74);n('fag',10.20,.2,45,80)
# 3 up goes the bucket, a step higher each time
for k,(t,t1,tr) in enumerate(((10.46,11.48,0),(11.52,12.54,2),(12.58,13.58,4))):
    jig(t,.170,('D',),64+4*k,t1,'acc');[n('bass',t,.01,40,1)];mel('whi',t,.170,R1[:5],90,tr,t1=t1);mel('con',t,.170,R1[:5],66,tr-12,t1=t1);k and mel('pic',t,.170,R1[:5],60,tr+12,t1=t1)
# 4 what was it? the tune looks for its last note
n('harp',13.62,.4,74,60)
for t,p,i in((13.80,74,'cla'),(14.10,76,'cla'),(14.40,78,'cla'),(14.70,79,'cla'),(15.05,81,'cla'),(15.40,83,'cla')):n(i,t,.26,p,78);n('piz',t,.14,p-24,64)
n('cla',15.95,.18,82,76);n('cla',16.17,.18,83,78);n('cla',16.39,.18,82,76);n('fag',16.62,.22,47,90);n('piz',16.62,.2,(35,47),84);n('slow',13.7,2.9,(57,62),28)
# 5 6 June and October
jig(16.96,.163,('G','D'),68,18.95,'acc');mel('whi',16.96,.163,R2,92,0,t1=18.9);mel('con',16.96,.163,R2,70,-12,t1=18.9);[n('xyl',17.80+k*.11,.1,p,70) for k,p in enumerate((79,81,83,86,91))]
jig(19.04,.163,('Em','A'),70,20.55,'acc');mel('whi',19.04,.163,R3,90,0,t1=20.5);mel('trp',19.04,.163,R3,60,0,t1=20.5);mel('con',19.04,.163,R3,70,-12,t1=20.5)
# 7 the quiet part: one piano goes up the rungs, a cello finds out
for t,p,d in((21.72,62,1.2),(22.42,74,1.2),(22.85,76,1.0),(23.28,78,1.0),(23.72,79,1.4)):n('pno',t,d*1.3,p,52)
n('slow',22.4,1.9,(57,62,66),28)
for t,c,p in((24.24,'G',81),(24.88,'Gm',82),(25.50,'D',81)):
    b,ch=CH[c];n('slow',t,.72 if t<25 else 1.4,ch,38);n('vcl',t,.72 if t<25 else 1.4,b,46);n('pno',t,1.4,(ch[0],ch[2],p),52)
n('solo',24.24,.62,83,66);n('solo',24.88,.62,82,66);n('solo',25.50,1.6,81,68);n('pno',26.45,1.4,78,46);n('pno',26.95,1.8,76,44);n('pno',27.5,1.6,(50,57,64),34)
# 8 Memopai: the bass starts to walk again
e2=.166;jig(28.50,e2,('D','G','D','A','D'),48,33.1,'nyl','piz',False);mel('vib',28.50,e2,R1,84,0);mel('vib',28.50+12*e2,e2,R2,84,0);mel('mar',28.50+12*e2,e2,R2,64,0);n('slow',28.5,4.4,(57,62,66),28);n('glk',31.60,.5,86,50);n('glk',32.20,.6,(86,90),56);n('whi',32.52,.5,78,60)
# 9 ping
n('trem',33.22,1.3,(62,66,69),32);n('vcl',33.22,1.3,38,44);[n('cele',33.86+k*.10,.8,p,84) for k,p in enumerate((78,81,86))];[n('timp',34.18+k*.05,.06,38,40+7*k) for k in range(7)]
# 10 rung by rung, everybody climbs
for k,(p,c) in enumerate(((74,'D'),(76,'A'),(78,'Bm'),(79,'G'),(81,'D'),(83,'G'))):
    t=34.58+k*.385;b,ch=CH[c];n('tub',t,.2,b-12 if b>40 else b,84);n('piz',t,.2,b,90);n('acc',t+.19,.12,ch,62);n('nyl',t+.19,.14,ch,70)
    for i,v in(('whi',88),('fid',66),('con',66)):n(i,t,.34,p-(12 if i=='con' else 0),v+k)
    n('slow',t,.4,ch,34+4*k);n('horn',t,.36,ch[:2],38+4*k)
# 11 five minutes: the tune waits, one rung from the top
n('slow',36.92,3.1,(59,62,67),38);n('vcl',36.92,3.1,43,44);mel('cla',37.05,.20,((0,83,1.4),(2,83,1),(3,81,2),(5,79,1),(6,81,2.4)),74);n('piz',38.5,.3,(45,57,61),60);mel('cla',38.95,.20,((0,79,1),(1,78,1),(2,76,2.5)),72);n('fag',39.95,.25,45,66)
# 12 the second chair
for k,p in enumerate((74,76,78,79,81,83)):n('mbx',40.34+k*.33,1.0,p,70)
n('slow',40.28,2.4,(59,62,66),36);n('vcl',40.28,2.4,47,46);n('solo',41.70,.95,83,64)
for t,c,d in((42.70,'G',.28),(42.98,'Em',.28),(43.26,'A',1.2)):b,ch=CH[c];n('slow',t,d+.1,ch,50);n('vln',t,d+.1,[x+12 for x in ch],44);n('cel',t,d+.1,b,54);n('harp',t,.8,(ch[0],ch[1]+12,ch[2]+12),60)
for k in range(8):n('harp',43.66+k*.09,.7,(69,73,76,79,81,85,88,91)[k],54+3*k)
n('timp',43.9,.1,45,40);[n('timp',43.95+k*.06,.07,45,38+5*k) for k in range(8)]
# 14 the top of the ladder
[n(i,44.46,1.0,p,92) for i,p in(('trp',(62,66,69)),('glk',86),('timp',38),('tub',26),('vln',(78,86)),('horn',(57,62)),('whi',86),('bell',74))]
e3=.172;jig(44.48,e3,('D','G','D','A'),72,48.15,'acc');T4=((0,86,3),(3,85,1),(4,83,1),(5,81,1),(6,83,2),(8,79,1),(9,83,2.6));mel('whi',44.48,e3,T4,92);mel('vln',44.48,e3,T4,76,0);mel('fid',44.48,e3,T4,56,-12);mel('con',44.48,e3,T4,66,-12);n('slow',44.48,4.0,(62,66,69),46);n('vcl',44.48,2.0,38,54);n('vcl',46.5,1.7,45,54)
T5=((0,81,1),(1,78,1),(2,81,1),(3,86,2),(5,83,1),(6,81,1),(7,79,1),(8,76,1),(9,74,2));mel('whi',44.48+12*e3,e3,T5,90);mel('vln',44.48+12*e3,e3,T5,74);mel('fid',44.48+12*e3,e3,T5,54,-12);mel('con',44.48+12*e3,e3,T5,64,-12)
# and there it goes again
for k in range(7):n('piz',48.55+k*.215,.15,(62,61,60,59,58,57,56)[k],78);k%2==0 and n('fag',48.55+k*.215,.16,(62,61,60,59,58,57,56)[k]-12,88)
n('cla',50.05,.14,76,78);n('cla',50.22,.14,73,78);[n(i,50.42,.5,p,92) for i,p in(('piz',(38,50,54)),('glk',86),('tub',26),('acc',(62,66,69)),('whi',86))]
