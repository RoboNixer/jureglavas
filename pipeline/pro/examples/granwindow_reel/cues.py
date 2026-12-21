beat(0,DUR,turn=T('m1'),seed=2119,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.2):
    k=int(.12*SR);tt=np.arange(k)/SR;add(sfx,np.sin(2*np.pi*(110*tt-180*tt*tt))*np.exp(-tt*32),t,g)
def kicks(t0,d,g=.12,f=4.1):
    for i in range(int(d*f)): thud(t0+i/f,g*(1 if i%2 else .75))
def drill(t0,d,g=.09):
    k=int(d*SR);tt=np.arange(k)/SR;x=np.sign(np.sin(2*np.pi*(170+14*np.sin(tt*21))*tt))*.35+lp(noise(d+.05),3200)[:k]*.6;add(sfx,x*np.minimum(tt/.05,1)*np.minimum((d-tt)/.08,1),t0,g)
def creak(t0,d=.5,g=.09):
    k=int(d*SR);tt=np.arange(k)/SR;add(sfx,np.sin(2*np.pi*(340*tt+260*tt*tt)+3*np.sin(2*np.pi*38*tt))*np.sin(np.pi*tt/d),t0,g)
def bark(t,g=.2):
    k=int(.13*SR);tt=np.arange(k)/SR;add(sfx,(np.sign(np.sin(2*np.pi*(420*tt-900*tt*tt)))*.4+lp(noise(.16),1800)[:k]*.7)*np.exp(-tt*22),t,g)
A,B1,C1,D1,E1,EN=SC[:6]
kicks(0,B1['t0'],.15);pop(.4,.2);add(sfx,whoosh(.6),A['bootAt'],.22);add(sfx,whoosh(.4),2.0,.12)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.18)
thud(b+B1['yankAt'],.3);add(sfx,tone(1500,.18,.05,(1,2.7))*.4,b+B1['yankAt']+.72,.2);thud(b+B1['noteOn']+.1,.25)
for v in B1['vis']: add(sfx,whoosh(.25),b+v[1],.2);thud(b+v[1]+.18,.26);kicks(b+v[1]+.3,(v[2] or v[1]+.8)-v[1]-.2,.1)
bark(b+B1['vis'][2][1]+.75);bark(b+B1['vis'][2][1]+.95,.16)
c=C1['t0'];m=C1['msgs'];add(sfx,whoosh(.3),c-.08,.14);popme(c+m[0]['at']);pop(c+m[1]['at'],.28)
d=D1['t0'];add(sfx,whoosh(.35),d-.1,.16);buzz(d+.12,.4);chime(d+.15);add(sfx,whoosh(.3),d+1.75,.16);drill(d+D1['drill'][0],D1['drill'][1]-D1['drill'][0]);thud(d+D1['fixAt'],.25);sparkle(d+D1['fixAt']+.03);pop(d+D1['tagAt'],.2)
e=E1['t0'];add(sfx,whoosh(.35),e-.1,.14);creak(e+E1['openAt']);sparkle(e+1.0);g0=e+E1['vis'][0][1];add(sfx,whoosh(.3),g0,.22);thud(g0+.18,.28);kicks(g0+.3,EN['t0']-g0-.3,.14);pop(e+2.75,.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
