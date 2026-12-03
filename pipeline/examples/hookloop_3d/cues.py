import numpy as np
beat(0,DUR,turn=T('s5'),seed=4747,key=50,g=.8)
def thump(f=55,d=.18,g=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*f*tt*(1-tt*1.5))*np.exp(-tt*22)*g
def tick(g=.12):
    k=int(.03*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*2200*tt)*np.exp(-tt*200)*g
def heart(t0,t1,bpm=96,g=.55):
    t=t0
    while t<t1:
        add(sfx,thump(g=g),t,1.0);add(sfx,thump(48,.16,g*.7),t+.17,1.0);t+=60/bpm
def ticks(t0,t1,step=1.0):
    t=t0
    while t<t1: add(sfx,tick(),t,1.0);t+=step
add(sfx,thump(40,.6,.9),0.0,1.0);add(sfx,whoosh(.4),0.0,.4)
heart(0.1,T('s1')-.2,96);ticks(0.05,T('s1')-.2)
add(sfx,whoosh(.6),T('s1')-.1,.45)
for tg in ['h1','s2','s3','s6']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.2,.5);buzz(T('s3')+.9,.5);chime(T('s3')+.35)
heart(T('s4'),T('s5')+.4,132,.6);ticks(T('s4'),T('s5')+.4,.33)
add(sfx,thump(70,.3,.7),T('s5')+.45,1.0);chime(T('s5')+.5)
add(sfx,whoosh(.6),T('s6')-.1,.45)
add(sfx,thump(40,.5,.7),DUR-.95,1.0);heart(DUR-.9,DUR,96);ticks(DUR-.9,DUR)
