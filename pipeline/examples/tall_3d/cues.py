import numpy as np
def thud(d=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*(55+40*np.exp(-tt*20))*tt)*np.exp(-tt*9)*.55
def boing(f0=300,d=.6,up=1):
    k=int(d*SR);tt=np.arange(k)/SR
    f=f0*(1+(1.6 if up else -.5)*tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4)*.25
beat(0,DUR,turn=T('s2'),seed=4433,key=54)
for i in range(3): add(sfx,thud(.5),T('h0')+.4+i*1.25,.35)
for tg in ['h0','s1','s2','s3','s3b','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.25)
add(sfx,boing(240,.7,1),T('s1')+2.6,.3)
buzz(T("s3")+.2,.5);chime(T("s3")+.25)
add(sfx,boing(260,.9,1),T('s3')+2.0,.22)
buzz(T("s3b")+.1,.5);chime(T("s3b")+.15)
add(sfx,boing(520,.6,0),T('s4')+1.0,.3)
for i in range(2): add(sfx,boing(560+60*i,.4,0),T('s5')+.2+i*.5,.2)
add(sfx,boing(260,.8,1),T('p1')+.8,.25)
chime(T('cta'))
