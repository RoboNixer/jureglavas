# after render: remux mix.wav at -1.5 dB with a 192 kHz limiter (0.75), the raw mix peaked at +0.3 dBTP
beat(0,DUR,turn=T('s1'),seed=1907,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def click(t,g=.3): add(sfx,bp(noise(.03),1500,6000)*env(int(.03*SR),.001,.008),t,g);add(sfx,tone(420,.06,.015,(1,2.3))*.6,t,g)
def sweep(t,d,f0,f1,g=.2):
    n=int(d*SR);x=np.linspace(0,1,n);nz=noise(d)[:n];b=bp(nz,min(f0,f1),max(f0,f1)*2.2);add(sfx,b[:n]*np.sin(np.pi*x**.6),t,g)
def gong(t,g=.2): 
    for f,a in ((880,.6),(1318,.4),(2210,.25)): add(sfx,tone(f,.9,.32,(1,2.01))*a,t,g)
A,M,K,H3,C1,C2,PK,PF,EN=SC[:9]
thud(.12,.3)
t=M['t0'];add(sfx,whoosh(.35),t-.08,.2)
for d in M['days'][1:]: click(t+d[0],.4)
for i in range(5): pop(t+M['flipAt']+i*.11+.12,.14)
t=K['t0']
for i in range(13): thud(t+.3+i*.075,.16+.1*(i<2))
t=H3['t0'];add(sfx,whoosh(.35),t-.08,.2)
for d in H3['dishes'][1:]: thud(t+d[0]+.1,.24);add(sfx,whoosh(.25),t+d[0]-.06,.16)
dm=t+H3['domeAt'];gong(dm,.16);sweep(dm+.08,.9,350,1700,g=.2)
for i in range(5): add(sfx,tone(170+40*np.sin(i*2.1),.13,.05,(1,1.5))*.8,dm+.25+i*.17,.16)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.6);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=PK['t0'];buzz(t+.3,.4);chime(t+.35)
for i in range(5): click(t+PK['tapAt']+i*PK['gap'],.4);add(sfx,tone([660,740,880,990,1108][i],.12,.05,(1,2))*.5,t+PK['tapAt']+i*PK['gap'],.2)
thud(t+PK['tapAt']+5*PK['gap']+.2,.35)
t=PF['t0'];add(sfx,whoosh(.45),t-.1,.22);sparkle(t+.45);sweep(t+PF['hugAt']-.05,.35,400,1500,g=.14);pop(t+PF['say'][0]['at'],.2)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
