import numpy as np
beat(0,DUR,turn=T('s3'),seed=1408,key=55)
def bloop(f0,f1,d=.35):
    k=int(d*SR);tt=np.arange(k)/SR;f=np.linspace(f0,f1,k);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)*.18
add(sfx,bloop(520,140,.6),0.6,.35)          # robot powering down (left)
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.28)
buzz(T('s4')+.35,.45);chime(T('s4')+.4)
add(sfx,whoosh(.6),T('p1')+.1,.3)
for i in range(3): add(sfx,bloop(300+i*120,700+i*160,.18),T('p1')+1.6+i*.22,.25)   # robot dance blips
chime(T('cta'))
