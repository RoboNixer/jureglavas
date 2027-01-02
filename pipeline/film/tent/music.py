# ONE TENT. Rain, a sulky bassoon; then a folk tune on guitar and ukulele that Tom's message sets off; the whole campfire band plays on Saturday.
IN.update(nyl=25,acc=21,con=23,whi=78,tub=58,uke=24,mar=12,vcl=42,solo=40,pic=72,trp=56,xyl=13,mbx=10,vib=11,fid=110,bjo=105);[EV.setdefault(k,[]) for k in IN]
CH=dict(G=(43,(59,62,67)),C=(48,(60,64,67)),D=(38,(57,62,66)),Em=(40,(59,64,67)),Am=(45,(60,64,69)))
def strum(t0,q,seq,v=62,t1=99,ba='bass'):   # folk: bass, strum, strum-strum
    for i,c in enumerate(seq):
        b,ch=CH[c];T=t0+i*4*q
        for o,p in((0,b),(2,b+7 if b<43 else b-5)):
            if T+o*q<t1-.05:n('bass',T+o*q,q*1.6,p,v+18);n('piz',T+o*q,q,p+(12 if p<41 else 0),v)
        for o,k in((1,1),(1.5,.7),(3,1),(3.5,.75)):
            if T+o*q<t1-.05:
                for z,p in enumerate((ch[0]-12+12,ch[1],ch[2],ch[0]+12)):n('nyl',T+o*q+z*.008,q*.8,p,int((v+8)*k));n('uke',T+o*q+z*.006,q*.5,p+12,int((v-16)*k))
def mel(i,t0,q,ph,v,tr=0,leg=.92,t1=99):
    for o,p,d in ph:
        t=t0+o*q
        if t<t1-.03:n(i,t,min(d*q*leg,t1-t),p+tr,v+(6 if o%2==0 else 0))
# rain: four friends, zero tents
n('slow',0,2.4,(52,59,64),40);n('vcl',0,2.4,40,54);n('tub',.05,.4,40,80)
for t,p,d in((.05,64,.3),(.42,62,.3),(.80,60,.3),(1.18,59,.7)):n('fag',t,d,p-12,94);n('cla',t,d,p,60)
n('piz',1.95,.3,(40,52),90);n('tub',1.95,.3,40,84)
# the idea: the camera takes off
n('trem',2.5,1.7,(62,66,69),46);n('slow',2.5,2.0,(57,62,66),44)
for k in range(18):n('harp',2.9+k*.075,.6,(50,54,57,62,66,69,74,78,81,86,81,86,90,86,90,93,90,98)[k],48+2*k)
for k in range(10):n('timp',3.6+k*.07,.08,38,34+7*k)
# text it: the band starts small
q=.25;n('glk',4.40,.7,(86,91),66);strum(4.42,q,('G','C','G','D','G'),44,9.0)
mel('vib',4.42,q,((2,74,1),(3,79,1),(4,76,1.5),(6,79,1),(7,76,1),(8,74,2),(10,71,1),(11,74,1),(12,69,2.4),(16,74,1),(17,76,1)),78,t1=9)
n('glk',T_C1,.5,86,56);n('glk',T_C2,.7,(86,91),66)
# Friday
n('slow',9.05,1.0,(57,60,62),40);n('trem',9.2,.85,(66,69,72),44);[n('cele',T_PING+k*.10,.9,p,96) for k,p in enumerate((79,83,86))]
for k in range(9):n('timp',T_PING+.30+k*.075,.08,38,44+7*k)
[n('harp',T_PING+.45+k*.06,.5,p,58+4*k) for k,p in enumerate((62,66,69,74,78,81,86,90))]
# Saturday: everybody
q=.235;T=T_SAT;[n(i,T,1.0,p,v) for i,p,v in(('timp',43,100),('glk',(91,95),76),('tub',31,92),('trp',(62,67,71),80),('bell',67,70))]
strum(T+.01,q,('G','C','G','D','Em','C'),72,16.3);A=((0,79,1),(1,83,1),(2,86,2),(4,84,1),(5,83,1),(6,84,1),(7,79,1),(8,83,1.5),(9.5,81,.5),(10,79,1),(11,76,1),(12,81,3),(16,79,1),(17,83,1),(18,86,2),(20,88,1),(21,86,1))
for i,v,tr in(('fid',66,0),('vln',86,0),('whi',86,0),('acc',76,-12),('con',74,-12),('horn',56,-24)):mel(i,T+.01,q,A,v,tr,t1=16.25)
n('slow',T,2.0,(59,62,67),54);n('slow',T+1.9,2.0,(59,62,67),48);n('slow',T+3.8,1.4,(59,64,67),48);n('vcl',T,1.9,43,64);n('vcl',T+1.9,1.9,43,60);n('vcl',T+3.8,1.4,40,60)
[n(i,16.28,.7,p,96) for i,p in(('piz',(43,55,59,62)),('tub',31),('glk',(91,95)),('acc',(59,62,67)),('whi',91),('vln',(79,83)),('timp',43),('nyl',(55,59,62,67)))]
