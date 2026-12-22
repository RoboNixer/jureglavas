beat(0,DUR,turn=T('s1'),seed=2212,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def roll(t,d,g=.1):
    n=int(d*SR);x=np.arange(n)/SR;env=np.minimum(np.linspace(0,6,n),1)*np.minimum(np.linspace(6,0,n),1)
    add(sfx,lp(noise(d),900)[:n]*env*(.6+.4*np.abs(np.sin(x*4.6))),t,g)
def clack(t,d,g=.12):
    k=t
    while k<t+d: add(sfx,tone(180,.06,.005,(1,2))*.8,k,g);add(sfx,tone(170,.06,.005,(1,2))*.7,k+.14,g);k+=1.1
A,ST,LK,CH,PG,OK,EN=SC[:7]
roll(.05,A['t1']-.1,.12);pop(A['say'][0]['at'],.2)
add(sfx,whoosh(.4),ST['t0']-.08,.16);thud(ST['t0']+.1,.3)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(3)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+2.0)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4);pop(p+PG['tagAt']+.05,.2)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);roll(o,OK['t1']-o-.1,.07);clack(o+.2,OK['t1']-o-.4,.1)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
