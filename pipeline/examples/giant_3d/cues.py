import numpy as np
def pop(f=600):
    k=int(.12*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*f*tt*(1-tt*3))*np.exp(-tt*35)*.3
def boing(d=.45,f0=180,f1=420):
    # our own 'giant pops in' sound: springy rising wobble
    k=int(d*SR);tt=np.arange(k)/SR;f=f0+(f1-f0)*(1-np.exp(-tt*9));ph=2*np.pi*np.cumsum(f*(1+.08*np.sin(2*np.pi*14*tt)))/SR
    return np.sin(ph)*np.exp(-tt*5)*.32
beat(0,DUR,turn=T('s2'),seed=2006,key=55)
for i,tp in enumerate([1.1,1.8,2.5,3.0]): add(sfx,boing(.45,160+i*30,380+i*40),tp+.2,.45)
add(sfx,whoosh(.4),T('h0')-.15,.3)
LL=(T('s2')-T('s1'))/3
for i in range(3): add(sfx,boing(.4,150,360),T('s1')+i*LL+LL*.45,.35)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T("s3")+.85,.5);chime(T("s3")+.9)
for i in range(3): add(sfx,pop(500+i*90),T('s5')+.5+i*.6,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
