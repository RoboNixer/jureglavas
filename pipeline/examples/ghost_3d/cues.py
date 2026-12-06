import numpy as np
def shimmer(d=.6,f0=900,f1=2400,seed=0):
    # our own 'vanish' sparkle: rising glassy sweep with tiny ticks
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    f=f0+(f1-f0)*(tt/d);ph=2*np.pi*np.cumsum(f)/SR
    w=np.sin(ph)*.5+np.sin(ph*1.5)*.25+(r.rand(k)<.004)*r.randn(k)*1.5
    return w*np.sin(np.pi*tt/d)*.18
def pop(f=600):
    k=int(.12*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*f*tt*(1-tt*3))*np.exp(-tt*35)*.3
beat(0,DUR,turn=T('s2'),seed=1612,key=57)
for i,tp in enumerate([1.3,2.0,2.7]): add(sfx,shimmer(.6,800+i*150,2200+i*200,i),tp,.4)
add(sfx,whoosh(.4),T('h0')-.15,.3)
LL=(T('s2')-T('s1'))/3
for i in range(3): add(sfx,shimmer(.4,1200,2600,9+i),T('s1')+i*LL+LL*.15,.3)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T("s3")+1.35,.5);chime(T("s3")+1.4)
buzz(T("s3")+4.75,.5);chime(T("s3")+4.8)
add(sfx,shimmer(.7,2400,700,30),T('s4')+1.4,.5)
for i in range(5): add(sfx,pop(500+i*90),T('s5')+.6+i*.38,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
