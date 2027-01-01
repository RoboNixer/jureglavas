# THE FAKE ENDING. Every time she says 'Loved the ending!' the orchestra plays a big ta-daa in the wrong place. The real one only comes when she has read the book.
IN.update(tub=58,pic=72,acc=21,mbx=10,solo=40,vcl=42,mar=12,uke=24,trp=56,mut=59,tbn=57,vib=11,sax=66);[EV.setdefault(k,[]) for k in IN]
U=.16
F_,Dm,Bb,C7,Gm,Am=(41,(60,65,69)),(38,(57,62,65)),(46,(58,62,65)),(36,(58,60,64)),(43,(58,62,67)),(45,(57,60,64))
M1=((0,72,2),(2,77,2),(4,81,3),(7,79),(8,77,2),(10,74,2),(12,72,3));M2=((0,70,2),(2,74,2),(4,79,3),(7,77),(8,76,2),(10,74,2),(12,72,3));M3=((0,72,2),(2,77,2),(4,81,3),(7,82),(8,84,2),(10,81,2),(12,77,3));M4=((0,79,2),(2,77,2),(4,76,2),(6,74,2),(8,72,4),(12,76,3))
def mel(i,t0,seq,v,tr=0,u=U,t1=99,leg=.9):
    for e in seq:
        o,p=e[:2];d=e[2] if len(e)>2 else 1;t=t0+o*u
        if t<t1-.03:n(i,t,min(d*u*leg,t1-t),p+tr,v+(7 if o%4==0 else 0))
def groove(t0,t1,ch,v=70,u=U,uke=True):   # a walking bass, ukulele on the off-beats
    k=0
    while t0+k*u<t1-.04:
        t=t0+k*u;c=ch[(k//16)%len(ch)];q=k%16
        if q%4==0:n('bass',t,u*3,c[0]+(0,7,12,7)[q//4],v+10);n('piz',t,.14,c[0]+12+(0,7,0,7)[q//4],v-4)
        if uke and q%4==2:n('uke',t,u*.9,c[1],v+2);n('piz',t,.1,c[1],v-22)
        k+=1
def tada(t,v=100,key=0,b=.16,d3=.85):   # dominant, dominant, home
    for j,(ch,bs,d) in enumerate((((67,70,72,76),36,.12),((67,70,72,76),36,.12),((65,69,72,77),41,d3))):
        q=t+(0,b,2*b)[j];c=[x+key for x in ch];n('trp',q,d,c[1:],v);n('tbn',q,d,(bs+key,bs+12+key),v);n('horn',q,d,c[:2],v-14);n('timp',q,.3,bs+key if bs+key>35 else bs+key+12,v);n('vln',q,d,[x+12 for x in c[1:]],v-18);n('slow',q,d,c,v-16)
# 0-1 the tower wobbles, all very pleased with itself
T=.10;groove(T,4.50,(F_,Dm),66);mel('cla',T+.0,M1,84);mel('cla',T+16*U,M2,84,t1=4.5);mel('flt',T,M1,52,12);n('glk',2.60,.5,84,50);n('fag',4.10,.12,48,84);n('fag',4.28,.16,53,84)
# 2 the door (three bumps), 3 the table and its lemon, 4 the cat
T=4.62;groove(T,6.44,(F_,),68);mel('mar',T,M1,84,0,t1=6.44);[n('timp',q,.12,41,62) for q in(4.95,5.55,6.10)]
T=6.50;groove(T,7.34,(Bb,),68);mel('mar',T,((0,74,2),(2,77,2),(4,82,2)),84,0,t1=7.3)
for k,p in enumerate((89,86,84,82,81,79,77,74,72,70)):n('glk',7.40+k*.036,.08,p,58);n('piz',7.40+k*.036,.06,p-12,62)
n('tub',7.84,.14,34,86);n('piz',8.07,.1,46,70)
n('fag',8.42,.13,53,76);n('fag',8.60,.20,57,78);n('trem',8.86,.9,(62,65,69),32)
for k,p in enumerate((65,67,68,69)):n('cla',9.30+k*.16,.15,p,66)
n('fag',9.95,.13,48,82);n('fag',10.11,.13,52,82);n('fag',10.27,.20,53,86);n('piz',10.27,.14,(41,53),74)
# 5 every month the same answer, and a fake ending
T=10.58;groove(T,12.48,(Dm,),62);mel('vib',T,M2,66,0,t1=12.45);[n('mar',q,.1,p,64) for q,p in((11.10,77),(11.45,79),(11.85,81),(12.15,82))]
tada(13.30,92,b=.12,d3=.48)
# 6 April: a terribly dramatic twist, 7 and a cookbook
groove(13.95,14.5,(Gm,),52);n('trem',14.55,1.12,(61,64,67,70),78);n('cel',14.55,1.12,(37,49),84);n('horn',14.55,1.05,(61,67),80);[n('timp',14.55+k*.055,.06,37,44+3*k) for k in range(20)];n('pno',14.55,1.0,(37,49,61,64,67,70),92)
n('fag',16.50,.14,53,88);n('fag',16.66,.16,47,90);n('piz',16.66,.12,(35,47),84)
# 8 wind: one low note, then the bang, then nothing
n('trem',16.95,1.15,(50,53,56),44);n('cel',16.95,1.15,38,54);[n('timp',17.55+k*.05,.06,38,34+5*k) for k in range(12)]
n('timp',18.16,.5,(38,),112);n('bass',18.16,.3,26,112)
# 9 Ruth's handwriting: the tune for the first time as it was meant, slow, one music box and a piano
for o,p,d in((0,72,.42),(.42,77,.42),(.84,81,.75),(1.59,79,.25),(1.84,77,.5),(2.34,74,.5),(2.84,72,.9)):n('pno',19.75+o,d*1.7,p,60);n('mbx',19.75+o,d*1.2,p+12,34)
for t,b,c in((19.75,41,(57,60,65)),(21.43,46,(58,62,65)),(22.55,48,(58,60,64))):n('slow',t,1.5,c,34);n('cel',t,1.4,b,42);n('pno',t,1.3,(b,),42)
# 10 eleven bumps, no music at all | 11 Memopai
T=25.62;groove(T,29.66,(F_,Bb),56);mel('vib',T,M1,70);mel('cla',T,M1,46,-12);mel('vib',T+16*U,((0,74,2),(2,77,2),(4,81,2),(6,82,2),(8,84,2)),66,t1=29.6);n('slow',T,2.5,(65,69),28);n('slow',T+2.56,1.5,(65,70),30);n('glk',28.50,.4,84,46);n('glk',28.84,.5,(88,93),50)
# 12 ping, 13 snooze: a yawn
[n('cele',29.92+k*.14,.7,p,80) for k,p in enumerate((77,81,84))];n('harp',30.10,.5,(65,69,72),50)
for k,p in enumerate((60,58,56,53)):n('fag',30.98+k*.22,.24,p,74);n('tbn',30.98+k*.22,.24,p-12,40)
n('mbx',31.65,.9,(65,77),46)
# 14 ten minutes later, on tiptoe
for k,p in enumerate((53,57,60,57,53,57)):n('piz',32.10+k*.16,.1,(p,p+12),56)
[n('cele',33.38+k*.14,.7,p,88) for k,p in enumerate((77,81,84))];n('harp',33.60,.6,(65,69,72,77),56)
# 15 twelve nights: twelve steps up
ST=(53,55,57,58,60,62,64,65,67,69,70,72);dt=2.36/12
for k,p in enumerate(ST):
    t=34.06+k*dt;n('piz',t,.12,(p,p+12),70+3*k);n('mar',t,.12,p+12,66+3*k);n('vln',t,dt*1.1,(p+12,),44+5*k);n('bass',t,dt,(41,46,48)[k//4],60+4*k);n('cel',t,dt*1.1,(41,46,48)[k//4]+12*(k%2),54+4*k)
    arp('harp',t,(p,p+4,p+7),dt/3,.3,46+3*k)
    if k>5:n('horn',t,dt*1.05,(60,65) if k<9 else (60,64,67),44+6*(k-5))
n('glk',36.42,.8,(84,96),64);n('timp',36.42,.4,36,80)
# 16 the sentence: a held breath on the dominant, cut off one beat early
n('slow',36.50,2.35,(58,60,64,67),44);n('cel',36.50,2.35,(36,48),48);[n('pno',37.16+k*.27,.5,p,50) for k,p in enumerate((72,77,81,79,77,76))];n('trem',38.2,.65,(70,72,76),40)
n('fag',40.06,.13,48,88);n('fag',40.22,.16,53,90);n('piz',40.22,.14,(41,53),84)
# 17 Ruth
T=40.50;groove(T,42.72,(Bb,),60);mel('cla',T,((0,70,2),(2,74,2),(4,77,3),(7,79),(8,81,2),(10,79,2),(12,77,2)),76,t1=42.7);n('trem',42.05,.85,(67,70,72),36)
n('slow',43.0,2.1,(58,62,65,70),50);n('cel',43.0,1.0,46,58);n('cel',44.0,1.1,48,60);n('horn',43.0,2.0,(62,65),44);arp('harp',43.0,(46,53,58,62,65,70,74,77),.08,1.2,60);[n('vln',43.78+k*.32,.33,p,72) for k,p in enumerate((74,77,82,79))]
# 18 everybody: the tune to its end, and the ta-daa in the right place
T=45.14;groove(T,47.66,(F_,C7),88);mel('trp',T,M3,82,-12);mel('vln',T,M3,88,0);mel('flt',T,M3,70,12);mel('pic',T,M3,44,12);mel('cla',T,M3,70);n('slow',T,1.28,(65,69,72),62);n('slow',T+1.28,1.2,(64,67,70),62);n('horn',T,1.28,(60,65),62);n('horn',T+1.28,1.2,(58,64),62);n('timp',T,.3,41,88);n('cel',T,1.28,(41,53),70);n('cel',T+1.28,1.2,(36,48),70);n('glk',T,.5,(89,),54)
tada(47.66,104);n('glk',47.98,.7,(89,96),66);arp('harp',47.98,(65,69,72,77,81,84,89),.035,.6,62);n('cho',47.98,.68,(65,69,72,77),70)
