import numpy as np
def tick(d=.06):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*1800*tt)*np.exp(-tt*80)*.25
beat(0,DUR,turn=T('r1'),seed=905,key=54)
PINGS=[2.75, E('b1')+.45+.55, T('c1')-.75+.35]
for p in PINGS: buzz(p,.55);chime(p+.05)
add(sfx,whoosh(.4),E('b1')+.45-.12,.3);add(sfx,whoosh(.4),T('c1')-.75-.12,.3);add(sfx,whoosh(.35),T('d1')-.3-.1,.3)
add(sfx,whoosh(.5),T('r1')-.1,.35)
for i in range(3): chime(T('r1')+.15+i*.35)
add(sfx,whoosh(.4),T('r2')-.1,.3)
for i in range(3): add(sfx,tick(),T('r2')+1.5+i*.45,.5)
chime(T('r2')+3.1)
LL=(T('cta')-T('r3'))/3
for i in range(3): add(sfx,whoosh(.25),T('r3')+i*LL-.05,.25);chime(T('r3')+i*LL+.2)
chime(T('cta'))
