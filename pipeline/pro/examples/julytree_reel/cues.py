beat(0,DUR,turn=T('s1'),seed=2907,key=53)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def squirt(t,g=.14):
    n=int(.3*SR);x=np.linspace(0,1,n);add(sfx,bp(noise(.3),500,2600)[:n]*np.sin(np.pi*x)**.5*(.7+.3*np.sin(x*90)),t,g)
def rub(t,d,g=.06):
    n=int(d*SR);tt=np.arange(n)/SR;add(sfx,bp(noise(d),900,3200)[:n]*np.abs(np.sin(tt*8))**1.5*np.minimum(1,np.minimum(tt/.1,(d-tt)/.1)),t,g)
def clink(t,g=.1):
    for i in range(9): add(sfx,tone(1500+((i*397)%900),.18,.05,(1,2.4))*.4,t+i*.055,g)
def meow(t,g=.12):
    n=int(.55*SR);x=np.linspace(0,1,n);f=520+230*np.sin(np.pi*x**.7);ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(k*ph)/k for k in(1,2,3,4));add(sfx,bp(s,400,2600)*np.sin(np.pi*x)**.6*.5,t,g)
A,B,C1,C2,E1,F,EN=SC[:7]
squirt(.05);rub(.35,3.8);pop(A['say'][0]['at'],.24)
b=B['t0'];add(sfx,whoosh(.3),b-.06,.18);pop(b+B['say'][0]['at'],.22)
for i,(t,_) in enumerate(B['months'][1:]): add(sfx,whoosh(.22),b+t-.06,.2);add(sfx,tone([660,784,392,523][i],.3,.1,(1,2))*.5,b+t+.02,.26);thud(b+t+.03,.14)
_z=b+B["months"][4][0];add(sfx,tone(784,.5,.2,(1,2)),_z+.1,.16);add(sfx,tone(622,.6,.25,(1,2)),_z+.38,.16);pop(b+B["say"][1]["at"],.26)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=E1['t0'];w=E1['foldAt'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.35,.4);chime(q+.4);add(sfx,whoosh(.3),q+w-.7,.2);clink(q+w+.05);add(sfx,whoosh(.5),q+w+.2,.22);add(sfx,whoosh(.4),q+w+.95,.24);thud(q+w+1.45,.34);sparkle(q+w+1.6);pop(q+E1['say'][0]['at'],.26)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);squirt(f+.1);rub(f+.5,4.4);pop(f+F['say'][0]['at'],.24);pop(f+F['say'][1]['at'],.26);meow(f+F['say'][1]['at']+.05)
chime(T('cta'));pop(EN["t0"]+EN['psAt'],.22)
