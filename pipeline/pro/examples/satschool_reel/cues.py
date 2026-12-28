beat(0,DUR,turn=T('m1'),seed=1313,key=58)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def beep(t,g=.16): [add(sfx,tone(1760,.07,.004,(1,3))*.5,t+i*.1,g) for i in range(2)]
def honk(t,g=.3): add(sfx,tone(392,.22,.01,(1,2,3,4))*.6,t,g);add(sfx,tone(494,.22,.01,(1,2,3,4))*.5,t,g)
A,AL,CH,ME,BD,EN=SC[:6]
pop(A['say'][0]['at'],.2);honk(2.55,.2);add(sfx,whoosh(.4),1.4,.12)
a=AL['t0'];add(sfx,whoosh(.35),a-.06,.18);[beep(a+.3+i*.13,.13) for i in range(7)];[beep(a+1.8+i*.42,.17) for i in range(4)];thud(a+1.78,.3)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.22);m=CH['msgs'];popme(c+m[0]['at']);pop(c+m[1]['at'],.2);chime(c+m[1]['at']+.05);popme(c+m[2]['at']);pop(c+m[3]['at'],.2)
d=ME['t0'];add(sfx,whoosh(.3),d-.06,.14);[pop(d+.25+i*.16,.15) for i in range(5)];buzz(d+.3,.3);chime(d+ME['exAt']);buzz(d+ME['exAt'],.25);thud(d+ME['zAt']+.2,.25);thud(d+ME['zAt']+.45,.25)
o=BD['t0'];add(sfx,whoosh(.4),o-.1,.2);thud(o+BD['dogAt']+.35,.35);pop(o+BD['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
