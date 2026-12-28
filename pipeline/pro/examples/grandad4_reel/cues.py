beat(0,DUR,turn=T('s1'),seed=2810,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.03,(1,3))*.9,t,g)
def snore(t,g=.2):
    k=int(.95*SR);tt=np.arange(k)/SR;am=(.5+.5*np.sign(np.sin(2*np.pi*(27+6*tt)*tt)))
    add(sfx,bp(noise(.95),180,900)*am*np.sin(np.linspace(0,np.pi,k))**1.4,t,g)
    k=int(.55*SR);tt=np.arange(k)/SR;add(sfx,np.sin(2*np.pi*np.cumsum(900-520*tt)/SR)*np.sin(np.linspace(0,np.pi,k))**2*.35,t+1.15,g*.7)
def tick(t,g=.14): add(sfx,tone(1800,.05,.02)*.6,t,g)
A,H,M,S1,CH,LK,OK,EN=SC[:8]
snore(0.0,.3);pop(.5,.18)
h=H['t0'];add(sfx,whoosh(.35),h-.1,.16)
for q in H['days']: add(sfx,scratch()[:int(.14*SR)],h+q[0],.22);pop(h+q[0]+.06,.16)
m=M['t0'];add(sfx,whoosh(.45),m-.1,.2)
y=M['yrs']
for i in range(1,5): add(sfx,bell()[:int(.4*SR)],m+y[2]+y[3]*i/4,.12)
w=m+M['wakeAt'];add(sfx,boing(),w,.3);add(sfx,boing(),w+.45,.26);pop(w+.5,.24);add(sfx,tone(2600,.3,.1,(1,2.7)),w+.95,.12)
s=S1['t0'];add(sfx,whoosh(.35),s-.08,.16);snore(s+.05,.2)
c=CH['t0'];add(sfx,whoosh(.4),c-.1,.2);pop(c+.55,.22);chime(c+3.5)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.14);buzz(l+.1,.4);chime(l+.15);[add(sfx,tone(f,.16,.05,(1,2.3)),l+1.5+i*.07,.16) for i,f in enumerate((2300,2900,2500))]
o=OK['t0'];add(sfx,whoosh(.45),o-.1,.18);snore(o+.1,.16);pop(o+.7,.18)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
