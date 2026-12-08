import numpy as np
def rewind(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;f=300+1400*tt/d;ph=np.cumsum(f)/SR;return (np.sign(np.sin(2*np.pi*ph))*.25+np.sin(2*np.pi*ph*2)*.2)*np.sin(np.pi*tt/d)*.5
def boing(d=.22,f0=520):
    # our own little squeaky hop (lunch box landing): falling pitch blip
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*np.exp(-tt*7);ph=np.cumsum(f)/SR;return np.sin(2*np.pi*ph)*np.exp(-tt*16)*.7
def squelch(d=.3):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(3).randn(k);n=np.convolve(n,np.ones(40)/40,'same');return n*np.exp(-tt*12)*3+np.sin(2*np.pi*(140-200*tt)*tt)*np.exp(-tt*14)*.5
beat(0,DUR,turn=T('s1'),seed=1919,key=54)
for i in range(7): add(sfx,boing(f0=480+60*(i%3)),.35+i*.42,.22)
add(sfx,squelch(),.2,.3)
add(sfx,whoosh(.4),T('h1')-.12,.3)
D=T('r1')-T('h1')
for i in range(3): add(sfx,whoosh(.25),T('h1')+i*D/3,.15)
add(sfx,rewind(1.6),T('r1'),.35)
add(sfx,whoosh(.35),T('s1')-.12,.3)
buzz(T('s2')+.35,.5);chime(T('s2')+.4)
add(sfx,whoosh(.45),T('p1')-.1,.3)
for i in range(3): add(sfx,boing(.18,700),T('p1')+2.7+i*.2,.15)
chime(T('cta'))
