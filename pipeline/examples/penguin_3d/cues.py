import numpy as np
def honk(d=.32,f0=430):
    # own-synth penguin honk/squawk: nasal buzzy tone with a quick downward bend
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(1.25-.35*tt/d)*(1+.03*np.sin(2*np.pi*30*tt))
    ph=2*np.pi*np.cumsum(f)/SR;w=np.sign(np.sin(ph))*.35+np.sin(ph*2)*.3+np.sin(ph*3)*.2
    env=np.minimum(1,tt/.02)*np.exp(-tt*5)
    return w*env*.2
def slide(d=.9):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k);n=np.convolve(n,np.ones(10)/10,'same')
    return n*np.sin(np.pi*tt/d)*.3
beat(0,DUR,turn=T('s2'),seed=5303,key=57)
# sound gag: penguin honks while the town is full of penguins (loud at the open, quiet under speech)
t=0.3;i=0
while t<T('s2')-.4:
    g=.7 if t<T('h1')+1.2 else .22
    add(sfx,honk(.3,380+(i%3)*70),t,g);t+=1.3;i+=1
add(sfx,slide(1.4),T('s1')+1.1,.35)
for tg in ['h0','s1','s2','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.2)
buzz(T('s3')+2.6,.45);chime(T('s3')+2.7)
for i in range(5): add(sfx,pop(),T('s5')+(i*.18+.08+.15)*2.6,.25) if 'pop' in globals() else None
add(sfx,slide(1.6),T('p1')+.1,.3);add(sfx,honk(.35,330),T('p1')+2.5,.35)
chime(T('cta'))
