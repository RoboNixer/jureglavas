beat(0,DUR,turn=T('h2'),seed=1913,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def crinkle(t,d=.35,g=.12): add(sfx,bp(noise(d),2500,9000)*env(int(d*SR),.01,.2),t,g)
A,B2,C1,D,E,F,EN=SC[:7]
crinkle(.3);add(sfx,whoosh(.3),1.6,.16)
for p in A['poke']: crinkle(p,.25,.16);pop(p+.05,.18)
popme(A['say'][0]['at'],.2)
b=B2['t0'];add(sfx,whoosh(.4),b-.08,.2)
for m in B2['msgs']:
  if m.get('at',-1)>0 and 'date' not in m: popme(b+m['at'],.22)
pop(b+B2['tagAt'],.28)
c=C1['t0'];add(sfx,whoosh(.4),c-.1,.2);popme(c+.4,.2);pop(c+2.3,.22);chime(c+2.35)
d=D['t0'];add(sfx,whoosh(.3),d-.05,.16);pop(d+.15,.2);pop(d+1.05,.3)
e=E['t0'];add(sfx,whoosh(.3),e-.05,.16)
for i in range(5): buzz(e+.35+i*.3,.25)
chime(e+.5)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.2);crinkle(f+.2);sparkle(f+.3);pop(f+F['dogAt'],.25);sparkle(f+F['dogAt'])
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
