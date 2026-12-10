import numpy as np
def rbeep(d=.32,f=1050):
    k=int(d*SR);tt=np.arange(k)/SR
    w=np.sign(np.sin(2*np.pi*f*tt))*.5+np.sin(2*np.pi*f*tt)*.5
    env=np.minimum(1,tt/.01)*np.minimum(1,(d-tt)/.02)
    return w*env*.16
def thud(d=.4):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*(70+50*np.exp(-tt*25))*tt)*np.exp(-tt*12)*.5
def boing(f0=300,d=.6,up=1):
    k=int(d*SR);tt=np.arange(k)/SR
    f=f0*(1+(1.6 if up else -.5)*tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4)*.25
beat(0,DUR,turn=T('s2'),seed=3607,key=55)
# reversing beeper: the sound gag, from 0.3 s, every 0.7 s while people reverse (quiet under speech)
t=0.25
while t<T('s2')-.3:
    g=.55 if t<T('h1')+.6 else .22
    add(sfx,rbeep(),t,g);t+=.7
t=T('s2b')
while t<T('s4')+.9:
    add(sfx,rbeep(.28,980),t,.12);t+=.7
for tg in ['h0','s1','s2','s2b','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.22)
add(sfx,thud(),T('s1')+(T('s2')-T('s1'))/2+1.05,.4)
buzz(T('s3')+.05,.45);chime(T('s3')+.15);chime(T('s3')+.7)
add(sfx,boing(520,.6,0),T('s4')+1.0,.28)
for i in range(4): add(sfx,boing(560+50*i,.35,0),T('s5')+.3+i*.48,.16)
add(sfx,boing(240,.8,0),T('p1')+2.2,.2)
chime(T('cta'))
