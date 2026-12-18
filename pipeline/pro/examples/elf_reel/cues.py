beat(0,DUR,turn=T('s1'),seed=1812,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def bell(t,g=.12):
    for i,f in enumerate([1568,2093,1760]): add(sfx,tone(f,.35,.18,(1,2.7))*.5,t+i*.09,g)
A,B,C1,C2,Dd,E,EN=SC[:7]
bell(.05,.1);add(sfx,whoosh(.4),.4,.1);pop(A['t0']+A['say'][0]['at'],.24)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2)
for d in B['days'][1:]: add(sfx,whoosh(.22),b+d[0]-.06,.12)
for q in B['say']: popme(b+q['at'],.2)
thud(b+B['note']['at'],.22)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.5);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=Dd['t0'];m=Dd['moveAt'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.25,.4);chime(q+.3);add(sfx,whoosh(.5),q+m+.4,.22);thud(q+m+1.4,.2);sparkle(q+m+1.45);bell(q+m+1.4,.08)
f=E['t0'];add(sfx,whoosh(.45),f-.1,.18);pop(f+E['say'][0]['at'],.24);add(sfx,whoosh(.5),f+E['say'][1]['at']-1.0,.2);bell(f+E['say'][1]['at']-.4,.12);pop(f+E['say'][1]['at'],.24);pop(f+E['say'][2]['at'],.28)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
