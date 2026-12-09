import numpy as np
def thump(d=.25):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*(90-120*tt)*tt)*np.exp(-tt*18)*.8
def ring(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;env=((tt%0.8)<0.45).astype(float)*np.exp(-(tt%0.8)*2)
    return (np.sin(2*np.pi*1180*tt)*.5+np.sin(2*np.pi*1420*tt)*.5)*env*(np.sin(2*np.pi*22*tt)>0)*.35
def drill(d=1.4):
    k=int(d*SR);tt=np.arange(k)/SR;f=1900+300*np.sin(2*np.pi*3*tt)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*.22*np.minimum(1,tt*8)*np.minimum(1,(d-tt)*8)
beat(0,DUR,turn=T('s5'),seed=1209,key=57)
add(sfx,ring(1.2),T('h1')+2.4,.25)
add(sfx,whoosh(.35),T('s1')-.12,.35)
add(sfx,whoosh(.4),T('s2')-.12,.35)
add(sfx,siren(2.2),T('s2')+.05,.35)
add(sfx,whoosh(.35),T('s3')-.12,.35)
add(sfx,thump(),T('s4')+.05,.4)
buzz(T('s5')+.2,.6)
add(sfx,whoosh(.4),T('s6')-.12,.35)
buzz(T('s6')+.3,.5)
buzz(T('s6')+2.9,.5)
add(sfx,whoosh(.3),T('s7')-.12,.3)
add(sfx,drill(1.6),T('s8')+1.6,.35)
chime(T('cta'))
