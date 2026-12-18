beat(0,DUR,turn=T('s1'),seed=1318,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def crinkle(t,d=.35,g=.12): add(sfx,bp(noise(d),2500,9000)*env(int(d*SR),.01,.2),t,g)
A,B,C1,C2,Q,F,EN=SC[:7]
crinkle(.3);add(sfx,whoosh(.3),1.5,.18);pop(A['tagAt']+.05,.3);popme(A['say'][0]['at'],.22)
b=B['t0'];add(sfx,whoosh(.4),b-.08,.22)
for q in B['hours']: popme(b+q[3],.24)
add(sfx,impact(.16),b+B['hours'][-1][3],.25)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);pop(t+.3,.2);popme(t+1.6,.2)
t=C2['t0'];add(sfx,whoosh(.3),t,.16);popme(t+.4);pop(t+2.3);chime(t+2.35)
q=Q['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.35,.4);chime(q+.4);popme(q+1.35,.2);pop(q+2.35,.3)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.2);crinkle(f+.2);sparkle(f+.3);pop(f+.5,.2);sparkle(f+F['vaseAt'])
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
