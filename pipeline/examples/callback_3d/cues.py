import numpy as np
def ring(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;env=((tt%0.8)<0.45).astype(float)*np.exp(-(tt%0.8)*2)
    return (np.sin(2*np.pi*1180*tt)*.5+np.sin(2*np.pi*1420*tt)*.5)*env*(np.sin(2*np.pi*22*tt)>0)*.35
beat(0,DUR,turn=T('s5'),seed=1201,key=55)
add(sfx,ring(1.6),0.3,.35)
add(sfx,whoosh(.35),T('s1')-.12,.35)
add(sfx,siren(2.2),T('s2')+.05,.35)
add(sfx,whoosh(.4),T('s3')-.12,.35)
add(sfx,whoosh(.35),T('s4')-.12,.35)
add(sfx,whoosh(.45),T('s5')-.12,.4)
buzz(T('s5b')+.05,.6)
add(sfx,whoosh(.35),T('s6')-.12,.35)
add(sfx,impact(.5),T('s6')+2.3,.3)
add(sfx,whoosh(.35),T('s7')-.12,.3)
chime(T('cta'))
