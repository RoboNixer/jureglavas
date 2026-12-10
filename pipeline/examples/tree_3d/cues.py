import numpy as np
def twinkle(d=.5,f0=1568):
    # tiny sleigh-bell twinkle: 3 quick high bell partials, own synthesis
    k=int(d*SR);tt=np.arange(k)/SR;w=np.zeros(k)
    for j,f in enumerate([f0,f0*1.26,f0*1.5]):
        s=int(j*.06*SR);u=tt[:k-s]
        w[s:]+=np.sin(2*np.pi*f*u)*np.exp(-u*14)*(.5+.5*np.sin(2*np.pi*f*2.01*u))
    return w*.12
def boing(f0=300,d=.6,up=1):
    k=int(d*SR);tt=np.arange(k)/SR
    f=f0*(1+(1.6 if up else -.5)*tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4)*.25
beat(0,DUR,turn=T('s2'),seed=4012,key=54)
# sound gag: a sleigh-bell twinkle every time someone 'blinks' as a tree (loud at 0.3 s, quiet under speech)
t=0.25
while t<T('s2')-.3:
    g=.6 if t<T('h1')+.8 else .2
    add(sfx,twinkle(),t,g);t+=1.1
for tg in ['h0','s1','s2','s2b','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.22)
buzz(T('s3')+.05,.45);chime(T('s3')+.15)
add(sfx,boing(520,.6,0),T('s4')+1.0,.28)
for i in range(4): add(sfx,boing(560+50*i,.35,0),T('s5')+.3+i*.48,.16)
add(sfx,twinkle(.6,1320),T('p1')+1.0,.25)
chime(T('cta'))
