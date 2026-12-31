# COUNTING TO A HUNDRED, in F. The tune is a scale that counts its way up and always stops ONE NOTE EARLY (on E), because the phone rings. The top F only comes when the curtain opens. At the end she stops early too, and the F comes with the logo.
IN.update(tub=58,trp=56,trb=57,pic=72,acc=21,mbx=10,solo=40,vcl=42,xyl=13,lyr=46,pan=75,cym=0);[EV.setdefault(k,[]) for k in('tub','trp','trb','pic','acc','mbx','solo','vcl','xyl','lyr','pan')];IN.pop('cym')
def mel(i,t0,q,seq,v,tr=0,leg=.9):
    for o,p,d in seq:n(i,t0+o*q,d*q*leg,p+tr,v)
# up a step, back a step, up two: F G A F | Bb C D Bb | C D E ... E
TH=((0,65,.5),(.5,67,.5),(1,69,.5),(1.5,65,.5),(2,70,.5),(2.5,72,.5),(3,74,.5),(3.5,70,.5),(4,72,.5),(4.5,74,.5),(5,76,1.0),(6,76,1.0))
Fc,Bb,C7,Dm,Gm=(41,(60,65,69)),(46,(62,65,70)),(36,(58,64,67)),(38,(62,65,69)),(43,(62,67,70))
def oom(t,q,ch,tr=0,v=72,beats=2,b='piz',c='piz'):
    r,h=ch
    for k in range(beats):n(b,t+k*q,q*.5,(r+tr if k%2==0 else r+tr+(7 if r<43 else -5)),v+8);n(c,t+(k+.5)*q,q*.3,[x+tr for x in h],v-12)
# A feet under a curtain: tiptoe
q=.36;T=.04
mel('piz',T,q,TH[:8],82);mel('mbx',T,q,TH[:8],62,12);mel('fag',T,q,((0,53,.4),(1,57,.4),(2,58,.4),(3,62,.4)),74)
T=2.02;q=.30
for k,c in enumerate((Fc,Bb,C7,C7,Fc)):oom(T+k*2*q,q,c,0,58)
mel('cla',T,q,TH[:10],70);mel('mbx',T,q,TH[:10],46,12)
n('fag',4.98,.14,58,82);n('fag',5.14,.14,55,82);n('fag',5.30,.24,52,84)
# B counting: one note a number, up to E
for k,p in enumerate((69,70,72,74)):n('glk',5.70+k*.42,.4,p+12,60);n('piz',5.70+k*.42,.25,(p,p-12),80);n('cele',5.70+k*.42,.4,p,66)
n('slow',5.60,2.2,(53,60,65),30);n('trem',7.35,.55,(64,67,70),40);n('glk',7.38,.5,88,64);n('piz',7.38,.3,(76,64),86);n('cele',7.38,.5,76,70)
mel('cla',8.30,.155,((0,77,.8),(1,76,.8),(2,77,.8),(3,79,.8),(4,77,.8),(5,74,1.2)),66)
# C she comes prepared: one more instrument every month, one step higher
n('vcl',9.40,1.3,(41,48),52);mel('mbx',10.00,.20,((0,65,1),(1,67,1),(2,69,1),(3,72,1)),64,12)
q=.29
for m,(T,tr) in enumerate(((10.88,0),(12.62,2))):
    for k,c in enumerate((Fc,Bb,C7)):
        if T+k*2*q<T+1.7:oom(T+k*2*q,q,c,tr,70+6*m,2,'piz' if m==0 else 'tub','piz' if m==0 else 'acc')
    mel('cla',T,q,TH[:(11 if m==0 else 9)],80,tr);m and mel('acc',T,q,TH[:9],60,tr)
T=14.08;q=.29
for k,c in enumerate((Fc,Bb,C7,Fc)):oom(T+k*2*q,q,c,5,84,2,'tub','acc');n('cel',T+k*2*q,2*q,c[0]+17,60);n('slow',T+k*2*q,2*q,[x+5 for x in c[1]],54)
mel('vln',T,q,TH,86,5);mel('flt',T,q,TH[:10],72,17);mel('trp',T,q,TH[:10],66,5);mel('glk',T,q,TH[:8],46,17)
n('fag',16.36,.22,57,78)
# D Greece: a lyre and a pan pipe, D dorian; the pipe finds its last note when somebody comes
for k,c in enumerate(((50,57,62,65,69),(48,55,60,64,67),(50,57,62,65,69),(53,60,65,69,72))):arp('lyr',16.68+k*.66,c,.09,.9,70)
mel('pan',16.75,.33,((0,74,1),(1,76,.5),(1.5,77,.5),(2,79,1.2),(3.2,77,.4),(3.6,76,.4),(4,74,1.4),(5.6,72,.4),(6,74,1.6)),70)
n('slow',16.7,2.6,(50,57,62),30)
arp('lyr',19.35,(50,57,62,65),.10,1.2,58);n('trem',19.6,1.1,(57,62,65),30);mel('pan',19.45,.33,((0,74,.9),(1,76,.9),(2,77,.9)),62)
arp('lyr',20.52,(50,57,62,66,69,74,78,81),.045,1.1,76);n('pan',20.52,1.0,81,78);n('flt',20.52,1.0,(86,),56);n('slow',20.52,1.2,(62,66,69,74),52);n('glk',20.52,.8,86,50)
# E the clue: a music box that stops early
for t,p in((22.02,65),(22.46,67),(22.92,69),(23.42,72),(23.98,76)):n('mbx',t,1.6,p+12,56)
n('slow',22.6,1.8,(53,60),18)
# F that got me: a plan
n('glk',25.47,.3,84,46);n('glk',25.80,.3,86,48)
n('pno',24.62,1.0,(41,53,60,65),50);n('slow',24.62,1.0,(53,60,65,69),34)
q=.37
for k,c in enumerate((Fc,Dm,Bb,C7,Fc,Bb,C7)):t=25.50+k*2*q;n('piz',t,.3,c[0]+(12 if c[0]<44 else 0),66);arp('harp',t,(c[1][0],c[1][1],c[1][2],c[1][0]+12),q/2,.7,50);n('slow',t,2*q,c[1],30+2*k);n('cel',t,2*q,c[0]+(12 if c[0]<41 else 0),40+2*k)
mel('cla',25.50,q,((0,69,1),(1,72,1),(2,77,1.6),(4,74,1),(5,77,1),(6,76,1.6),(8,72,1),(9,77,1),(10,79,1),(11,77,1),(12,76,1.4)),62);mel('cele',28.45,q,((0,84,.5),(.5,81,.5),(1,77,1),(2,86,.5),(2.5,82,.5),(3,79,1)),46)
# G ping ... found you! The top note, everybody
n('trem',30.95,.62,(64,67,70,72),50);[n('harp',31.08+k*.042,.5,p,58+3*k) for k,p in enumerate((60,64,67,70,72,76,79,82,84,88,91))]
for i,p,v in(('slow',(65,69,72,77,81),88),('cel',(41,48),92),('bass',(29,41),100),('timp',(41,),100),('cho',(65,69,72,77),78),('horn',(60,65,69),92),('trp',(72,77),92),('glk',(89,),62),('vln',(89,93),92)):n(i,31.52,.85,p,v)
q=.30;T=32.44
for k,c in enumerate((Fc,Bb)):t=T+k*2*q;n('tub',t,.24,c[0],98);n('timp',t,.3,41,84);n('cel',t,2*q,(c[0]+12,),78);n('slow',t,2*q,[x+12 for x in c[1]],78);[n('acc',t+j*q,.12,c[1],78) for j in(.5,1.5)];n('horn',t,2*q,c[1],72)
mel('vln',T,q,((0,77,.5),(.5,79,.5),(1,81,.5),(1.5,77,.5),(2,82,.5),(2.5,84,.5),(3,86,.5),(3.5,82,.5),(4,84,1)),96);mel('flt',T,q,((0,89,.5),(.5,91,.5),(1,93,.5),(1.5,89,.5),(2,94,.5),(2.5,96,.5),(3,98,.4)),78);n('slow',33.62,.2,(60,64,67,70),60)
# H our turn: tiptoe, but the whole family; then she stops at forty
q=.30;T=33.86
for k,c in enumerate((Fc,Bb,C7)):oom(T+k*2*q,q,c,0,84,2,'tub','piz')
mel('piz',T,q,TH[:12],92);mel('fag',T,q,TH[:12],80,-12);mel('cla',T,q,TH[:12],78);mel('mbx',T,q,TH[:12],56,12)
n('piz',35.72,.2,(72,60),76);n('piz',36.06,.2,(74,62),78);n('trem',36.30,.34,(64,70,76),46);n('cele',36.36,.3,88,60)
# her cartoon: a silly galop out of the telly
q=.17
for k in range(6):r=(48,43)[k%2] if k<4 else 48;n('tub',36.66+k*2*q,.12,r,96);n('acc',36.66+(k*2+1)*q,.09,(64,67,72) if k%2==0 else (62,65,71),84)
mel('xyl',36.66,q,((0,84,.5),(.5,83,.5),(1,84,.5),(1.5,79,.5),(2,76,.5),(2.5,79,.5),(3,84,.9),(4,83,.5),(4.5,82,.5),(5,83,.5),(5.5,79,.5),(6,74,.5),(6.5,79,.5),(7,83,.9),(8,84,.5),(8.5,86,.5),(9,88,.5),(9.5,84,.5),(10,91,.5),(10.5,88,.5),(11,84,.9)),100);mel('trb',36.66,q,((3,60,.9),(7,59,.9),(11,60,.9)),88)
# still here
for t,p in((38.80,53),(39.40,57),(40.0,58)):n('fag',t,.22,p,74);n('piz',t+.30,.16,(p+7,p+12),58)
n('fag',40.58,.34,52,72)
# J who's still behind your curtain? ... and the top note
q=.33;T=41.02
for k,c in enumerate((Fc,Bb,C7)):t=T+k*2*q;oom(t,q,c,0,70);n('slow',t,2*q,c[1],44+5*k);n('cel',t,2*q,c[0]+(12 if c[0]<41 else 0),50)
mel('cla',T,q,TH[:12],76);mel('mbx',T,q,TH[:12],56,12);[n('harp',42.62+k*.045,.5,p,50+3*k) for k,p in enumerate((60,64,67,70,72,76,79,82,84))]
for i,p,v in(('slow',(65,69,72,77),82),('cel',(41,48),86),('bass',(29,41),94),('timp',(41,),92),('cho',(65,69,72),72),('horn',(60,65,69),84),('trp',(72,77),78),('glk',(89,),58),('vln',(77,81,89),86)):n(i,43.06,1.5,p,v)
arp('harp',43.08,(53,60,65,69,72,77,81,84,89),.05,1.2,70);n('mbx',44.0,.9,(89,),54)
