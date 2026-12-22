beat(0,DUR,turn=T('m1'),seed=2012,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def sniff(t,g=.22):
    k=int(.35*SR);x=lp(noise(.4),1400)[:k]*np.sin(np.linspace(0,np.pi,k))*1.4;add(sfx,x,t,g)
def crick(t,g=.25): add(sfx,tone(320,.05,.02)*.8,t,g);add(sfx,tone(240,.05,.02)*.7,t+.07,g)
A,SCR,LK1,GD,CH,LK,OK,EN=SC[:8]
add(sfx,lp(noise(DUR),600)*.03,0,.5)  # room tone
for s in (SCR,LK1,GD): add(sfx,whoosh(.3),s['t0']-.06,.16)
for a in SCR['sniff']: sniff(SCR['t0']+a)
for i in range(3): buzz(LK1['t0']+.12+i*LK1['gap'],.25)
pop(LK1['t0']+LK1['tagAt'],.2)
crick(GD['t0']+.5)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=LK['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+LK['tagAt'],.2)
f=OK['t0'];add(sfx,whoosh(.45),f-.1,.18);sparkle(f+.5)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
