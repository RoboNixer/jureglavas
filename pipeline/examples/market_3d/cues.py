import numpy as np
def beep(d=.09,f=2300):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*f*tt)*np.minimum(1,(d-tt)*60)*np.minimum(1,tt*400)*.45
def dingdong():
    out=np.zeros(int(1.3*SR))
    for i,f in enumerate([784,622]):
        k=int(.9*SR);tt=np.arange(k)/SR;s=(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*2*f*tt)+.15*np.sin(2*np.pi*3*f*tt))*np.exp(-tt*3.2)*.35
        o=int(i*.38*SR);out[o:o+k]+=s
    return out
def thump(d=.25):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*(90-120*tt)*tt)*np.exp(-tt*18)*.8
beat(0,DUR,turn=T('s4'),seed=1211,key=55)
# running gag: the till scanner beeps on every item from 0.1 s
for i in range(4): add(sfx,beep(),.12+i*.5,.35)
add(sfx,dingdong(),T('s2')-.35,.5)
add(sfx,whoosh(.35),T('s1')-.12,.3)
add(sfx,whoosh(.4),T('s3')-.12,.35)
add(sfx,siren(2.2),T('s3')+.05,.32)
add(sfx,whoosh(.35),T('s4')-.12,.3)
add(sfx,thump(),T('s5')+.02,.4)
add(sfx,whoosh(.4),T('s6')-.12,.3)
add(sfx,thump(.2),T('s6')+5.3,.25)
buzz(T('s7')+.2,.6)
buzz(T('s8')+.2,.6)
add(sfx,beep(.14,2300),T('s8')+3.2,.45)
chime(T('cta'))
