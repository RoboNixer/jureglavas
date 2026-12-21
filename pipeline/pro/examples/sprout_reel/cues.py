beat(0,DUR,turn=T('m1'),seed=2114,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def squelch(t,g=.2):
    k=int(.16*SR);tt=np.arange(k)/SR;add(sfx,np.sin(2*np.pi*np.cumsum(260+420*tt/.16)/SR)*np.exp(-tt*16)*.6+bp(noise(.16),300,1400)*np.exp(-tt*26)*.4,t,g)
def thud(t,g=.4): add(sfx,tone(95,.3,.09,(1,2))*.8,t,g)
def cheer(t,d=2.2,g=.12): x=noise(d);k=len(x);tt=np.arange(k)/SR;add(sfx,bp(x,700,3200)*np.minimum(tt/.25,1)*np.exp(-tt*1.1)*(.8+.2*np.sin(tt*38)),t,g)
A,B1,C1,D1,E1,EN=SC[:6]
for q in (.05,.65,1.25,1.85): squelch(q,.17)
add(sfx,whoosh(.75),1.95,.3);thud(2.7,.35);pop(3.0,.22)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);pop(b+.15,.2);pop(b+1.4,.22);popme(b+2.6)
for q in B1['reel'][1:5]: add(sfx,clack(),b+q[0],.26)
add(sfx,clank(),b+B1['reel'][5][0],.16);add(sfx,bell(),b+B1['reel'][5][0]+.02,.2)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);popme(c+.45);pop(c+2.0,.22);chime(c+2.05)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.1,.4);chime(d+.15);add(sfx,whoosh(.35),d+D1['dropAt']-.05,.3);thud(d+D1['dropAt']+.27,.5);squelch(d+D1['dropAt']+.3,.3)
e=E1['t0'];add(sfx,whoosh(1.3),e+.15,.34)
for i,q in enumerate((.5,.68,.95,1.15)): pop(e+q,.2)
sparkle(e+1.3);cheer(e+1.35);sparkle(e+2.55);thud(e+2.6,.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
