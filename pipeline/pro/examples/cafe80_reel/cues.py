beat(0,DUR,turn=T('s1'),seed=2819,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def clink(t,g=.12): add(sfx,tone(2350,.22,.05,(1,2))*.6,t,g);add(sfx,tone(3100,.16,.03)*.3,t+.01,g)
def tick(t,g=.12,f=1150): add(sfx,tone(f,.05,.012,(1,3))*.8,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
A,B2,EM,CH,LK,GR,OK,EN=SC[:8]
clink(.08,.14);pop(.5,.2)
b=B2['t0'];q=B2['say'][0]['at'];pop(b+q,.25);thud(b+q+.05,.28);clink(b+q+.9,.08)
c=EM['t0'];add(sfx,whoosh(.45),c-.08,.18)
for i in range(18): tick(c+.35+2.7*i/18,.1,900+i*18)
for s in EM['say']: pop(c+s['at'],.16)
d=CH['t0'];add(sfx,whoosh(.5),d-.12,.2);pop(d+.6,.2);chime(d+2.4)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.14);buzz(l+.1,.4);chime(l+.15);buzz(l+1.45,.25);thud(l+2.5,.25)
g=GR['t0'];add(sfx,whoosh(.45),g-.06,.18);Y=GR['yrs']
for i,y in enumerate([2030,2034,2039,2044,2049,2055,2061,2067]): pop(g+Y[2]+Y[3]*(y-2027)/45,.13)
o=OK['t0'];sparkle(o+.1);pop(o+.75,.2);clink(o+.2,.12)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
