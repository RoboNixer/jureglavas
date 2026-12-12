import numpy as np
beat(0,DUR,turn=T('s2'),seed=1412,key=55)
def twang(f=196,d=.5,seed=0):
    # our own plucked-string 'twang' (Karplus-Strong) for the string gag
    r=np.random.RandomState(seed);N=int(SR/f);buf=r.rand(N)*2-1;k=int(d*SR);out=np.zeros(k)
    for i in range(k):
        out[i]=buf[i%N];buf[i%N]=.996*.5*(buf[i%N]+buf[(i+1)%N])
    return out*np.exp(-np.arange(k)/SR*3)*.4
add(sfx,twang(147,.6,1),0.12,.5)
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.24)
add(sfx,twang(196,.5,2),T('s1')+1.2,.4)
buzz(T('s3')+.05,.45);chime(T('s3')+.1)
for i in range(3): add(sfx,twang(165+i*30,.4,5+i),T('s4')+.5+i*.9,.3)
add(sfx,whoosh(.6),T('p1')+2.3,.28)
chime(T('cta'))
