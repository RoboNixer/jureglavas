beat(0,DUR,turn=T('m1'),seed=2212,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def whoof(t,g=.3):
    k=int(.5*SR);tt=np.arange(k)/SR;add(sfx,lp(noise(.5),900)[:k]*np.minimum(tt/.05,1)*np.exp(-tt*5),t,g)
def step(t,g=.12): add(sfx,tone(140,.09,.03)*.7,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
for i in range(5): step(.15+i*.38)
whoof(.35,.32);pop(A['say'][0]['at'],.24)
b=B1['t0'];add(sfx,whoosh(.4),b-.08,.18)
for i in range(3): buzz(b+.3+i*.7,.25)
thud(b+B1['tagAt'],.34)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);popme(c+.4);pop(c+1.9,.22);chime(c+1.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3);thud(d+1.9,.3);sparkle(d+1.95)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.22)
for i in range(4): step(e+.15+i*.4)
whoof(e+.3,.3);sparkle(e+1.8)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
