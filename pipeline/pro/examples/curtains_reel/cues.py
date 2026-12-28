beat(0,DUR,turn=T('m1'),seed=2814,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.03,(1,3))*.9,t,g)
def ring(t,g=.16):
    for k in range(5): add(sfx,tone(2300+k*170,.07,.015,(1,2))*.4,t+k*.045,g)
A,P,CH,OK,R1,EN=SC[:6]
pop(A['top']['say'][0]['at'],.2);b=A['div'][1][0];add(sfx,whoosh(.6),b,.24);ring(b+.1);ring(b+.55,.12)
p=P['t0'];add(sfx,whoosh(.3),p-.06,.14)
for i in range(0,24,4): thud(p+.3+i*P['dropGap'],.2)
for x in P['eps'][1:]: popme(p+x,.16)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.22)
for m in CH['msgs']: (popme if m['me'] else pop)(c+m['at'],.22)
chime(c+CH['msgs'][1]['at']+.05)
o=OK['t0'];add(sfx,whoosh(.3),o-.06,.14);buzz(o+.35,.4);chime(o+.4);n=OK['pings'][1]['at'];buzz(o+n,.36);chime(o+n+.05)
for i in range(6): pop(o+OK['hangAt']+i*.2,.1)
r=R1['t0'];add(sfx,whoosh(.3),r-.06,.14);add(sfx,whoosh(.6),r+1.0,.24);ring(r+1.05);ring(r+1.5,.12);pop(r+R1['bot']['say'][0]['at'],.2);sparkle(r+1.8)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
