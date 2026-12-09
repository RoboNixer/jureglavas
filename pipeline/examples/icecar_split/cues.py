import numpy as np
beat(0,DUR,turn=T('s2'),seed=1407,key=55)
def tink(f,d=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*2.7*f*tt))*np.exp(-tt*9)*.12
def bonk(d=.3):
    k=int(d*SR);tt=np.arange(k)/SR;f=180*np.exp(-tt*6)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*10)*.35
def crack(d=.25):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.random.RandomState(3).randn(k)*np.exp(-tt*30)*.12
for i,f in enumerate([1568,2093,1760,2349]): add(sfx,tink(f),0.6+i*.35,.3)
add(sfx,crack(),1.4,.3);add(sfx,crack(),2.6,.25)
for tg in ['h1','s1','s2','s3']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,bonk(),T('s3')+1.15,.5)
buzz(T('s3')+.2,.45);chime(T('s3')+.25)
for i,f in enumerate([659,784,880,1046]): add(sfx,tink(f/2,.4),T('p1')+1.6+i*.2,.3)
add(sfx,whoosh(1.0),T('p1')+.3,.35)
chime(T('cta'))
