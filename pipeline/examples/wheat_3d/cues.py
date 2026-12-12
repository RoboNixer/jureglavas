import numpy as np
def flop(d=.45):
    # our own sad slide-whistle 'flop' (falling pitch + soft thud)
    k=int(d*SR);tt=np.arange(k)/SR;f=700*np.exp(-tt*3.2)+140
    w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,tt/.02)*np.exp(-tt*2.2)*.5
    th=np.random.RandomState(4).randn(k)*np.exp(-np.maximum(0,tt-d*.8)*40)*(tt>d*.8)*.3
    return w+np.convolve(th,np.ones(30)/30,'same')
def grow(d=1.8):
    # rising shimmer for the 12-day time-lapse
    k=int(d*SR);tt=np.arange(k)/SR;f=300+900*(tt/d)**1.5
    w=sum(np.sin(2*np.pi*np.cumsum(f*m)/SR)/m for m in (1,2,3))*.18
    return w*np.minimum(1,tt/.3)*np.minimum(1,(d-tt)/.25)*(0.6+0.4*np.sin(tt*40))
def pour(d=1.4,seed=2):
    k=int(d*SR);r=np.random.RandomState(seed);n=r.randn(k)*(r.rand(k)>.85)
    tt=np.arange(k)/SR;return np.convolve(n,np.ones(4)/4,'same')*np.minimum(1,tt/.1)*np.minimum(1,(d-tt)/.3)*.3
beat(0,DUR,turn=T('s2'),seed=1212,key=57)
add(sfx,flop(),T('k1')+1.2,.5)
add(sfx,whoosh(.4),T('s1')-.15,.25)
add(sfx,whoosh(.35),T('s2')+.25,.2)
buzz(T('s4')+.05,.5);chime(T('s4')+.1)
add(sfx,pour(),T('s4')+1.0,.35)
add(sfx,grow(T('p1')-T('s5')),T('s5'),.35)
add(sfx,whoosh(.45),T('p1')-.1,.25)
chime(T('cta'))
