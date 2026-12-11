import numpy as np
def snore(d=1.1):
    # own-synth snore: filtered noise with a slow low rumble (Dad asleep upstairs)
    k=int(d*SR);tt=np.arange(k)/SR;rng=np.random.default_rng(3);n=rng.standard_normal(k)
    n=np.convolve(n,np.ones(60)/60,'same');env=np.sin(np.pi*tt/d)**2
    return (n*(.6+.4*np.sin(2*np.pi*28*tt))+np.sin(2*np.pi*70*tt)*.3)*env*.5
def swish(d=.5,f0=3200):
    # meteor 'swish': falling filtered tone
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(1-.7*tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*6)*.12
beat(0,DUR,turn=T('s2'),seed=4242,key=54)
for t0 in [0.35,T('h0')+2.6]: add(sfx,snore(),t0,.5)
for t0 in [0.6,1.5,2.4,T('s1')+.4,T('s1')+1.6,T('s1')+3.0]: add(sfx,swish(),t0,.35)
for tg in ['s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.22)
buzz(T('s3')+.15,.45);chime(T('s3')+.25)
chime(T('cta'))
