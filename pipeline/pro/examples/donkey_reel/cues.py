beat(0,DUR,turn=T('m1'),seed=2204,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def clop(t,g=.2):
    k=int(.07*SR);tt=np.arange(k)/SR;add(sfx,(np.sin(2*np.pi*620*tt)*.5+np.sin(2*np.pi*980*tt)*.3)*np.exp(-tt*75),t,g);add(sfx,tone(180,.08,.02)*.6,t,g)
def bell(t,g=.06): add(sfx,tone(2350,.35,.12,(1,2.7))*.5,t,g)
def crunch(t,g=.4):
    for i in range(3):
        k=int(.075*SR);tt=np.arange(k)/SR;add(sfx,lp(noise(.1),5200)[:k]*np.exp(-tt*38),t+i*.11,g*(1-.2*i))
def hum(t0,d,g=.08):
    k=int(d*SR);tt=np.arange(k)/SR;f=210+70*np.minimum(tt/.8,1);x=np.sin(2*np.pi*np.cumsum(f)/SR)*.5+np.sin(4*np.pi*np.cumsum(f)/SR)*.2;add(sfx,x*np.minimum(tt/.3,1)*np.minimum((d-tt)/.3,1),t0,g)
A,B1,C1,D1,E1,EN=SC[:6]
ea=A['eatAt'];t=.05;i=0
while t<ea: clop(t,.22 if i%2 else .17);bell(t+.02,.05) if i%2 else None;t+=.238;i+=1
add(sfx,whoosh(.6),1.5,.14);crunch(ea,.5);thud(ea+.1,.34);add(sfx,tone(196,.5,.2,(1,2,3))*.5,ea+.16,.2);pop(A['say'][0]['at'],.26)
b=B1['t0'];add(sfx,whoosh(.4),b-.08,.18);add(sfx,whoosh(.5),b+1.0,.12);pop(b+B1['say'][0]['at'],.22);thud(b+B1['offAt'],.36);add(sfx,tone(150,.5,.2,(1,2))*.5,b+B1['offAt']+.4,.18)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);popme(c+.4);pop(c+1.9,.22);chime(c+1.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.1,.4);chime(d+.15);add(sfx,whoosh(.5),d+D1['takeAt'],.16);thud(d+D1['inAt'],.36);sparkle(d+D1['inAt']+.05)
for q in range(8): add(sfx,tone(420*2**(q/8),.1,.03)*.4,d+D1['inAt']+.2+q*.11,.13)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.22);hum(e,EN['t0']-e,.05);add(sfx,whoosh(.7),e+1.1,.16)
for q in range(4): bell(e+1.3+q*.9,.05)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
