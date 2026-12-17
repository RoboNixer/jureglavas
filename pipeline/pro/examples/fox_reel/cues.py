beat(0,DUR,turn=T('s1'),seed=1718,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def horn(t,d=.16,g=.12):
    n=int(d*SR);tt=np.arange(n)/SR;s=sum(np.sign(np.sin(2*np.pi*f*tt)) for f in(415,523))*.3;add(sfx,lp(s,2400)*np.minimum(tt/.01,1)*np.minimum((d-tt)/.03,1),t,g)
def motor(t,d,f0,f1,g=.12):
    n=int(d*SR);x=np.linspace(0,1,n);f=f0+(f1-f0)*x;ph=2*np.pi*np.cumsum(f)/SR;add(sfx,lp(np.sign(np.sin(ph))*.3+noise(d)[:n]*.1,1500)*np.sin(np.pi*x)**.4,t,g)
def water(t,d,g=.16):
    n=int(d*SR);tt=np.arange(n)/SR;add(sfx,bp(noise(d),300,2600)[:n]*(.8+.2*np.sin(tt*9))*np.minimum(1,np.minimum(tt/.15,(d-tt)/.2)),t,g)
def yip(t,g=.12):
    n=int(.13*SR);x=np.linspace(0,1,n);f=620+520*np.sin(np.pi*x);ph=2*np.pi*np.cumsum(f)/SR;add(sfx,(np.sin(ph)+.4*np.sin(2*ph))*np.sin(np.pi*x)*.5,t,g)
A,B,H,C1,C2,E1,F,EN=SC[:8]
horn(.04,.12,.1);horn(.2,.2,.1);pop(A['say'][0]['at'],.24);yip(A['say'][0]['at']+.05)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);pop(b+B['say'][0]['at'],.2);yip(b+B['dad'],.14);pop(b+B['dad'],.2);yip(b+B['cubs'][0],.1);yip(b+B['cubs'][1],.1)
h=H['t0'];add(sfx,whoosh(.35),h-.08,.2);water(h,H['t1']-h,.13);pop(h+H['say'][0]['at'],.26);yip(h+H['cubAt'],.16)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=E1['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.35,.4);chime(q+.4);motor(q+E1['win'][2],.75,120,210,.14);thud(q+E1['win'][2]+.74,.26);yip(q+E1['outAt']+.3,.1);pop(q+E1['say'][0]['at'],.26)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);sparkle(f+.15);bx=f+F['bus'][1][0];motor(bx,2.6,70,95,.16);horn(bx+.35,.12,.09);horn(bx+.52,.24,.09);pop(f+F['say'][0]['at'],.26);yip(f+F['say'][0]['at']+.05)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
