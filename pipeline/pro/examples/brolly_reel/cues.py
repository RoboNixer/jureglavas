beat(0,DUR,turn=T('m1'),seed=1912,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def splash(t,g=.32):
    k=int(.5*SR);x=lp(noise(.55),2600)[:k]*np.exp(-np.arange(k)/SR*6)*1.6;add(sfx,x,t,g)
def boing(t,g=.22):
    n=int(.3*SR);tt=np.arange(n)/SR;add(sfx,np.sin(2*np.pi*(220+180*np.sin(tt*30))*tt)*np.exp(-tt*9)*.6,t,g)
A,BM,TU,WE,TH,CH,LK,OK,EN=SC[:9]
add(sfx,lp(noise(DUR),1800)*.05,0,.5)  # rain bed
splash(BM['t0']+BM['cars'][0]+.35)
for s in (BM,TU,WE,TH): add(sfx,whoosh(.3),s['t0']-.06,.16)
for s in (TU,WE,TH): boing(s['t0']+.05)
splash(TH['t0']+TH['cars'][0]+.35,.22)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=LK['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+LK['tagAt'],.2)
f=OK['t0'];add(sfx,whoosh(.45),f-.1,.18);sparkle(f+.5)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
