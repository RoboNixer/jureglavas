import numpy as np
def jingle(d=.5,seed=0):
    # own-synth sleigh bells: a cluster of short bright inharmonic pings
    k=int(d*SR);out=np.zeros(k);rs=np.random.RandomState(seed)
    for j in range(7):
        o=int(rs.uniform(0,.18)*SR);f=rs.uniform(2600,4200);n=k-o;u=np.arange(n)/SR
        out[o:]+=(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*1.47*u))*np.exp(-u*28)
    return out*.12
def boing(d=.45,f0=180):
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(1+1.2*tt/d)*(1+.25*np.sin(2*np.pi*14*tt)*np.exp(-tt*4));ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt*5)*.3
def meow(d=.55):
    k=int(d*SR);tt=np.arange(k)/SR;f=520+260*np.sin(np.pi*tt/d)-120*tt/d;ph=2*np.pi*np.cumsum(f)/SR
    w=np.sin(ph)+.4*np.sin(2*ph)+.2*np.sin(3*ph);return w*np.sin(np.pi*tt/d)**.6*.16
beat(0,DUR,turn=T('s2'),seed=4807,key=54)
t=0.3;i=0
while t<T('s2')-.4:
    g=.75 if t<T('h1')+1.2 else .22
    add(sfx,jingle(.5,i),t,g);t+=1.2;i+=1
add(sfx,boing(),2.3,.45)
add(sfx,meow(),T('h0')+1.6,.35)
for j in range(3): add(sfx,boing(.4,160+j*40),T('s1')+1.0+j*1.0,.35)
for tg in ['h0','s1','s2','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.2)
buzz(T('s3')+1.3,.45);chime(T('s3')+1.4)
add(sfx,meow(.45),T('s4')+1.2,.3)
add(sfx,meow(.6),T('p1')+1.6,.4)
chime(T('cta'))
