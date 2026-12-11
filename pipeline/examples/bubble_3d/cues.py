import numpy as np
def bloop(f0=380,d=.28):
    # own-synth soap-bubble 'bloop': quick rising sine blip with a soft wobble
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(1+1.8*tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*10)*(1+.25*np.sin(2*np.pi*30*tt))*.22
def pop(d=.09):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k)
    return (n*np.exp(-tt*80)*.5+np.sin(2*np.pi*1400*tt)*np.exp(-tt*60))*.3
def bonk(d=.45):
    k=int(d*SR);tt=np.arange(k)/SR;f=220*(1-.4*tt/d)
    return (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(2*np.pi*np.cumsum(f*2.7)/SR))*np.exp(-tt*7)*.3
beat(0,DUR,turn=T('s2'),seed=4113,key=57)
# sound gag: a bubble bloop every 1.2 s while people roll (loud at the open, quiet under speech)
t=0.3
while t<T('s2')-.3:
    g=.55 if t<T('h1')+1.0 else .18
    add(sfx,bloop(360+(int(t*7)%4)*40),t,g);t+=1.2
for tg in ['h0','s1','s2','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.2)
add(sfx,bonk(),T('s1')+.9,.5);add(sfx,bonk(),T('s1')+2.6,.4)
buzz(T('s3')+.05,.45);chime(T('s3')+.15)
add(sfx,pop(),T('s4')+.2+1.9*.9,.35)
for i in range(5): add(sfx,pop(),T('s5')+(i*.18+.08+.15)*2.6,.3)
for i in range(3): add(sfx,bloop(420+60*i),T('p1')+.6+i*.9,.16)
chime(T('cta'))
