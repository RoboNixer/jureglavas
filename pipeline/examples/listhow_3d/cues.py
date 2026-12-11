import numpy as np
def rollrumble(d=2.6,seed=0):
    # our own paper-roll rumble: low filtered noise with a bumpy envelope
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    n=np.convolve(r.randn(k),np.ones(40)/40,'same')*6
    env=(.6+.4*np.abs(np.sin(tt*14)))*np.minimum(1,tt/.15)*np.minimum(1,(d-tt)/.4)
    return n*env*.25
def crinkle(d=.5,seed=0):
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    n=r.randn(k)*(r.rand(k)>.92);return np.convolve(n,np.ones(3)/3,'same')*np.exp(-tt*5)*.35
def woof(seed=0):
    k=int(.22*SR);tt=np.arange(k)/SR;f=420-180*tt/.22
    w=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+np.random.RandomState(seed).randn(k)*.25
    return np.convolve(w,np.ones(6)/6,'same')*np.sin(np.pi*tt/.22)**.5*.3
beat(0,DUR,turn=T('s2'),seed=1211,key=54)
add(sfx,rollrumble(3.0,1),0.0,.45); add(sfx,woof(3),1.4,.3); add(sfx,woof(4),2.3,.25)
add(sfx,whoosh(.4),T('s1')+1.95,.3)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.22)
for i in range(3): add(sfx,crinkle(.4,10+i),T('s6')+.3+i*.9,.25)
buzz(T('s7')+.05,.5);chime(T('s7')+.1)
add(sfx,crinkle(.8,20),T('s7')+1.3,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
