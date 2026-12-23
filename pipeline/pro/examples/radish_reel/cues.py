beat(0,DUR,turn=T('s1'),seed=2312,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def rustle(t,d,g=.08):
    n=int(d*SR);env=np.minimum(np.linspace(0,8,n),1)*np.minimum(np.linspace(8,0,n),1)
    add(sfx,lp(noise(d),3000)[:n]*env,t,g)
A,B2,LK,CH,PG,OK,EN=SC[:7]
rustle(.05,.9,.1);pop(A['say'][0]['at'],.2)
add(sfx,whoosh(.4),B2['t0']-.08,.16);thud(B2['t0']+.1,.3)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(3)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+1.95)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4);pop(p+PG['tagAt']+.05,.2)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
