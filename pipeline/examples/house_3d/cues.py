CAPFIX={}
import numpy as np
def stomp(f=70):
    # our own 'house footstep': low thud + wooden creak
    k=int(.22*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*f*tt*(1-tt*1.5))*np.exp(-tt*22)*.5+np.sin(2*np.pi*(380+60*np.sin(tt*40))*tt)*np.exp(-tt*30)*.08)
def pop(f=600):
    k=int(.12*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*f*tt*(1-tt*3))*np.exp(-tt*35)*.3
beat(0,DUR,turn=T('s2'),seed=2007,key=54)
for i in range(6): add(sfx,stomp(62+i%2*10),.9+i*.55,.4)
add(sfx,whoosh(.4),T('h0')-.15,.3)
LL=(T('s2')-T('s1'))/3
for i in range(3): add(sfx,stomp(60),T('s1')+i*LL+.2,.35)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,pop(700),T('s3')+.8,.35)
buzz(T("s3")+1.5,.5);chime(T("s3")+1.55)
add(sfx,stomp(50),T('s4')+1.9,.55)
for i in range(3): add(sfx,stomp(55),T('s5')+.45+i*.55,.4)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
