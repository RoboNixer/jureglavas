import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
sr=48000;J=json.load(open('time.json'));T=J['T'];END=J['END']+.6;C=J['CUT'];N=int(END*sr);rng=np.random.default_rng(2)
vo=np.zeros(N);mu=np.zeros(N);fx=np.zeros(N)
def add(b,x,t,g=1):
    i=int(t*sr);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
for k,(a,b) in T.items():
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,85,'high',fs=sr,output='sos'),x);x/=np.sqrt((x[abs(x)>.02]**2).mean());add(vo,x,a,.135*(1.05 if k!='n' else 1))
# warm voices: tiny room
ir=rng.normal(size=int(.22*sr))*np.exp(-np.linspace(0,9,int(.22*sr)));ir/=np.sqrt((ir**2).sum());vo=vo+.07*fftconvolve(vo,ir)[:N]
def note(m,d,v=1):
    f=440*2**((m-69)/12);t=np.arange(int(d*sr))/sr;x=sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*t)*np.exp(-t*(1.3+.7*h)) for h,a in((1,1),(2,.38),(3,.16),(4,.07),(5,.03)))
    n=bp(rng.normal(size=len(t)),300,1800)*np.exp(-t*60)*.10;return (x+n)*np.minimum(1,t/.008)*v*np.minimum(1,(d-t)/.05)
def strg(ms,d,v):
    t=np.arange(int(d*sr))/sr;x=0
    for m in ms:
        f=440*2**((m-69)/12)
        for dt in(-.4,0,.5):x=x+sum(np.sin(2*np.pi*(f+dt)*h*t+rng.random()*6)/h**1.6 for h in range(1,7))
    return x/len(ms)/3*np.sin(np.pi*np.clip(t/d,0,1))**.7*v
turn=T['f'][0]
# suspicion: sparse pizzicato-like low notes in A minor
for i,m in enumerate((57,60,64,63)):add(mu,note(m-12,1.6),.15+i*.55,.10)
for i,m in enumerate((56,57)):add(mu,note(m-12,2,1),C[1]+.2+i*.9,.10)
for i,m in enumerate((76,72,69)):add(mu,note(m,2.4),C[2]+.2+i*.55,.07)
for i,m in enumerate((69,68,64)):add(mu,note(m,2.6),C[3]+.3+i*.7,.07)
# the answer: warm F major waltz-ish progression
bt=.44;ch=[(53,57,60,72),(55,59,62,74),(52,55,60,76),(57,60,64,72),(53,57,60,69),(55,59,62,71),(48,55,64,72),(48,55,64,76)];t=turn;i=0
while t<J['END']-.6:
    c=ch[i%8];add(mu,strg([c[0],c[1],c[2]],bt*4.4,1),t,.055+.012*min(i,4))
    for k,m in enumerate((c[0]-12,c[1],c[2],c[1]+12)):add(mu,note(m,2.6),t+k*bt,.075)
    add(mu,note(c[3],3),t,.10);
    if i>2:add(mu,note(c[3]+(4 if i%2 else 7),2.4),t+bt*2,.07)
    t+=bt*4;i+=1
ir=rng.normal(size=int(1.6*sr))*np.exp(-np.linspace(0,7,int(1.6*sr)));ir=sosfilt(butter(1,3500,fs=sr,output='sos'),ir);ir/=np.sqrt((ir**2).sum());mu=mu+.35*fftconvolve(mu,ir)[:N]
e=np.sqrt(fftconvolve(vo**2,np.ones(4800)/4800,'same').clip(0));mu*=1-.5*np.clip(e/.05,0,1)
def tick(t,g):x=bp(rng.normal(size=2400),1800,5200)*np.exp(-np.arange(2400)/160);add(fx,x,t,g)
for q in np.arange(.4,turn,.5):tick(q,.05 if q%1<.5 else .035)
def buzz(t):
    n=int(.34*sr);x=np.sign(np.sin(2*np.pi*155*np.arange(n)/sr))*.5+rng.normal(size=n)*.15;x=bp(x,120,900)*np.hanning(n)**.3;add(fx,x,t,.20);add(fx,x,t+.02,.03)

def ding(t):
    n=int(.9*sr);q=np.arange(n)/sr
    for f,d in((1318,0),(1760,.1)):add(fx,np.sin(2*np.pi*f*q)*np.exp(-q*7),t+d,.05)
ding(C[2]+.05);ding(C[6]+.45)
k=C[7]+.92;n=int(.09*sr);x=bp(rng.normal(size=n),900,4200)*np.exp(-np.linspace(0,6,n));add(fx,x[::-1],k,.16);add(fx,bp(rng.normal(size=1400),1500,6000)*np.exp(-np.arange(1400)/200),k+.09,.35)
for i,m in enumerate((84,88,91,96)):add(fx,note(m,1.4),k+.15+i*.07,.05)
y=vo+mu*.95+fx;fo=np.ones(N);q=int(.9*sr);fo[-q:]=np.linspace(1,0,q);y*=fo;y=np.tanh(y/abs(y).max()*1.25)*.82;sf.write('mix.wav',np.stack([y,y],1),sr);print(END,20*np.log10(np.sqrt((vo[vo!=0]**2).mean())/np.sqrt((mu**2).mean())))
