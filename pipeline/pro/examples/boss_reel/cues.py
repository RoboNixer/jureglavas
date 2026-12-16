# after render: remux mix.wav with a limiter (peak)
beat(0,DUR,turn=T('s1'),seed=2217,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def click(t,g=.3): add(sfx,bp(noise(.03),1500,6000)*env(int(.03*SR),.001,.008),t,g);add(sfx,tone(420,.06,.015,(1,2.3))*.6,t,g)
def slap(t,g=.3): add(sfx,bp(noise(.06),900,5000)*env(int(.06*SR),.001,.016),t,g);add(sfx,tone(230,.08,.02,(1,1.7))*.6,t,g)
def sweep(t,d,f0,f1,g=.2):
    n=int(d*SR);x=np.linspace(0,1,n);nz=noise(d)[:n];b=bp(nz,min(f0,f1),max(f0,f1)*2.2);add(sfx,b[:n]*np.sin(np.pi*x**.6),t,g)
def glide(t,d,f0,f1,g=.16):
    n=int(d*SR);x=np.linspace(0,1,n);f=f0+(f1-f0)*np.sin(np.pi*x);ph=2*np.pi*np.cumsum(f)/SR;add(sfx,(np.sin(ph)+.2*np.sin(2*ph))*np.sin(np.pi*x)**.5*.5,t,g)
def keys(t,d,g=.1):
    k=t;i=0
    while k<t+d: click(k,g*(.7+.3*((i*7)%3)/2));k+=.085+.05*((i*5)%4)/3;i+=1
def knock(t,g=.3):
    for i in range(3): add(sfx,tone(310,.09,.02,(1,2.4,3.7))*.8,t+i*.15,g);add(sfx,bp(noise(.03),800,3000)*env(int(.03*SR),.001,.01),t+i*.15,g*.5)
A,SL,O1,C1,C2,O2,F,EN=SC[:8]
keys(.0,1.0,.16);pop(A['say'][0]['at'],.18);slap(A['notes'][1]+.18,.34);slap(A['notes'][2]+.18,.4);keys(1.8,1.0,.1)
t=SL['t0'];add(sfx,whoosh(.4),t-.1,.22);sweep(t,1.9,500,1500,g=.1);q=t+SL['loopAt'];glide(q,SL['loopDur'],320,980,g=.22);thud(q+SL['loopDur'],.34);pop(t+SL['say'][0]['at'],.2)
t=O1['t0'];add(sfx,whoosh(.35),t-.08,.18);click(t+O1['laterAt']+.08,.45);d=t+O1['darkAt'];click(d,.4);thud(d+.05,.28);pop(d+.5,.12)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=O2['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.25,.4);chime(t+.3);click(t+O2['setAt'],.45);chime(t+O2['setAt']+.05);glide(t+O2['setAt']+.4,.4,500,240,g=.14)
t=F['t0'];add(sfx,whoosh(.45),t-.1,.2);sparkle(t+.2);knock(t+F['peekAt']+.12,.34);pop(t+F['say'][0]['at'],.16);pop(t+F['say'][1]['at'],.2);sweep(t+F['shutAt']-.05,.45,500,2400,g=.34);thud(t+F['shutAt']+.36,.22)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
