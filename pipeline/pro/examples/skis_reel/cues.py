beat(0,DUR,turn=T('m1'),seed=2016,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
A,B1,C1,D,E,F,EN=SC[:7]
add(sfx,whoosh(.6),.15,.16);add(sfx,whoosh(.5),2.0,.12)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B1['msgs'];popme(b+m[2]['at']);pop(b+m[4]['at'],.24);popme(b+m[5]['at']);pop(b+m[7]['at'],.26)
c=C1['t0'];m=C1['msgs'];pop(c+m[9]['at'],.26);pop(c+m[10]['at'],.2)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+.6);pop(d+3.0,.22);chime(d+3.05)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.1,.4);chime(e+.15);buzz(e+1.6,.3)
f=F['t0'];add(sfx,whoosh(.5),f-.1,.18);sparkle(f+1.0)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
