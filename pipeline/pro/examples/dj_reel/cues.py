beat(0,DUR,turn=T('m1'),seed=2812,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def quack(t,g=.22,f=430):
    k=int(.17*SR);tt=np.arange(k)/SR;ph=2*np.pi*np.cumsum(f*(1.12-.9*tt))/SR
    s=np.sign(np.sin(ph))*.5+np.sin(ph*2)*.3
    add(sfx,bp(s,700,2600)*np.minimum(tt/.008,1)*np.exp(-tt*13),t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.03,(1,3))*.9,t,g)
A,J,CH,LK,OK,EN=SC[:6]
pop(.45,.16);quack(.05,.3);[quack(2.95+x,.16,f) for x,f in ((0,430),(.26,480))]
j=J['t0'];add(sfx,whoosh(.35),j-.1,.18);[quack(j+x,.12,f) for x,f in ((.02,430),(1.75,390),(2.05,480),(2.3,430))]
c=CH['t0'];add(sfx,scratch(),c-.18,.35);pop(c+.7,.2);chime(c+3.4)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);buzz(l+.1,.4);chime(l+.15);thud(l+1.9,.3)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.22);sparkle(o+.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2);quack(EN['t0']+EN['psAt']+.3,.16)
