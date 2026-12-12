import numpy as np
def rewind(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;f=300+1400*tt/d;ph=np.cumsum(f)/SR;return (np.sign(np.sin(2*np.pi*ph))*.25+np.sin(2*np.pi*ph*2)*.2)*np.sin(np.pi*tt/d)*.5
def crinkle(d=.5,seed=1):
    # our own plastic-bag rustle: band-passed noise bursts
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed);n=r.randn(k);n=n-np.convolve(n,np.ones(6)/6,'same');env=np.zeros(k)
    for c in r.rand(9)*d: env+=np.exp(-np.abs(tt-c)*60)
    return n*env*.35
def thump(d=.35):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*(90-60*tt)*tt)*np.exp(-tt*10)*.9
beat(0,DUR,turn=T('s1'),seed=4747,key=57)
add(sfx,thump(),.3,.5)
for i in range(8): add(sfx,crinkle(.5,i),.35+i*.38,.35)
add(sfx,whoosh(.4),T('w1')-.12,.3)
D=T('r1')-T('w1')
for i in range(3): add(sfx,crinkle(.35,20+i),T('w1')+i*D/3+.3,.2)
add(sfx,rewind(1.6),T('r1'),.35)
add(sfx,whoosh(.35),T('s1')-.12,.3)
buzz(T('s2')+.35,.5);chime(T('s2')+.4)
add(sfx,crinkle(.4,40),T('s2')+2.1,.25)
add(sfx,whoosh(.45),T('p1')-.1,.3)
add(sfx,crinkle(.6,50),T('p1')+1.6,.3)
chime(T('cta'))
