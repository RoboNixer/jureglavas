# COLD SPAGHETTI. Mum's dinner tune (accordion, clarinet, mandolin-ish nylon) and Sam's drums live on two floors and never meet; on the night they play together it is a punk band. The bar where the drums are missing is the saddest one
IN.update(nyl=24,acc=21,mut=28,gtr=29,dst=30,pbs=33,vib=11,mar=12,vcl=42,solo=40,mbx=10,xyl=13,trp=56,tub=58,pic=72,org=18);[EV.setdefault(k,[]) for k in IN]
CH=dict(Am=(45,(57,60,64)),Dm=(38,(57,62,65)),E7=(40,(56,62,64)),F=(41,(57,60,65)),C=(36,(55,60,64)),G=(43,(59,62,67)),A=(45,(57,61,64)))
DR_=[];DU=[]   # (time, key, velocity): drums on stage, drums through the ceiling
def dr(L,t,p,v):L.append((t,p,v))
def beat(L,t0,t1,v=100,fill=False,start=0):
    k=start;t=t0
    while t<t1-.02:
        dr(L,t,36 if k%2==0 else 38,v+(8 if k%2 else 0));dr(L,t,42 if k%8 else 49,v-18+(14 if k%8==0 else 0));dr(L,t+.125,42,v-38)
        if k%8==5:dr(L,t+.125,36,v-16)
        t+=.25;k+=1
def mel(i,t0,q,ph,v,tr=0,leg=.9,t1=99):
    for o,p,d in ph:
        t=t0+o*q
        if t<t1-.03:n(i,t,min(d*q*leg,t1-t),p+tr,v+(6 if o%2==0 else 0))
def strum(t0,q,seq,v=66,t1=99,lo='piz',hi='nyl'):   # a chord a second: bass, chop, fifth, chop
    for i,c in enumerate(seq):
        b,ch=CH[c]
        for o in range(4):
            t=t0+(4*i+o)*q
            if t<t1-.05:
                if o%2==0:n(lo,t,q*.7,b+(0 if o==0 else 7 if b<43 else -5),v+10)
                else:n(hi,t,q*.5,ch,v-4)
T1=((0,76,1),(1,76,.5),(1.5,77,.5),(2,76,1),(3,74,1),(4,72,1),(5,74,.5),(5.5,76,.5),(6,69,1.8));T2=((8,74,1),(9,74,.5),(9.5,76,.5),(10,77,1),(11,74,1),(12,71,1),(13,72,.5),(13.5,74,.5),(14,76,1.8));T3=((8,74,1),(9,77,1),(10,76,1),(11,71,1),(12,69,2.6))
q=.25
# 0-1 the hook: her tune downstairs, his drums upstairs
beat(DU,.10,1.10,108);beat(DR_,1.10,2.09,96,start=4);beat(DU,2.10,9.62,108);strum(.10,q,('Am','Am','Dm','E7','Am'),70,4.84);mel('acc',.10,q,T1+T2,86,0,t1=4.8);mel('cla',.10,q,T1+T2,62,0,t1=4.8);mel('xyl',3.55,q,((0,81,.5),(.5,84,.5),(1,88,1)),64)
# 2 upstairs, door open
beat(DR_,4.85,6.40,112);[n('pbs',4.85+k*.125,.11,45 if k<8 else 41,88) for k in range(12)];[n('gtr',4.85+o,.45,c,64) for o,c in((0,(57,64)),(.5,(57,64)),(1,(53,60)))]
# 3-4 it's going cold, he likes it cold
strum(6.60,q,('Am','Dm','E7'),68,9.6);mel('acc',6.60,q,T1[:6],80,0,t1=7.9);n('fag',7.10,.3,57,80);n('fag',7.42,.4,52,82);mel('cla',8.10,q,((0,74,.5),(.5,76,.5),(1,77,.9),(2,76,.5),(2.5,74,.5),(3,71,.9)),76);n('piz',9.10,.2,(45,57,60,64),86);n('piz',9.35,.3,(45,57,61,64),80)
# 5-6 November: he asked
beat(DU,9.62,13.40,74)
for k,c in enumerate(('F','C','Dm','E7')):b,ch=CH[c];t=9.72+k*.9;n('slow',t,.92,ch,40);n('vcl',t,.9,b,46);[n('nyl',t+o*.225,.3,(b+12,ch[0],ch[1],ch[2])[o],56) for o in range(4)]
mel('cla',10.9,.25,((0,69,.5),(.5,72,.5),(1,77,1.4),(3,76,1),(4,79,1.4)),66);[n(i,13.30,.34,p,v) for i,p,v in(('piz',(45,57,61,64),92),('glk',(93,97),60),('acc',(69,73,76),74),('trp',(69,73,76),48))]
# 7 Friday: only her tune. No drums
mel('acc',14.02,.27,T1[:5],78,0);strum(14.02,.27,('Am',),58,15.1);n('acc',15.10,.30,72,60)
# 9 the list
n('vcl',17.60,2.0,45,42);n('pno',17.62,1.0,(57,),44);n('pno',18.55,1.0,(64,),42);n('slow',18.5,1.15,(57,60),24)
# 10 his gig, without her
beat(DR_,19.70,21.39,116,start=0);[n('pbs',19.70+k*.125,.11,(45,45,45,45,45,45,41,41,41,41,43,43,40,40)[k],96) for k in range(13)];[n('dst',19.70+o,.44,c,76) for o,c in((0,(45,52,57)),(.5,(45,52,57)),(.75,(41,48,53)),(1.25,(43,50,55)))];mel('gtr',19.70,q,T1[:6],76,0,t1=21.38)
# 11-12 ten o'clock: the same tune, one finger, on a piano
for o,p,d in((0,76,1.6),(.55,76,.4),(.80,77,.4),(1.05,76,1.2)):n('pno',21.75+o,d,p-12,46)
n('vcl',21.7,1.9,45,34);n('pno',23.05,1.0,(53,60),40);n('slow',23.60,1.75,(53,57,60,64),36);n('vcl',23.60,1.75,41,46);mel('solo',23.85,.36,((0,72,1),(1,76,1),(2,74,.9),(3,69,1.5)),54,0,1.02)
# 13-14 three weeks / the stairs: seven steps up, and then ... what was it?
strum(25.50,q,('Am','Dm'),64,26.95);mel('cla',25.50,q,T1[:6],70,0,t1=26.95)
for k,p in enumerate((57,59,60,62,64,65,67)):n('piz',27.10+k*.17,.16,(p,p+12),74+2*k);n('fag',27.10+k*.17,.12,p-12,66)
n('fag',28.36,.26,54,72);n('trem',28.3,.34,(60,63,66),34)
# 15 Memopai: the tune gets a major key
for k,c in enumerate(('C','G','F','G')):b,ch=CH[c];t=28.74+k*.86;n('slow',t,.88,ch,30);n('piz',t,.2,b+12,66);n('piz',t+.43,.2,b+19,58);n('nyl',t+.215,.2,ch,52);n('nyl',t+.645,.2,ch,52)
mel('vib',28.74,.215,((0,79,1),(1,79,.5),(1.5,81,.5),(2,79,1),(3,76,1),(4,74,1),(5,76,.5),(5.5,79,.5),(6,83,1.8),(8,81,1),(9,81,.5),(9.5,84,.5),(10,86,1),(11,84,1),(12,83,2.4)),80,0);n('glk',30.36,.4,79,44);n('glk',31.17,.5,(84,88),56)
# 16 six o'clock
n('trem',32.30,.66,(59,62,65,67),34);n('vcl',32.3,.66,43,44);[n('timp',33.05+k*.06,.06,45,40+6*k) for k in range(9)]
# 17 I ran: one drum fill down the stairs
for k in range(10):dr(DR_,33.62+k*.0625,(38,38,48,48,47,47,45,45,43,43)[k],92+3*k)
mel('xyl',33.62,.0625,[(k,(69,71,72,74,76,77,80,81,84,88)[k],1) for k in range(10)],70);mel('acc',33.62,.0625,[(k,(69,71,72,74,76,77,80,81,84,88)[k],1) for k in range(10)],74)
# 18-20 together at last
beat(DR_,34.25,40.84,114)
SEQ=('Am','Am','Dm','E7','Am','Dm','E7')
for i,c in enumerate(SEQ):
    b,ch=CH[c];t=34.25+i;low=b if b>=40 else b+12
    for k in range(8):
        if t+k*.125<40.86:n('pbs',t+k*.125,.11,low-0,96)
    for o in(0,.25,.5,.75):
        if t+o<40.86:n('mut',t+o,.20,(low,low+7,low+12),82)
mel('acc',34.25,q,T1+T2,84,0);mel('gtr',34.25,q,T1+T2,58,0);mel('acc',38.25,q,T1[:6],82,0,t1=39.4);mel('pic',38.25,q,T1[:6],50,12,t1=39.4)
[n(i,39.42,1.45,p,v) for i,p,v in(('dst',(45,52,57),84),('trp',(69,72,76),84),('vln',(81,84,88),84),('slow',(57,60,64),70),('timp',45,90))];mel('gtr',39.5,q,((0,76,.5),(.5,77,.5),(1,81,1),(2,80,.5),(2.5,81,.5),(3,84,1.0),(4,83,.5),(4.5,81,.8)),92,0);mel('pic',39.5,q,((0,76,.5),(.5,77,.5),(1,81,1),(2,80,.5),(2.5,81,.5),(3,84,1.0),(4,83,.5),(4.5,81,.8)),84,12);mel('acc',39.5,q,((0,76,.5),(.5,77,.5),(1,81,1),(2,80,.5),(2.5,81,.5),(3,84,1.0),(4,83,.5),(4.5,81,.8)),96,0)
dr(DR_,40.86,49,116);dr(DR_,40.86,36,116)
# 21 mum. stop. (ba-dum, tss)
for k in range(5):dr(DR_,41.25+k*.25,42,40)
dr(DR_,43.55,47,96);dr(DR_,43.66,43,100);dr(DR_,43.80,38,100);dr(DR_,43.80,49,92)
# 22 and the ceiling shakes again
beat(DU,44.0,47.9,108);strum(44.0,q,('Am','Dm','E7'),66,46.5);mel('acc',44.0,q,T1+T3[:0],82,0);mel('cla',44.0,q,T1,62,0);mel('acc',46.0,q,((0,77,.5),(.5,76,.5),(1,74,1)),78);n('slow',44.0,2.4,(57,60,64),26)
T=46.5
for k,c in enumerate(('F','G','A')):b,ch=CH[c];t=T+k*.5;n('slow',t,.5 if k<2 else 1.6,ch,52);n('vcl',t,.5 if k<2 else 1.6,b,60);n('piz',t,.3,(b+12,)+ch,78);n('horn',t,.5 if k<2 else 1.5,ch[:2],46)
mel('acc',T,.25,((0,77,.5),(.5,76,.5),(1,77,1),(2,79,.5),(2.5,77,.5),(3,79,1),(4,81,3.6)),90,0);mel('vln',T,.25,((0,77,.5),(.5,76,.5),(1,77,1),(2,79,.5),(2.5,77,.5),(3,79,1),(4,81,3.6)),74,0);mel('glk',T,.25,((0,77,.5),(1,77,1),(2,79,.5),(3,79,1),(4,81,2)),54,12);n('acc',47.5,1.1,(73,76),74)
dr(DU,47.95,49,110);dr(DU,47.95,36,112)
