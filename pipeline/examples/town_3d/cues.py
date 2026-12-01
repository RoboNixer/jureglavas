CAPFIX={'Memo Pie':'Memopai'}
import numpy as np
def boing(d=.55,f0=180,f1=520):
    k=int(d*SR);tt=np.arange(k)/SR;f=f0+(f1-f0)*(1-np.exp(-tt*9))+40*np.sin(2*np.pi*14*tt)*np.exp(-tt*3)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4.5)*.5
beat(0,DUR,turn=T('s4'),seed=88,key=55)
add(sfx,whoosh(.5),0.0,.25)
for dt,g in [(.85,.55),(2.62,.5),(3.08,.6)]: add(sfx,boing(),T('s1')+dt,g)
add(sfx,whoosh(.35),T('s2')-.12,.3);add(sfx,whoosh(.35),T('s3')-.12,.3)
add(sfx,whoosh(.35),T('s4')-.12,.3);chime(T('s4')+1.2)
add(sfx,whoosh(.3),T('s5')-.1,.25)
buzz(T('s6')+.05,.6);chime(T('s6')+.1);add(sfx,boing(.45,220,600),T('s6')+2.35,.35)
add(sfx,whoosh(.35),T('s7')-.12,.3)
add(sfx,whoosh(.45),T('s8')-.12,.35)
for i in range(6): add(sfx,boing(.3,600,200),T('s8')+1.4+i*.26,.22)
add(sfx,whoosh(.5),T('p1')-.1,.35)
chime(T('cta'))
