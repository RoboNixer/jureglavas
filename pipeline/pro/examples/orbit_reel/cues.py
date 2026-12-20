beat(0,DUR,turn=T('s1'),seed=1999,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def stamp(t,g=.3): add(sfx,impact(.12),t,g)
A,Bs,Dl,E,F,EN=SC[:6]
add(sfx,whoosh(.5),A['t0']+.15,.12);stamp(A['t0']+A['burnAt'],.28)
b=Bs['t0'];add(sfx,whoosh(.35),b-.08,.18);pop(b+.3,.18);pop(b+.75,.18);stamp(b+1.2,.22);stamp(b+Bs['burnAt'],.24);pop(b+Bs['tagAt'],.2)
d=Dl['t0'];add(sfx,whoosh(.35),d-.08,.16)
for i in range(3): buzz(d+.3+i*Dl['gap'],.25)
q=E['t0'];add(sfx,whoosh(.45),q-.1,.2);pop(q+.4,.2);chime(q+2.65)
g=F['t0'];add(sfx,whoosh(.35),g-.08,.16);buzz(g+.35,.4);chime(g+.4);pop(g+F['tagAt'],.24);sparkle(g+F['tagAt'])
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
