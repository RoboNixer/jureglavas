beat(0,DUR,turn=T('m1'),seed=2816,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def chomp(t,g=.26):
    for k in (0,.11): add(sfx,tone(190,.06,.012,(1,2,3))*.8,t+k,g);add(sfx,tone(95,.07,.02)*.8,t+k+.02,g)
A,B1,C1,D,E,F,EN=SC[:7]
pop(A['say'][0]['at'],.2)
for x in A['bites']: chomp(x)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2)
for m in B1['msgs']:
    if m['at']>0 and not m.get('date'): (popme if m.get('me') else pop)(b+m['at'],.22)
c=C1['t0'];m=C1['msgs'];add(sfx,whoosh(.3),c-.08,.12);pop(c+m[-1]['at'],.3);chomp(c+m[-1]['at']+1.5,.2)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+D['msgs'][0]['at']);pop(d+D['msgs'][1]['at'],.22);chime(d+D['msgs'][1]['at']+.05)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.1,.4);chime(e+.15);pop(e+E['tagAt'],.18)
f=F['t0'];add(sfx,whoosh(.5),f-.1,.18);pop(f+F['say'][0]['at'],.22);sparkle(f+.5)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
