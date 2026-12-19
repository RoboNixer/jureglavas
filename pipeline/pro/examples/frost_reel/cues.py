beat(0,DUR,turn=T('s1'),seed=1919,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def scrape(t,d,g=.1):
    n=int(d*SR);x=np.linspace(0,1,n);add(sfx,bp(noise(d),1800,6000)[:n]*(.5+.5*np.abs(np.sin(x*d*16*np.pi)))*np.minimum(1,x*8)*np.minimum(1,(1-x)*8),t,g)
def swish(t,g=.14): add(sfx,whoosh(.4),t,g)
A,B1,C1,C2,D1,E1,EN=SC[:7]
for k,at,d in A['tools']: scrape(A['t0']+at,d,.09)
add(sfx,tone(220,.3,.05,(1,1.2))*.5,A['t0']+1.3,.12)
b=B1['t0'];swish(b-.06,.16)
for k,at,d in B1['tools']: scrape(b+at,d,.09)
for at,_ in B1['late']: add(sfx,tone(220,.3,.05,(1,1.2))*.5,b+at,.1)
t=C1['t0'];swish(t-.1,.22);pop(t+.35,.2);t=C2['t0'];swish(t,.16);pop(t+.2);chime(t+.25)
q=D1['t0'];swish(q-.08,.16);buzz(q+.45,.4);chime(q+.5);swish(q+1.55,.18);pop(q+D1['tagAt'],.2)
f=E1['t0'];swish(f-.1,.18);swish(f+1.1,.22);sparkle(f+E1['tagAt']);scrape(f+3.0,3.0,.05);pop(f+E1['say'][0]['at'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
