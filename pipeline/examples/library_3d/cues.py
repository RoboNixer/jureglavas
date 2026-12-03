import numpy as np
def ring(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;env=((tt%0.8)<0.45).astype(float)*np.exp(-(tt%0.8)*2)
    return (np.sin(2*np.pi*1180*tt)*.5+np.sin(2*np.pi*1420*tt)*.5)*env*(np.sin(2*np.pi*22*tt)>0)*.35
def thump(d=.25):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*(90-120*tt)*tt)*np.exp(-tt*18)*.8
def flips(d=3.4):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k);env=(np.sin(2*np.pi*3.2*tt)>.6).astype(float)
    return n*env*.06
beat(0,DUR,turn=T('s5'),seed=1203,key=54)
add(sfx,thump(),2.55,.35)
add(sfx,whoosh(.35),T('s1')-.12,.35)
add(sfx,ring(1.2),T('s1')+2.0,.3)
add(sfx,whoosh(.4),T('s2')-.12,.35)
add(sfx,siren(2.2),T('s2')+.05,.35)
add(sfx,whoosh(.35),T('s3')-.12,.35)
add(sfx,flips(3.4),T('s3')+.2,.4)
add(sfx,whoosh(.35),T('s4')-.12,.35)
add(sfx,whoosh(.45),T('s5')-.12,.4)
buzz(T('s5b')+.05,.6)
add(sfx,whoosh(.35),T('s6')-.12,.35)
add(sfx,impact(.5),T('s6')+2.7,.3)
add(sfx,whoosh(.35),T('s7')-.12,.3)
add(sfx,whoosh(.3),T('s8')-.12,.3)
buzz(T('s8')+1.8,.5)
chime(T('cta'))
