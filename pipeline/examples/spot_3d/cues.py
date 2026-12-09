import numpy as np
def thunk(d=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*(70+30*np.exp(-tt*25))*tt)*np.exp(-tt*10)+np.random.RandomState(3).randn(k)*np.exp(-tt*40)*.3)*.5
def honk(d=.45):
    k=int(d*SR);tt=np.arange(k)/SR
    return (np.sign(np.sin(2*np.pi*392*tt))*.5+np.sin(2*np.pi*494*tt)*.5)*np.minimum(1,tt*40)*np.minimum(1,(d-tt)*30)*.18
def hum(d=1.,f=120):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*f*tt)*np.sin(np.pi*tt/d)*.12
beat(0,DUR,turn=T('s2'),seed=3511,key=57)
add(sfx,thunk(.5),.6,.35)
for tg in ['h0','s1','s2','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.22)
LL=(T('s2')-T('s1'))/3
add(sfx,honk(.35),T('s1')+LL*.72,.5);add(sfx,honk(.35),T('s1')+LL*.72+.45,.5)
add(sfx,thunk(.6),T('s1')+2*LL,.45)
buzz(T("s2b")+.2,.4)
buzz(T("s3")+.2,.5);chime(T("s3")+.25)
add(sfx,hum(1.2,90),T('s3')+1.8,.4)
add(sfx,hum(.8,220),T('s4')+.2,.25)
chime(T('cta'))
