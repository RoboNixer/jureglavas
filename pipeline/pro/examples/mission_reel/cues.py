beat(0,DUR,turn=T('s1'),seed=2818,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def bleep(t,g=.16,f=1250): add(sfx,tone(f,.09,.03,(1,2))*.7,t,g)
def static(t,d=.4,g=.1): add(sfx,bp(noise(d),900,4200)*np.sin(np.linspace(0,np.pi,int(d*SR))[:len(bp(noise(d),900,4200))]),t,g)
def quin(t,g=.14): add(sfx,tone(2525,.25,.2,(1,))*.6,t,g)
A,F1,F2,AL,CH,LK,OK,EN=SC[:8]
static(0.0,.35,.12);quin(.12,.12);pop(.5,.2)
f=F1['t0'];add(sfx,whoosh(.5),f-.1,.18);d=F1['days']
for i in range(6): bleep(f+d[2]+d[3]*(i+1)/6,.16,900+i*40)
g=F2['t0'];pop(g+.35,.18);add(sfx,tone(1320,.3,.1,(1,2)),g+F2['spareAt'],.14)
a=AL['t0'];add(sfx,whoosh(.35),a-.08,.1)
for x in AL['taps']: add(sfx,tone(420,.05,.012,(1,3))*.9,a+x,.3)
c=CH['t0'];add(sfx,whoosh(.4),c-.1,.2);pop(c+.6,.2);chime(c+3.9)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.14);buzz(l+.1,.4);chime(l+.15)
for k in range(8): add(sfx,tone(1700 if k%2 else 1400,.06,.05,(1,2)),l+1.75+k*.07,.1)
o=OK['t0'];add(sfx,whoosh(.45),o-.05,.2);sparkle(o+.3);quin(o+.1,.12)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
