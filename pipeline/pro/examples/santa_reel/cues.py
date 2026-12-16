beat(0,DUR,turn=T('s1'),seed=1818,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def click(t,g=.3): add(sfx,bp(noise(.03),1500,6000)*env(int(.03*SR),.001,.008),t,g);add(sfx,tone(420,.06,.015,(1,2.3))*.6,t,g)
def rec(f,d,t,g=.12,bend=0):
    n=int(d*SR);x=np.arange(n)/SR
    fr=f*(1+bend*x/d)*(1+.009*np.sin(2*np.pi*5.4*x)*np.minimum(1,x*4));ph=2*np.pi*np.cumsum(fr)/SR
    w=np.sin(ph)+.22*np.sin(2*ph)+.1*np.sin(3*ph)+.05*np.random.RandomState(int(f)).randn(n)
    e=np.minimum(1,x/.03)*np.minimum(1,(d-x)/.06);add(sfx,w*e,t,g)
def sweep(t,d,f0,f1,lo=False,g=.2):
    n=int(d*SR);x=np.linspace(0,1,n);nz=noise(d)[:n];b=bp(nz,f1 if f1<f0 else f0,max(f0,f1)*2.2);add(sfx,b[:n]*np.sin(np.pi*x**.6),t,g)
A=SC[0]
# a sad, slightly flat recorder tune of our own, in the gaps
for f,d,o in ((659,.3,.0),): rec(f,.2,o,.07)
rec(587,.32,2.5,.09);rec(523,.45,2.8,.09,-.05)
B=SC[1]['t0'];pu=SC[1]['pullAt'];add(sfx,whoosh(.35),B-.08,.2);click(B+pu,.5);thud(B+pu+.3,.2);click(B+pu+.8,.45)
sweep(B+SC[1]['sinkAt'],SC[1]['flatAt']-SC[1]['sinkAt'],2600,700,g=.13)
for d in SC[1]['days'][1:]: click(B+d[0],.28)
C_=SC[2]['t0'];dr=SC[2]['drainAt'];dy=SC[2]['dryAt'];add(sfx,whoosh(.45),C_-.1,.24)
for i in range(5): add(sfx,tone(1300+i*130,.07,.02,(1,2.4))*.5,C_+.1+i*.07,.1)
t=C_+dr-.2;k=0
while t<C_+dy: 
    f=190+60*np.sin(k*1.9)+k*9;add(sfx,tone(f,.16,.05,(1,1.5))*.8,t,.17);t+=.15-.0025*k;k+=1
add(sfx,trombone([58,52],.2),C_+dy+.0,.12);thud(C_+dy,.35);add(sfx,tone(300,.2,.07,(1,2,3))*.5,C_+dy+.12,.14)
D=SC[3]['t0'];add(sfx,whoosh(.4),D-.1,.22);popme(D+.6);D2=SC[4]['t0'];add(sfx,whoosh(.3),D2,.18);pop(D2+.2);chime(D2+.25)
E_=SC[5]['t0'];pg=SC[5]['plugAt'];buzz(E_+.35,.4);chime(E_+.4);click(E_+pg-.8,.35);click(E_+pg,.55);sweep(E_+pg+.02,.75,500,2600,g=.2);sparkle(E_+pg+.55)
F=SC[6]['t0'];sl=SC[6]['slyAt'];add(sfx,whoosh(.5),F-.1,.24);pop(F+1.9,.16)
rec(523,.16,F+sl+.12,.09);rec(622,.16,F+sl+.3,.09);rec(740,.34,F+sl+.48,.1)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(T('cta')+SC[7]['psAt']-.3,.22)
