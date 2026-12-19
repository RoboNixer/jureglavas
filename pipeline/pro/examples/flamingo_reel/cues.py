beat(0,DUR,turn=T('s1'),seed=1919,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def squeak(t,g=.12): add(sfx,tone(620,.18,.04,(1,1.6))*.5,t,g)
def hiss(t,d=.8,g=.1): add(sfx,lp(noise(d),5000)*np.linspace(1,.2,int(d*SR)),t,g)
A1,A2,Bs,C1,C2,Dd,E,EN=SC[:8]
pop(A1['say'][0]['at'],.22)
for i in range(4): squeak(.4+i*.9)
add(sfx,whoosh(.35),A2['t0']-.08,.18);hiss(A2['t0']+.2,1.2,.12);pop(A2['t0']+A2['tagAt'],.2)
add(sfx,whoosh(.45),Bs['t0']-.1,.22)
add(sfx,whoosh(.45),C1['t0']-.1,.24);pop(C1['t0']+.5,.2);add(sfx,whoosh(.3),C2['t0'],.18);pop(C2['t0']+.2);chime(C2['t0']+.25)
q=Dd['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.15,.4);chime(q+.2)
for i in range(3): squeak(q+.5+i*.55,.1)
pop(q+Dd['patchAt'],.24);pop(q+Dd['tagAt'],.18)
f=E['t0'];add(sfx,whoosh(.45),f-.1,.18)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
