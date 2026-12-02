import numpy as np
def crk(d=.6):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k)
    env=np.zeros(k)
    for i in range(9):
        a=int((i*.06+np.random.RandomState(i).rand()*.03)*SR);env[a:a+int(.02*SR)]+=1
    return n*np.convolve(env,np.ones(80)/80,'same')*np.exp(-tt*2)*.6
def coo(d=.5,f=420):
    k=int(d*SR);tt=np.arange(k)/SR;fr=f*(1-.18*np.sin(np.pi*tt/d))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*(np.sin(np.pi*tt/d)**2)*(1+.4*np.sin(2*np.pi*28*tt))*.28
def pop(d=.18):
    k=int(d*SR);tt=np.arange(k)/SR;f=300+900*tt/d
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*25)*.5
def flap(d=.5):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(3).randn(k)
    return n*(0.5+0.5*np.sign(np.sin(2*np.pi*14*tt)))*np.exp(-tt*3)*.18
beat(0,DUR,turn=T('s2'),seed=412,key=55)
add(sfx,coo(),0.6,.3);add(sfx,whoosh(.4),T('h1')-.12,.3)
add(sfx,flap(),T('h1')+.6,.3)
add(sfx,crk(),T('s1')+1.25,.6);add(sfx,flap(),T('s1')+2.2,.35);add(sfx,coo(.45,380),T('s1')+3.8,.3)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+1.25,.5);chime(T('s3')+1.3)
buzz(T('s3')+3.65,.5);chime(T('s3')+3.7)
for i in range(7): add(sfx,pop(),T('s5')+.5+i*.28,.35)
add(sfx,flap(.8),T('s5')+.6,.3)
add(sfx,whoosh(.45),T('p1')-.1,.3);add(sfx,coo(.6,300),T('p1')+.9,.35)
chime(T('cta'))
