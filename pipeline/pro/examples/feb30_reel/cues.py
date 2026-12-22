beat(0,DUR,turn=T('m1'),seed=2212,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def slap(t,g=.35):
    k=int(.09*SR);x=lp(noise(.1),1800)[:k]*np.exp(-np.arange(k)/SR*40)*2.6;add(sfx,x,t,g)
A,AL,C1,CH,LK,OK,EN=SC[:7]
slap(A['noteAt']);pop(A['say'][0]['at'],.24)
b=AL['t0'];add(sfx,whoosh(.45),b-.08,.2);pop(b+AL['c29At'],.2);pop(b+AL['c30At'],.28);add(sfx,whoosh(.25),b+AL['cirAt'],.12)
for q in AL['chips']: add(sfx,tone(880,.06,.02)*.35,b+q,.16)
c=C1['t0'];add(sfx,whoosh(.3),c-.06,.16);pop(c+C1['say'][0]['at'],.24)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=LK['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+LK['tagAt'],.2)
f=OK['t0'];add(sfx,whoosh(.45),f-.1,.18);sparkle(f+.5);pop(f+OK['say'][0]['at'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
