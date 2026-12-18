beat(0,DUR,turn=T('s1'),seed=1912,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def bang(t,g=.45): add(sfx,impact(.3),t,g);add(sfx,lp(noise(.35),1800)*np.exp(-np.linspace(0,8,int(.35*SR))),t,g*.9);sparkle(t+.05)
def bell(t,g=.12):
    for i,f in enumerate([1568,2093,1760]): add(sfx,tone(f,.35,.18,(1,2.7))*.5,t+i*.09,g)
A1,A2,Bs,C1,C2,Dd,E,EN=SC[:8]
bell(.05,.1);pop(A1['say'][0]['at'],.22);bang(A1['bangAt']);add(sfx,whoosh(.3),A1['crownAt'],.12)
add(sfx,whoosh(.35),A2['t0']-.08,.18);pop(A2['t0']+A2['say'][0]['at'],.22)
add(sfx,whoosh(.45),Bs['t0']-.1,.22);thud(Bs['t0']+.4,.22)
add(sfx,whoosh(.45),C1['t0']-.1,.24);pop(C1['t0']+.5,.2);add(sfx,whoosh(.3),C2['t0'],.18);pop(C2['t0']+.2);chime(C2['t0']+.25)
q=Dd['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.25,.4);chime(q+.3)
for i,a in Dd['gone']: add(sfx,whoosh(.2),q+a,.08)
add(sfx,whoosh(.45),q+Dd['takeAt']+.8,.2);thud(q+Dd['tagAt'],.18)
f=E['t0'];add(sfx,whoosh(.45),f-.1,.18);bang(f+E['bangAt'],.5);pop(f+E['say'][0]['at'],.24)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
