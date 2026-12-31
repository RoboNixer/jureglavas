# O CHRISTMAS TREE (traditional), dressed up differently every month, in a room that gets emptier. The last two notes of the line are missing until the lock clicks.
IN.update(tub=58,pic=72,acc=21,mbx=10,solo=40,vcl=42,mar=12,stl=114,uke=24,trp=56,sax=66,cbl=11);[EV.setdefault(k,[]) for k in IN]
T1=((0,67,1),(1,72,.75),(1.75,72,.25),(2,72,1),(3,74,1),(4,76,.75),(4.75,76,.25),(5,76,1.5),(6.5,76,.5),(7,74,.5),(7.5,76,.5),(8,77,1),(9,71,1),(10,74,1),(11,72,1.7))
T2=((0,79,.5),(.5,79,.5),(1,76,1),(2,81,1.5),(3.5,79,.5),(4,79,.5),(4.5,77,.5),(5,77,1),(6,77,.5),(6.5,77,.5),(7,74,1),(8,79,1.5),(9.5,77,.5),(10,77,.5),(10.5,76,.5),(11,76,1))
def mel(i,t0,q,seq,v,tr=0,leg=.92):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
C_,G7,Am,Fm,Dm=(48,(64,67,72)),(43,(62,65,71)),(45,(64,69,72)),(41,(65,69,72)),(50,(65,69,74))
def waltz_(t,q,c,tr=0,v=70,b='piz',h='piz'):
    r,k=c;n(b,t,q*.7,r+tr,v+12);[n(h,t+j*q,q*.35,[x+tr for x in k],v-10) for j in(1,2)]
# --- hook: July, steel drum and ukulele, quick; NO! stops it dead
q=.27
mel('stl',.02,q,T1[:5],104,0);mel('mar',.02,q,T1[:5],80,12)
for k in range(2):r=.02+q+k*3*q;n('bass',r,q*.8,48,96);[n('uke',r+j*q,.2,(60,64,67,72),78) for j in(1,2)]
for i,p,v in(('piz',(36,48,60),104),('timp',(36,),104),('trp',(66,70,72),70)):n(i,1.20,.16,p,v)
for k,p in enumerate((55,54,53,52)):n('fag',1.80+k*.16,.13,p,80-4*k)
# last year's: everything falls off
n('trem',2.62,.34,(66,69,72,75),62)
for k in range(16):n('glk',2.97+k*.055,.14,96-k*2,56-k);n('piz',2.97+k*.055,.10,84-k*2,70-2*k);n('harp',2.97+k*.055,.4,89-k*2,58)
n('fag',3.92,.24,43,86);n('tub',3.92,.24,36,72)
# February: a sweet waltz, strings and harp
q=.235;waltz_(4.22,q,C_,0,60,'cel','harp');waltz_(4.22+3*q,q,Am,0,60,'cel','harp');mel('vln',4.22-q*0,q,T1[:8],74,0);n('slow',4.22,1.6,(60,64,67),44);arp('harp',5.45,(60,64,67,72,76,79),.05,.5,52)
# Easter: one step up, piccolo and pizzicato
q=.165;mel('pic',5.90,q,T1[:6],74,14);mel('piz',5.90,q,T1[:6],84,2);[n('piz',5.90+j*q*1.5,.1,(50,62),66) for j in range(4)]
# July: steel drum again
q=.215;mel('stl',6.92,q,T1[:9],100,5);
for k in range(3):r=6.92+q+k*3*q;n('bass',r,q*.8,(53,53,48)[k],90);[n('uke',r+j*q,.16,((65,69,72),(65,69,72),(64,67,72))[k],72) for j in(1,2)]
# Hallowe'en: the same tune with its hair standing up
q=.24;MN={76:75,71:71,77:77,74:74,72:72,67:67,79:79,81:80}
mel('fag',8.86,q,[(o,MN[p],d) for o,p,d in T1[:6]],88,-24);mel('cele',8.86,q,[(o,MN[p],d) for o,p,d in T1[:6]],66,0);n('trem',8.86,1.15,(60,63,67,72),56);n('cel',8.86,1.1,(36,43),60);n('cho',8.9,1.0,(60,63),46)
for t,p in((10.12,88),(10.40,86),(10.68,84),(10.96,79)):n('piz',t,.12,p,72);n('glk',t,.4,p,52)
n('fag',11.36,.22,55,58)
# December: a piano that has heard the tune somewhere; everybody else's lights come on in the bells
for t,p in((11.95,79),(12.50,76),(13.02,84),(13.46,91)):n('cele',t,1.6,p,74);n('glk',t,1.4,p,42);n('harp',t,1.2,p-12,50)
n('slow',11.8,2.5,(57,60,64),38);n('cel',11.8,2.5,(45,),40)
mel('pno',14.30,.40,T1[:3],50,0);n('slow',14.3,2.0,(60,64),28);n('pno',15.55,1.0,74,46)
n('pno',16.50,2.0,(76,),44);n('pno',17.55,1.5,(74,),30)      # and stops
# last January: warm, everybody still there
q=.36
for k,c in enumerate((C_,Am,Dm)):t=18.26+k*3*q;n('cel',t,3*q,c[0]-12,54);n('slow',t,3*q,c[1],52);arp('harp',t,(c[0]+12,*c[1]),.18,.8,44)
mel('solo',18.26-.0,q,T1[1:10],66,0) if False else mel('vcl',18.26,q,T1[:9],76,-12);mel('mbx',18.26,q,T1[:9],50,12)
# all year: a clock and the first five notes, thinner every time
for k in range(6):
    t=21.50+k*.72;m=('vln','pic','stl','cla','fag','pno')[k];mel(m,t,.135,T1[:5],(76,66,86,72,80,46)[k],(0,12,0,0,-12,0)[k]);n('piz',t,.12,((48,64),(48,64),(50,65),(50,65),(45,60),(45,60))[k],70-5*k)
n('fag',25.12,.24,52,64);n('fag',25.50,.4,48,62)
# Memopai
q=.40
for k,c in enumerate((C_,Fm,C_,G7)):t=26.02+k*3*q;n('piz',t,.3,c[0],60);arp('harp',t,(*c[1],c[1][1]+12),.19,.7,50);n('slow',t,3*q,c[1],34);n('cel',t,3*q,c[0]-12,42)
mel('cla',26.02,q,T2[:12],62,-12);mel('cele',26.02+4*q,q,((0,79,.5),(1,76,.5),(2,72,1)),44)
for k in range(5):n('piz',30.42+k*.12,.1,(60,62,64,65,67)[k],54+6*k)
for k,p in enumerate((72,76,79,84,88)):n('cele',31.04+k*.07,.7,p,66);n('harp',31.56+k*.06,.7,p+3,60)
n('slow',31.5,1.2,(62,65,67,71),50);n('trem',32.0,.75,(67,71,74,77),56);[n('harp',32.30+k*.05,.4,p,60+3*k) for k,p in enumerate((55,59,62,65,67,71,74,77,79))]
# she's here!
q=.245;T=32.80
for k,c in enumerate((C_,C_)):r=T+k*3*q;n('timp',r,.4,48,96);n('bass',r,2*q,c[0]-12,100);n('tub',r,q,c[0]-12,92);n('horn',r,3*q,c[1],80);n('slow',r,3*q,[x+12 for x in c[1]],82);n('cho',r,3*q,[x+12 for x in c[1]],66)
for i,v,tr in(('vln',104,12),('trp',84,0),('flt',88,12),('cla',84,0),('glk',50,12)):mel(i,T-.0,q,T1[1:6] if False else [(o-1,p,d) for o,p,d in T1[1:7]],v,tr)
q=.33
for k,c in enumerate((Fm,G7)):r=34.24+k*3*q;n('cel',r,3*q,c[0]-0,48);n('slow',r,3*q,c[1],46);arp('harp',r,(*c[1],c[1][0]+12),.16,.7,44)
mel('mbx',34.24,q,[(o-7,p,d) for o,p,d in T1[9:12]],64,12);mel('cla',34.24,q,[(o-7,p,d) for o,p,d in T1[9:12]],62,0)
# the lock: tiptoe round and round, and the two missing notes on the click
for k in range(10):t=36.60+k*.135;n('piz',t,.09,(48,51,54,51,49,52,55,52,50,53)[k]+(k//4),68+4*k);n('fag',t,.09,(36,39,42,39,37,40,43,40,38,41)[k]+12,62+4*k)
n('trem',37.55,.75,(62,65,68,71),46)
n('trp',38.40,.20,74,84);n('piz',38.40,.2,(43,55,62,71),92);n('trp',38.66,.62,72,92)
for i,p,v in(('timp',(36,),98),('tub',(36,),100),('slow',(60,64,67,72),70),('piz',(36,48,60,72),96),('glk',(84,96),52),('horn',(60,64),76)):n(i,38.66,.60,p,v)
# midnight: all of it, big
q=.30;T=39.40
for k,c in enumerate((C_,C_,G7,C_)):
    r=T+q+k*3*q;n('timp',r,.4,48 if c is not G7 else 43,92);n('bass',r,2*q,c[0]-12,102);n('tub',r,q*1.2,c[0]-12,92);n('cel',r,3*q,c[0],82);n('horn',r,3*q,c[1],80);n('slow',r,3*q,[x+12 for x in c[1]],80);n('cho',r,3*q,[x+12 for x in c[1]],74);[n('piz',r+j*q,.15,c[1],76) for j in(1,2)]
for i,v,tr in(('vln',102,12),('trp',84,0),('flt',82,12),('cla',80,0),('glk',46,12),('stl',70,0)):mel(i,T,q,T1,v,tr)
T=T+13*q;arp('harp',T-.3,(48,52,55,60,64,67,72,76,79,84,88,91),.045,1.2,70)
for i,p,v in(('slow',(67,72,76,79),80),('cel',(36,48),84),('cho',(67,72,76),74),('bass',(36,),96),('timp',(36,),90),('horn',(60,64,67),80),('vln',(84,88),84),('trp',(72,76),70),('glk',(96,),46)):n(i,T,1.35,p,v)
