beat(0,DUR,turn=T('s1'),seed=1912,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def boop(t,g=.22): add(sfx,tone(1320,.08,.02)*.6,t,g);add(sfx,tone(880,.12,.04)*.4,t+.07,g)
A,Bh,Cc,C1,C2,E,F,EN=SC[:8]
add(sfx,whoosh(.4),.3,.1);pop(A['t0']+A['say'][0]['at'],.22)
b=Bh['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in Bh['say']: popme(b+q['at'],.2)
for q in Bh['bags']: thud(b+q[0]+.3,.2)
c=Cc['t0'];add(sfx,whoosh(.35),c-.08,.18)
for p in Cc['press']: boop(c+p+.22,.26)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.5);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=E['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.25,.4);chime(q+.3);thud(q+E['plugAt']+.25,.18);sparkle(q+E['tagAt']);pop(q+E['tagAt'],.24)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);pop(f+F['say'][0]['at'],.24);boop(f+F['press'][0]+.22,.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
