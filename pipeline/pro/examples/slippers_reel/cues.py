beat(0,DUR,turn=T('s1'),seed=2612,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def clomp(t,g=.18): add(sfx,tone(150,.12,.01,(1,2))*.7,t,g)
A,LK,AC,GR,SL,CH,TH,PG,OK,EN=SC[:10]
pop(A['say'][0]['at']+.05,.2);[clomp(.3+i*0.98,.14) for i in range(3)]
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.8,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
a=AC['t0'];add(sfx,whoosh(.45),a-.1,.2);[pop(a+.2+i*.26,.05) for i in range(11)]
g=GR['t0'];add(sfx,whoosh(.35),g-.08,.14);sparkle(g+.4)
s=SL['t0'];add(sfx,whoosh(.3),s-.06,.16);clomp(s+.3,.2);clomp(s+.9,.2)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);popme(c+.5);pop(c+2.35,.2);chime(c+2.4)
th=TH['t0'];add(sfx,whoosh(.3),th-.08,.14);pop(th+.2,.2);thud(th+.9,.25);chime(th+.95)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+.55,.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
