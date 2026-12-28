beat(0,DUR,turn=T('s1'),seed=2820,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def clink(t,g=.12): add(sfx,tone(2350,.22,.05,(1,2))*.6,t,g);add(sfx,tone(3100,.16,.03)*.3,t+.01,g)
def squawk(t,g=.1): [add(sfx,tone(f,.11,.02,(1,2,3))*.5,t+i*.13,g) for i,f in enumerate([1250,980])]
def surf(t,g=.07): add(sfx,whoosh(1.6),t,g)
A,B2,BD,CH,LK,BE,OF,EN=SC[:8]
surf(.0,.09);clink(.15);pop(A['say'][0]['at'],.2);surf(2.6);thud(A['tipAt'],.3);add(sfx,whoosh(.35),A['tipAt']-.05,.14)
b=B2['t0'];add(sfx,whoosh(.5),b+.55,.18);squawk(b+.7);thud(b+1.25,.35);squawk(b+2.2,.07)
c=BD['t0'];add(sfx,whoosh(.5),c-.08,.14);pop(c+BD['say'][0]['at'],.2)
d=CH['t0'];add(sfx,whoosh(.5),d-.12,.2);pop(d+.7,.2);chime(d+2.6)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.14);buzz(l+.1,.4);chime(l+.15);pop(l+1.65,.2);thud(l+2.6,.25)
g=BE['t0'];sparkle(g+.1);surf(g+.2,.09);pop(g+BE['say'][0]['at'],.2);clink(g+.5)
o=OF['t0'];add(sfx,whoosh(.45),o-.06,.18);pop(o+OF['say'][0]['at'],.2);thud(o+.15,.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
