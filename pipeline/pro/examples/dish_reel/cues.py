beat(0,DUR,turn=T('s1'),seed=1918,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def clink(t,g=.1):
    for i in range(5): add(sfx,tone(1700+((i*397)%700),.16,.05,(1,2.4))*.4,t+i*.06,g)
def slurp(t,g=.1):
    n=int(.5*SR);x=np.linspace(0,1,n);add(sfx,bp(noise(.5),300,1800)[:n]*np.abs(np.sin(x*40))*np.sin(np.pi*x),t,g)
def hum(t,d,g=.08):
    n=int(d*SR);tt=np.arange(n)/SR;add(sfx,lp(np.sin(2*np.pi*55*tt)+.5*np.sin(2*np.pi*110*tt)+noise(d)[:n]*.3,900)*np.minimum(1,tt/.4),t,g)
A,B1,C1,C2,D1,E1,EN=SC[:7]
clink(.1,.12);slurp(.6,.1);pop(A['say'][0]['at'],.22)
b=B1['t0'];add(sfx,whoosh(.3),b-.06,.18)
for k,at in B1['items']: pop(b+at,.2);clink(b+at+.05,.06)
for q in B1['say']: pop(b+q['at'],.16)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);pop(t+.35,.2);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=D1['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.8,.4);chime(q+.85);add(sfx,tone(1320,.12,.03)*.6,q+D1['pressAt'],.25);hum(q+D1['onAt'],3.4,.07);sparkle(q+D1['tagAt'])
f=E1['t0'];add(sfx,whoosh(.45),f-.1,.18);pop(f+E1['say'][0]['at'],.22);slurp(f+E1['dogAt']+.4,.16);slurp(f+E1['dogAt']+1.1,.14);pop(f+E1['say'][1]['at'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
