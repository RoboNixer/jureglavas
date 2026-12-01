CAPFIX={}
import numpy as np
def boing(d=.55,f0=180,f1=520):
    k=int(d*SR);tt=np.arange(k)/SR;f=f0+(f1-f0)*(1-np.exp(-tt*9))+40*np.sin(2*np.pi*14*tt)*np.exp(-tt*3)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4.5)*.5
def fwip(d=.45,f0=1300,f1=260):
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(f1/f0)**(tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*3)*(1-np.exp(-tt*80))*.45
def meow(d=.5):
    k=int(d*SR);tt=np.arange(k)/SR;f=520+260*np.sin(np.pi*tt/d)
    return (np.sin(2*np.pi*np.cumsum(f)/SR)+.3*np.sin(4*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*tt/d)*.3
beat(0,DUR,turn=T('s3'),seed=311,key=57)
add(sfx,meow(),0.9,.35)
add(sfx,whoosh(.4),T('h1')-.12,.3)
add(sfx,fwip(),T('s1')+.95,.6);add(sfx,fwip(.5,1100,180),T('s1')+3.35,.6)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s4')+.05,.6);chime(T('s4')+.1)
add(sfx,boing(),T('s4')+3.05,.55)
for i in range(8): add(sfx,boing(.32,200,560),T('s5')+.7+i*.28,.22)
add(sfx,whoosh(.45),T('p1')-.1,.3);add(sfx,meow(.7),T('p1')+2.0,.3)
chime(T('cta'))
