import numpy as np
def boing(f0=180,d=.4):
    k=int(d*SR);tt=np.arange(k)/SR
    f=f0*(1+2.2*tt)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*7)*.35
def thud():
    k=int(.35*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*np.cumsum(70*np.exp(-tt*6))/SR)*np.exp(-tt*10)*.8)
beat(0,DUR,turn=T('s2'),seed=3088,key=57)
for i in range(6): add(sfx,boing(240+40*(i%3),.25),.9+i*.5,.22)
add(sfx,whoosh(.4),T('h0')-.15,.3)
for i in range(4): add(sfx,boing(200,.25),T('h0')+.4+i*.45,.2)
for i in range(4): add(sfx,boing(160,.3),T('s1')+(T('s2')-T('s1'))*.4+i*.42,.22)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T("s3")+.35,.5);chime(T("s3")+.4)
dur5=2.4
for i in range(3): add(sfx,thud(),T('s5')+dur5*(i*.22+.2),.7)
for i in range(4): add(sfx,boing(260,.25),T('p1')+.4+i*.38,.22)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
