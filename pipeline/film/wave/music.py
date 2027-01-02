# YOO-HOO. Gran's wave is a falling third (B G, B G). A train keeps rolling under it, and nobody answers, until the whole orchestra does.
IN.update(nyl=24,acc=21,con=23,whi=78,tub=58,uke=24,mar=12,vcl=42,solo=40,pic=72,trp=56,xyl=13,mbx=10,vib=11,fid=110);[EV.setdefault(k,[]) for k in IN]
CH=dict(G=(43,(59,62,67)),C=(48,(60,64,67)),D=(38,(57,62,66)),D7=(38,(60,62,66)),Em=(40,(59,64,67)),Am=(45,(60,64,69)),Cm=(48,(60,63,67)),Bm=(47,(59,62,66)),B7=(47,(57,63,66)),A7=(45,(61,64,67)),F=(41,(60,65,69)))
e_=.155
def roll(t0,seq,v=60,t1=99,e=e_,hi='nyl',ba='piz',br=True):   # the train: da-da-dum, da-da-dum
    for i,c in enumerate(seq):
        b,ch=CH[c];T=t0+i*8*e
        for o,p in((0,b),(4,b+7 if b<43 else b-5)):
            if T+o*e<t1-.05:n(ba,T+o*e,e*1.7,p,v+14);n('bass',T+o*e,e*1.6,p,v)
        for o in(2,3,6,7):
            if T+o*e<t1-.05:n(hi,T+o*e,e*.75,ch,v-8+(4 if o in(2,6) else 0));br and n('mar',T+o*e,e*.7,[x+12 for x in ch[1:]],v-22)
def mel(i,t0,q,ph,v,tr=0,leg=.9,t1=99):
    for o,p,d in ph:
        t=t0+o*q
        if t<t1-.03:n(i,t,min(d*q*leg,t1-t),p+tr,v+(6 if o%4==0 else 0))
Y1=((0,83,1),(1,79,2),(4,83,1),(5,79,2))                              # yoo-hoo, yoo-hoo
Y2=((8,81,1),(9,83,1),(10,86,2),(12,84,1),(13,81,1),(14,78,1.8))     # are you there?
ANS=((0,79,1),(1,83,1),(2,86,2),(4,88,1),(5,86,1),(6,83,2),(8,84,1),(9,83,1),(10,81,1),(11,83,1),(12,79,3.6))   # the answer
# 0 1 the duvet
n('slow',0,3.4,(62,67,71),40);roll(.02,('G','C','G','D7'),66,3.45);mel('whi',.04,e_,Y1,94);mel('cla',.04,e_,Y1,74,-12);mel('whi',.04,e_,Y2,92);mel('cla',.04,e_,Y2,72,-12);[n(i,.02,.5,p,84) for i,p in(('timp',43),('glk',91))]
mel('whi',.04+16*e_,e_,Y1,90,0,t1=3.45);mel('con',.04+16*e_,e_,Y1,66,-12,t1=3.45)
# 2 and I don't look up
roll(3.52,('C',),44,5.0,br=False);n('fag',4.06,.15,55,92);n('fag',4.28,.15,52,90);n('fag',4.50,.40,48,96)
# 3 4 March, one small clarinet
roll(5.10,('G',),52,6.5,hi='uke');mel('cla',5.14,.16,Y1,78);n('glk',5.14,.3,95,40);n('fag',6.72,.14,55,86);n('fag',6.94,.3,50,90);n('piz',6.94,.2,(38,50),78)
# 5 6 June, a step higher
roll(7.84,('A7',),60,9.2,hi='uke');mel('whi',7.88,.155,Y1,90,2);mel('cla',7.88,.155,Y1,74,-10);n('fag',9.32,.14,57,88);n('fag',9.54,.3,52,92);n('piz',9.54,.2,(40,52),80);[n('xyl',9.98+k*.08,.08,p,54) for k,p in enumerate((88,85,81))]
# 7 October, she says nothing
n('slow',10.66,2.6,(55,59,64),34);n('vcl',10.66,2.6,40,44);mel('solo',10.9,.30,((0,83,1),(1,79,2.4)),60);n('harp',12.0,.6,71,56);[n('harp',12.06+k*.09,.6,p,56+4*k) for k,p in enumerate((62,66,69,72,74,78,81,84))];n('horn',12.3,.9,(50,57),46);[n('timp',12.75+k*.07,.07,38,36+6*k) for k in range(8)]
# 8 crisps
roll(13.42,('Em',),46,14.0,br=False);[n('xyl',14.00+k*.065,.07,p,70-3*k) for k,p in enumerate((91,88,86,83,81,79,76,74,71))];n('trem',14.75,1.2,(62,66,72),40);n('slow',14.85,1.1,(50,57),40);[n('harp',15.45+k*.06,.5,p,60+2*k) for k,p in enumerate((62,67,71,74,79,83,86,91))]
# 9 the whole carriage waves: they know her tune
roll(16.02,('G','C'),62,18.45);mel('whi',16.04,e_,Y1,88);mel('acc',16.04,e_,Y1,78,-12);mel('con',16.04,e_,Y1,74,-12);mel('trp',16.04,e_,Y1,56,-12);mel('whi',16.04,e_,Y2,80);mel('con',16.04,e_,Y2,70,-12);n('slow',16.0,2.4,(59,62,67),40);[n(i,16.0,.5,p,78) for i,p in(('timp',43),('glk',91))];n('slow',18.45,.95,(60,64,69),32)
# 10 Doris
n('slow',19.42,1.5,(59,62,67),42);n('vcl',19.42,1.5,43,48);mel('cla',19.50,.20,Y1,76);n('harp',19.44,.8,(67,74,79),56)
# 11 12 the granddaughter: the tune stops before its last note
n('slow',20.94,1.7,(60,64,69),36);n('vcl',20.94,1.7,45,46);mel('solo',21.0,.27,((0,83,1),(1,79,2),(4,83,1.6)),64);n('pno',22.80,1.5,(64,67),48);n('pno',23.35,1.4,71,46);n('vcl',22.80,1.6,40,44);n('pno',23.95,.9,70,42)
# 13 so WE wave: small, and everybody
n('slow',24.46,2.0,(55,62,67,71),42);n('vcl',24.46,2.0,43,50);mel('mbx',24.50,.20,Y1,84);mel('vln',24.50,.20,Y1,46);mel('horn',24.50,.20,Y1,40,-24);n('harp',24.46,1.0,(67,74),54);n('pno',25.55,1.0,79,40)
# 14 Memopai: the wheels start again
roll(26.24,('G','Em','C','D7'),48,31.0,br=True);mel('vib',26.26,e_,Y1,80);mel('vib',26.26,e_,Y2,78);mel('vib',26.26+16*e_,e_,Y1,82);mel('mar',26.26+16*e_,e_,Y2,70);n('slow',26.2,4.6,(59,62,67),28);n('glk',29.15,.5,86,50);n('glk',29.80,.6,(86,91),56)
# 15 ping
n('trem',31.08,1.2,(62,66,72),34);n('vcl',31.08,1.2,38,46);[n('cele',31.72+k*.10,.8,p,84) for k,p in enumerate((79,83,86))];[n('timp',32.0+k*.05,.06,38,44+7*k) for k in range(7)]
# 16 up I jump: the answer, at last
q=.165;[n(i,32.38,.8,p,92) for i,p in(('trp',(62,67,71)),('timp',43),('tub',31),('glk',91),('bell',79))];roll(32.40,('G','C'),74,33.95,e=q);T5=((0,83,1),(1,79,2),(4,83,1),(5,79,2),(8,86,1.5))
for i,v,tr in(('whi',94,0),('vln',84,0),('trp',74,-12),('acc',80,-12),('horn',62,-24),('fid',56,0)):mel(i,32.42,q,T5,v,tr,t1=33.95)
n('slow',32.4,1.5,(59,62,67),50)
# 17 she sees her: everything holds its breath
n('slow',33.97,1.1,(60,64,67,74),44);n('vcl',33.97,1.1,48,50);n('solo',34.02,1.0,86,66);[n('harp',34.52+k*.055,.6,p,60+2*k) for k,p in enumerate((62,66,69,72,74,78,81,84,86,90))]
# 18 the hanky
roll(35.12,('G',),58,36.6,hi='uke');mel('cla',35.16,.155,Y1,84);mel('cla',35.16,.155,((8,81,1),(9,79,1),),80);n('glk',35.16,.3,95,44)
# 19 the whole train
[n(i,36.77,.8,p,90) for i,p in(('timp',43),('tub',31),('glk',91),('bell',74))];roll(36.79,('G','C'),74,38.7,e=.16);mel('whi',36.80,.16,ANS,94,t1=38.7);mel('vln',36.80,.16,ANS,80,t1=38.7);mel('trp',36.80,.16,ANS,64,-12,t1=38.7);mel('con',36.80,.16,ANS,74,-12,t1=38.7);n('slow',36.79,1.9,(59,62,67),46)
# 20 goodbye, and again
roll(38.72,('G','Em','C','D7'),62,42.55);mel('whi',38.74,e_,Y1,88);mel('vln',38.74,e_,Y1,64);mel('con',38.74+4*e_*2,e_,((0,79,1),(1,83,1),(2,86,1),(3,84,1),(4,83,1),(5,81,1),(6,79,1.8)),76);mel('whi',38.74+16*e_,e_,Y1,90);mel('acc',38.74+16*e_,e_,Y1,66,-12);n('slow',38.72,3.8,(59,62,67),42)
n('whi',42.10,.22,83,92);n('whi',42.34,.5,79,94);[n(i,42.62,.6,p,90) for i,p in(('piz',(43,55,59)),('glk',91),('tub',31),('acc',(59,62,67)))]
