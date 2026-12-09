import numpy as np
def swish(d=.9,seed=0):
    # our own icy glide: high filtered noise sweep
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    n=r.randn(k);n=n-np.convolve(n,np.ones(8)/8,'same')
    return n*np.sin(np.pi*tt/d)**1.5*.22
def scrape(d=.35,seed=0):
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    return np.convolve(r.randn(k),np.ones(4)/4,'same')*np.exp(-tt*6)*.25
def woof(seed=0):
    k=int(.22*SR);tt=np.arange(k)/SR;f=420-180*tt/.22
    w=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+np.random.RandomState(seed).randn(k)*.25
    return np.convolve(w,np.ones(6)/6,'same')*np.sin(np.pi*tt/.22)**.5*.3
beat(0,DUR,turn=T('s2'),seed=1209,key=55)
add(sfx,swish(1.4,1),.15,.5); add(sfx,swish(1.0,2),1.6,.4); add(sfx,woof(3),2.6,.35)
add(sfx,whoosh(.4),T('s1')+1.85,.3)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.25)
buzz(T('s7')+.05,.5);chime(T('s7')+.1)
add(sfx,scrape(1.2,7),T('s7')+.95,.25)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
