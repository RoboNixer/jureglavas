# THE LAST PIECE, C major. The tune is always one note short: it stops on the leading note, again and again. The last note comes with the last piece.
IN.update(solo=40,trp=56,mar=12,mbx=10);[EV.setdefault(k,[]) for k in('solo','trp','mar','mbx')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.96,p+tr,v)
C1,F1,G7,Am,Dm,E7=(48,(60,64,67)),(41,(60,65,69)),(43,(59,62,65)),(45,(60,64,69)),(50,(57,62,65)),(40,(56,62,64))
TU=((0,67,.5),(.5,72,.5),(1,76,.5),(1.5,79,.5),(2,81,1),(3,79,.5),(3.5,77,.5),(4,76,.5),(4.5,74,.5),(5,71,.9));LAST=(6,72,2)
def oom(t,q,ch,v=72,beats=4):
    b,c=ch
    for k in range(beats):
        if k%2==0:n('piz',t+k*q,.2,(b if k%4==0 else b+7,),v+8)
        else:n('piz',t+k*q,.14,c,v-14)
# A the pieces rush in: harp and marimba run, strings open, the tune gallops... and stops one note early
q=.29
for k in range(24):n('mar',.02+k*.073,.12,(60,64,67,72,76,79,84,79,76,72,67,64,65,69,72,77,81,84,83,79,74,79,83,86)[k],52+1.6*k)
for k in range(12):n('harp',.02+k*.146,.8,(48,55,60,64,67,72,53,60,65,55,62,71)[k],58+2*k)
for t,(b,c),v in((0,C1,60),(.58,Am,68),(1.02,F1,76),(1.36,G7,88)):n('cel',t,.55,(b,b+12),v);n('slow',t,.55,[x+12 for x in c],v-8);n('vln',t,.55,[x+12 for x in c[1:]],v-10)
mel('flt',.05,q,TU,78,12);mel('cla',.05,q,TU,84);mel('vln',.05,q,TU,72,12);n('glk',1.48,.4,95,50);n('timp',1.36,.10,43,60);n('timp',1.48,.4,43,74)
# the hole: a bassoon looks at it
n('fag',2.30,.14,59,74);n('fag',2.52,.30,58,70)
# in my coat: caught
n('fag',3.20,.16,55,92);n('fag',3.38,.16,53,90);n('fag',3.56,.16,52,90);n('fag',3.76,.45,48,100);n('piz',3.76,.3,(48,55,64),92);n('piz',3.20,.2,(43,55),80)
# B the investigation: tiptoe in A minor, one more player for every room
q=.375
for k,c in enumerate((Am,E7,Am,Dm,E7,Am)):oom(4.64+k*2*q,q,c,74,2)
SN=((0,69,.5),(.5,71,.5),(1,72,.5),(1.5,71,.5),(2,68,1),(3,64,.5),(3.5,68,.5),(4,69,.5),(4.5,72,.5),(5,76,1),(6,77,.5),(6.5,76,.5),(7,74,.5),(7.5,72,.5),(8,71,.5),(8.5,74,.5),(9,72,.5),(9.5,71,.5),(10,69,.5),(10.5,68,.5),(11,69,.8))
mel('cla',4.64,q,SN,76);mel('mar',5.94,q,[(o-3.5,p,d) for o,p,d in SN if o>=3.5],54,12);mel('obo',7.54,q,[(o-7.5,p,d) for o,p,d in SN if o>=7.5],78,0)
n('trem',7.54,1.5,(69,72,76),44);n('piz',9.02,.2,(45,57,69),92)
n('fag',9.36,.14,57,84);n('fag',9.56,.14,56,82);n('fag',9.92,.14,52,86);n('fag',10.12,.36,45,96);n('piz',10.12,.3,(45,52),80)
# C he made one himself: a music box, slowly, and the last note is missing
for k,(o,p,d) in enumerate(((0,79,1),(1,84,1),(2,88,1),(3,86,.8),(4,83,1.4))):n('mbx',10.98+o*.40,1.4,p,74-3*k);n('cele',10.98+o*.40,1.2,p-12,44)
n('slow',10.9,2.1,(60,64),26);n('cel',10.9,2.1,45,36)
# D found it, found it, found it: the tune starts again and never gets there
for t,ch,tr,q,i in((13.36,C1,0,.30,'cla'),(14.66,F1,0,.24,'flt'),(15.64,G7,0,.40,'obo')):oom(t,q,ch,70,4);mel(i,t,q,TU[:5] if t<15 else TU,74,tr);n('mar',t+.30,.2,(84,88,91)[int(t>14)+int(t>15)],56)
n('slow',15.64,1.6,(59,62,65),36);n('cel',15.64,1.6,43,44)
# E the text: at last somebody has a plan
q=.41
for k,c in enumerate((C1,Am,F1,G7)):oom(17.46+k*2*q,q,c,68,2);n('slow',17.46+k*2*q,2*q,c[1],32);n('cel',17.46+k*2*q,2*q,c[0],44);arp('harp',17.46+k*2*q,c[1]+(c[1][0]+12,),q/2,.7,48)
mel('cla',17.46,q,TU,74);mel('cele',17.46,q,[z for z in TU if z[0]%1==0],50,12)
# F Thursday
n('slow',21.05,.85,(62,65,71),44);n('trem',21.2,.72,(62,65,71),50);n('cel',21.05,.85,43,54);n('glk',22.0,1.0,(91,95),66)
q=.20
for k in range(8):t=22.42+k*.145;n('piz',t,.12,(55,59,62,65,67,71,74,77)[k],76+4*k);n('timp',t,.10,43,50+6*k);n('mar',t,.12,(67,71,74,77,79,83,86,89)[k],60+4*k)
for t,c,v in((22.42,(62,65,71),58),(23.0,(65,71,74),72)):n('slow',t,.58,c,v);n('vln',t,.58,[x+12 for x in c],v);n('cel',t,.58,(43,55),v+8);n('horn',t,.58,c[:2],v)
for k in range(7):n('timp',23.60+k*.066,.05,43,46+7*k)
n('trem',23.60,.47,(71,74,77,83),66);n('vln',23.60,.47,(83,86),64)
# G click. And the last note, with everybody on it
T0=24.20;q=.41
for k,(b,c) in enumerate((C1,Am,F1,G7)):
    t=T0+k*(2 if k<3 else 2)*q;d=2*q if k<3 else 1.0*q;n('bass',t,d,b,112);n('cel',t,d,(b,b+12),106);n('timp',t,.5,48 if k%2==0 else 43,108-8*k);n('horn',t,d,c,94);n('slow',t,d,[x+12 for x in c],98);n('cho',t,d,[x+12 for x in c],90);n('vln',t,d,[x+12 for x in c],88)
for i,v,tr in(('vln',118,12),('flt',84,24),('trp',92,0),('glk',66,24),('horn',96,0)):n(i,T0,.40,72+tr,v);mel(i,T0+q,q*.96,TU,v,tr)
arp('harp',T0,(48,55,60,64,67,72,76,79,84,88,91,96,91,88,84,79,76,72,67,72,76,79,84,88),q/4,.7,84)
# H home, and now the tune knows how it ends
q=.50;T1=27.22
for k,(b,c) in enumerate((C1,Am,(43,(59,62,65)))):t=T1+k*2*q;oom(t,q,(b,c),70,2);n('slow',t,2*q,c,48);n('cel',t,2*q,b,60);n('horn',t,2*q,c[:2],40);arp('harp',t,c+(c[0]+12,),q/2,.9,50)
mel('vln',T1,q,TU,70,0);mel('cla',T1,q,TU,62)
F0=T1+6*q;n('bass',F0,1.1,48,92);n('cel',F0,1.1,(48,60),88);n('slow',F0,1.2,(60,64,67,72),78);n('vln',F0,1.2,(84,88),78);n('piz',F0,.4,(48,60,72),100);n('timp',F0,.7,48,82);arp('harp',F0,(60,64,67,72,76,79,84,88,91,96),.055,.9,80);n('glk',F0,.9,(84,96),74)
