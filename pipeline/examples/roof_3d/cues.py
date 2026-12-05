import numpy as np
def zap(d=.5,seed=0):
    # our own neon 'bzzt': buzzy saw with stutter, fading
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    w=np.sign(np.sin(2*np.pi*120*tt))*.5+r.randn(k)*.3
    gate=(np.sin(2*np.pi*14*tt)>-.2).astype(float)
    return np.convolve(w*gate,np.ones(8)/8,'same')*np.exp(-tt*4)*.28
def clink(f=1800,seed=0):
    k=int(.18*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*f*tt)*np.exp(-tt*30)*.25
beat(0,DUR,turn=T('s2'),seed=1220,key=54)
for i,tp in enumerate([1.2,1.6,2.0,2.4,2.8]): add(sfx,clink(1500+i*180,i),tp,.35)
add(sfx,whoosh(.4),T('h0')-.15,.3)
LL=(T('s2')-T('s1'))/3
for i in range(3): add(sfx,clink(2200,10+i),T('s1')+i*LL+LL*.1,.4)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+2.35,.5);chime(T('s3')+2.4)
add(sfx,zap(.6,3),T('s4')+1.7,.55)
for i in range(6): add(sfx,zap(.35,20+i),T('s5')+.5+i*.32,.3)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
