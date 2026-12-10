import numpy as np
def dig(seed=0):
    # our own shovel-in-snow crunch
    k=int(.18*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    n=np.convolve(r.randn(k),np.ones(3)/3,'same')
    return n*np.exp(-tt*22)*.32
def pop(f=520,seed=0):
    k=int(.12*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*(f+900*tt)*tt)*np.exp(-tt*30)*.18
def thud(seed=0):
    k=int(.3*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*70*tt)*np.exp(-tt*14)*.5+np.random.RandomState(seed).randn(k)*np.exp(-tt*40)*.15)
beat(0,DUR,turn=T('s1'),seed=1210,key=57)
for i,tt in enumerate([.3,.75,1.2,1.65,2.3,2.8,3.3]): add(sfx,dig(i),tt,.35)
f2=T('f2')
for i in range(6): add(sfx,pop(500+i*60,i),f2+.8+i*(2.6/6),.3)
add(sfx,thud(3),f2+3.95,.45)
add(sfx,whoosh(.4),T('f1')-.1,.3); add(sfx,whoosh(.4),T('s1')-.1,.3); add(sfx,whoosh(.35),T('p1')-.1,.3)
buzz(T('s4')+.05,.5);chime(T('s4')+.1)
chime(T('cta'))
