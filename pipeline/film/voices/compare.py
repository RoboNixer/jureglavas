import sys,os,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/jureglavas/pipeline/hr');sys.argv=['x','.']
import vo_hr as v
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from kokoro_onnx import Kokoro
K=Kokoro(os.path.expanduser('~/tts/kokoro-fp32.onnx'),os.path.expanduser('~/tts/voices.npz'))
SR=44100
def trim(a,sr):
    i=np.where(abs(a)>.012)[0];return a[max(0,i[0]-int(.02*sr)):i[-1]+int(.09*sr)]
def peq(x,f,g,q,sr=SR):
    from scipy.signal import lfilter
    A=10**(g/40);w=2*np.pi*f/sr;al=np.sin(w)/(2*q);c=np.cos(w);b=np.array([1+al*A,-2*c,1-al*A]);a=np.array([1+al/A,-2*c,1-al/A]);return lfilter(b/a[0],a/a[0],x)
def master(x):   # broadcast chain: rumble out, less mud, presence, air, gentle compression, de-ess, tiny room
    x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x);x=peq(x,180,1.5,.8);x=peq(x,350,-2.2,.9);x=peq(x,3200,1.8,.8);x=peq(x,10500,2.5,.6)
    s=sosfilt(butter(2,[5500,9500],'band',fs=SR,output='sos'),x);e=np.sqrt(np.convolve(s**2,np.ones(300)/300,'same')).clip(1e-6);t=np.percentile(e,92);x=x-s*(1-np.minimum(1,(t/e))**.6)
    x/=np.sqrt((x[abs(x)>.02]**2).mean())/.12;e=np.sqrt(np.convolve(x**2,np.ones(1300)/1300,'same')).clip(1e-6);x=x*np.minimum(1,(.10/e)**.42)
    n=int(.28*SR);r=np.random.default_rng(1).normal(size=n)*np.exp(-np.arange(n)/SR*22);r=sosfilt(butter(2,[250,6000],'band',fs=SR,output='sos'),r);r/=np.sqrt((r**2).sum());x=x+.045*fftconvolve(x,r)[:len(x)]
    return x/abs(x).max()*.9
def join(p,gaps):
    o=[]
    for a,g in zip(p,gaps):o+=[a,np.zeros(int(g*SR))]
    return np.concatenate(o)
EN=[("My mum baked her own birthday cake.",.55),("And she set a place... for each of us.",.7),("We all forgot. Each of us thought... someone else had called.",.8),("She never said a word.",.8),("So this year, I texted Memopai. And it reminded all of us.",0)]
HR=[("Mama je sama ispekla svoju rođendansku tortu.",.55),("I postavila tanjur za svakoga od nas.",.7),("Svi smo zaboravili. Svatko je mislio da je zvao netko drugi.",.8),("Nikad nam ništa nije rekla.",.8),("Zato sam ove godine poslao poruku. Memopaj. I podsjetio je sve nas.",0)]
def kok(voice,sp,rawname=False):
    st=voice
    if '*' in voice:
        st=sum(K.get_voice_style(p.split('*')[0])*float(p.split('*')[1]) for p in voice.split('+'))
    out=[]
    for t,g in EN:
        a,sr=K.create(t.replace('Memopai','Memo Pie'),voice=st,speed=sp,lang='en-gb' if voice[0]=='b' else 'en-us');out.append(resample_poly(trim(np.asarray(a,'f4'),sr),147,80))
    return join(out,[g for _,g in EN])
def sup(L,sid,sp,lang,steps=16,takes=1):
    out=[]
    for t,g in L:
        best=None
        for k in range(takes):
            a=v.gen(t,sid,sp,lang)
            if takes==1:best=(0,a);break
            e=v.wer(t,v.heard(a));best=(e,a) if best is None or e<best[0] else best
            if e==0:break
        out.append(trim(best[1],SR))
    return join(out,[g for _,g in L])
def save(n,x):
    sf.write(n+'.wav',x,SR);print(n,round(len(x)/SR,1),flush=True)
raw=lambda x:x/abs(x).max()*.85
save('EN_0_now',raw(kok('af_heart',.92)))
save('EN_1_same_woman_mastered',master(kok('af_heart',.95)))
save('EN_2_warm_blend_mastered',master(kok('af_heart*0.6+bf_emma*0.4',.95)))
save('EN_3_british_woman_mastered',master(kok('bf_emma',.98)))
save('EN_4_new_engine_woman',master(sup([(t.replace('Memopai','Memo Pie'),g) for t,g in EN],2,1.0,'en',takes=3)))
save('EN_5_new_engine_man',master(sup([(t.replace('Memopai','Memo Pie'),g) for t,g in EN],6,1.0,'en',takes=3)))
save('HR_0_now',raw(sup(HR,6,1.05,'hr',takes=5)))
save('HR_1_same_man_mastered',master(sup(HR,6,1.0,'hr',takes=5)))
save('HR_2_calm_deep_man',master(sup(HR,9,1.0,'hr',takes=5)))
save('HR_3_younger_man',master(sup(HR,5,1.0,'hr',takes=5)))
save('HR_4_woman',master(sup(HR,2,1.0,'hr',takes=5)))
