import numpy as np
def boing(d=.42,f0=520,f1=180):
    k=int(d*SR);tt=np.arange(k)/SR;f=f0+(f1-f0)*(tt/d)**.7
    return np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*16*tt)))/SR)*np.exp(-tt*4)*.35
def wind(d=4.4):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k);n=np.convolve(n,np.ones(60)/60,'same')
    return n*np.sin(np.pi*tt/d)**1.2*1.6
beat(0,DUR,turn=T('h0'),seed=1217,key=54)
add(sfx,wind(),0.0,.45)
for i in range(3): add(sfx,boing(.38,560+i*50,210),1.0+i*.45+.2,.35)
add(sfx,whoosh(.4),T('h0')-.15,.3)
