import numpy as np
def thump(d=.25):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*(90-120*tt)*tt)*np.exp(-tt*18)*.8
def ring(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;env=((tt%0.8)<0.45).astype(float)*np.exp(-(tt%0.8)*2)
    return (np.sin(2*np.pi*1180*tt)*.5+np.sin(2*np.pi*1420*tt)*.5)*env*(np.sin(2*np.pi*22*tt)>0)*.35
def knock(d=.6):
    k=int(d*SR);tt=np.arange(k)/SR;o=np.zeros(k)
    for s in (0,.18,.36):
        i=int(s*SR);n=min(k-i,int(.08*SR));o[i:i+n]+=np.sin(2*np.pi*140*tt[:n])*np.exp(-tt[:n]*60)
    return o*.8
def click(d=.15):
    k=int(d*SR);tt=np.arange(k)/SR;return np.random.RandomState(3).randn(k)*np.exp(-tt*80)*.5
beat(0,DUR,turn=T('s5'),seed=1205,key=57)
add(sfx,thump(),2.4,.35)
add(sfx,whoosh(.35),T('s1')-.12,.35)
add(sfx,ring(1.2),T('s1')+2.6,.28)
add(sfx,whoosh(.4),T('s2')-.12,.35)
add(sfx,siren(2.2),T('s2')+.05,.35)
add(sfx,whoosh(.35),T('s3')-.12,.35)
add(sfx,whoosh(.35),T('s4')-.12,.35)
add(sfx,knock(),T('s4')+.9,.45)
buzz(T('s5')+.2,.6)
add(sfx,whoosh(.4),T('s6')-.12,.35)
add(sfx,whoosh(.3),T('s7')-.12,.3)
add(sfx,whoosh(.3),T('s8')-.12,.3)
add(sfx,click(),T('s8')+1.5,.4)
add(sfx,impact(.5),T('s8')+1.6,.3)
chime(T('cta'))
