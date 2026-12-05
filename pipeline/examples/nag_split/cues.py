import numpy as np
beat(0,DUR,turn=T('s2'),seed=1405,key=54)
def honk(d=.35):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sign(np.sin(2*np.pi*220*tt))*np.exp(-tt*3)*.10
def note(f,d=.35):
    k=int(d*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*2*f*tt))*np.exp(-tt*6)*.16
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,honk(),0.9,.35);add(sfx,honk(),T('s1')+1.6,.3);add(sfx,honk(),T('s1')+2.4,.3);add(sfx,honk(),T('s1')+3.2,.3)
buzz(T('s4')+.7,.45);chime(T('s4')+.75)
for i,f in enumerate([523,587,659,784,659,784,880]): add(sfx,note(f),T('s4')+1.6+i*.22,.28)
for i,f in enumerate([659,784,880,1046]): add(sfx,note(f),T('p1')+.4+i*.25,.25)
add(sfx,whoosh(1.0),T('p1')+.2,.35)
chime(T('cta'))
