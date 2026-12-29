# narr.py = LIVELY NARRATION, English + Croatian (owner 2026-12-29: "less gaps between the sentences and words, more interesting so its a interesting talk")
# from narr import narrate;  x,marks=narrate(parts,lang='en'|'hr',voice=...)  -> 44.1 kHz mono + [(tag,start,end)]
# parts = [(tag, "two or three connected sentences", mood, beat)]   mood: 'hook' | 'tell' | 'low' | 'up'   beat = pause AFTER the part in s (default .34; use ONE long beat per film)
# How it gets lively: (1) connected sentences are spoken in ONE take, so the melody carries over; (2) every silence is squeezed: inside a sentence max .07 s,
# a real breath where a sentence ends (.34-.45 s, '|' = .65 s); (3) several takes, keep the clear one with the most melody; (4) melody widened and the register moved per mood with Praat PSOLA; (5) broadcast chain.
import os,sys,re,numpy as np,parselmouth
from parselmouth.praat import call
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve,lfilter
SR=44100;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..','hr'))
_K=None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K=Kokoro(os.path.expanduser('~/tts/kokoro-fp32.onnx'),os.path.expanduser('~/tts/voices.npz'))
    return _K
MOOD=dict(hook=(1.10,1.38,1.0),tell=(1.08,1.28,0.0),low=(1.0,1.18,-1.2),up=(1.10,1.42,1.2))   # speed, melody width, register (semitones)
def squeeze(a,inside=.07,between=.16,thr=.016):
    n=int(.01*SR);e=np.sqrt(np.add.reduceat(a**2,np.arange(0,len(a),n))/n);q=e<max(thr*.6,.035*np.percentile(e,95));out=[];i=0;N=len(q)
    first=np.argmax(~q);last=N-np.argmax(~q[::-1])
    i=first
    while i<last:
        j=i
        while j<last and q[j]==q[i]:j+=1
        s=a[i*n:j*n]
        if q[i]:
            d=(j-i)*.01;m=d if d<=inside else (inside+(d-inside)*.25 if d<.24 else between)
            m=min(m,between);k=int(m*SR)
            if k<len(s):
                h=k//2;f=min(220,h);L=s[:h].copy();r=s[len(s)-(k-h):].copy()
                if f>4:L[-f:]*=np.linspace(1,0,f);r[:f]*=np.linspace(0,1,f)
                s=np.concatenate([L,r])
        out.append(s);i=j
    x=np.concatenate(out);f=200;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
END={'?':.42,'!':.36,'.':.34,'…':.45,'|':.65}   # breath after a sentence ends (owner, 2026-12-29 03:45: "a little more pause after a sentence ends where the pause is needed")
def phrase(a,text,scale=1.0,inside=.07):   # sentence ends get a real breath, every other silence stays tight. '|' after a sentence = a longer pause, for a punchline or a reveal
    parts=[q for q in re.findall(r'[^.!?…]+[.!?…]+["”]?\s*\|?',text)] or [text];marks=[];c=0;L=sum(len(q) for q in parts)
    for q in parts[:-1]:c+=len(q);marks.append((c/L,END['|'] if '|' in q else END[q.strip()[-1]] if q.strip()[-1] in END else .34))
    n=int(.01*SR);e=np.sqrt(np.add.reduceat(a**2,np.arange(0,len(a),n))/n);q=e<max(.0096,.035*np.percentile(e,95));N=len(q);i=int(np.argmax(~q));last=N-int(np.argmax(~q[::-1]));runs=[]
    while i<last:
        j=i
        while j<last and q[j]==q[i]:j+=1
        runs.append([bool(q[i]),i,j]);i=j
    pau=[k for k,r in enumerate(runs) if r[0]];span=max(1,last-runs[0][1]);want={};prev=-1
    for f,g in marks:   # the longest silence near where this sentence should end, always in order
        c=[(runs[k][2]-runs[k][1])*.01-1.6*abs((runs[k][1]-runs[0][1])/span-f) for k in pau if k>prev];ks=[k for k in pau if k>prev]
        if not ks:break
        b=ks[int(np.argmax(c))];want[b]=g*scale;prev=b
    out=[]
    for k,(sil,i,j) in enumerate(runs):
        x=a[i*n:j*n]
        if sil:
            d=(j-i)*.01;m=want.get(k,min(d,inside+max(0,d-inside)*.2,.12));K=int(m*SR);h=min(len(x)//2,K//2);f=min(220,h);l=x[:h].copy();r=x[len(x)-h:].copy() if h else x[:0]
            if f>4:l[-f:]*=np.linspace(1,0,f);r[:f]*=np.linspace(0,1,f)
            x=np.concatenate([l,np.zeros(max(0,K-2*h)),r])
        out.append(x)
    x=np.concatenate(out);f=200;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x,len(want),len(marks)
def rng(a):   # pitch search range around this voice's own median, so creaky word ends aren't read as octave jumps
    p=parselmouth.Sound(a.astype('f8'),SR).to_pitch(time_step=.01,pitch_floor=65,pitch_ceiling=420).selected_array['frequency'];p=p[p>0]
    md=np.median(p) if len(p)>20 else 160;return max(60,md*.6),min(500,md*1.95)
def f0(a):
    lo,hi=rng(a);p=parselmouth.Sound(a.astype('f8'),SR).to_pitch(time_step=.01,pitch_floor=lo,pitch_ceiling=hi).selected_array['frequency'];return p[p>0]
def spread(a):
    p=f0(a)
    if len(p)<20:return 0
    s=12*np.log2(p/np.median(p));return float(np.percentile(s,90)-np.percentile(s,10))
def melody(a,width,reg):
    s=parselmouth.Sound(a.astype('f8'),SR);p=f0(a)
    if len(p)<20:return a
    lo,hi=rng(a);width=max(1.0,min(width,11.0/max(3,spread(a))));md=np.median(p);man=call(s,'To Manipulation',.01,lo,hi);t=call(man,'Extract pitch tier')   # width capped at ~11 st: beyond that it sounds theatrical
    call(t,'Formula',f'{md}*2^({reg}/12)*(self/{md})^{width}');call(t,'Formula',f'max({md*.62},min({md*1.9},self))')
    call([t,man],'Replace pitch tier');return np.asarray(call(man,'Get resynthesis (overlap-add)').values[0])
def peq(x,f,g,q):
    A=10**(g/40);w=2*np.pi*f/SR;al=np.sin(w)/(2*q);c=np.cos(w);b=np.array([1+al*A,-2*c,1-al*A]);a=np.array([1+al/A,-2*c,1-al/A]);return lfilter(b/a[0],a/a[0],x)
def master(x):
    x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x);x=peq(x,180,1.5,.8);x=peq(x,350,-2.2,.9);x=peq(x,3200,1.8,.8);x=peq(x,10500,2.2,.6)
    s=sosfilt(butter(2,[5500,9500],'band',fs=SR,output='sos'),x);e=np.sqrt(np.convolve(s**2,np.ones(300)/300,'same')).clip(1e-6);t=np.percentile(e,92);x=x-s*(1-np.minimum(1,t/e)**.6)
    x/=np.sqrt((x[abs(x)>.02]**2).mean())/.12;e=np.sqrt(np.convolve(x**2,np.ones(1300)/1300,'same')).clip(1e-6);x=x*np.minimum(1,(.10/e)**.38)
    n=int(.22*SR);r=np.random.default_rng(1).normal(size=n)*np.exp(-np.arange(n)/SR*26);r=sosfilt(butter(2,[250,6000],'band',fs=SR,output='sos'),r);r/=np.sqrt((r**2).sum());x=x+.035*fftconvolve(x,r)[:len(x)]
    return x/abs(x).max()*.9
def en(text,voice,sp):
    K=kokoro();st=sum(K.get_voice_style(p.split('*')[0])*float(p.split('*')[1]) for p in voice.split('+')) if '*' in voice else voice
    a,sr=K.create(text.replace('Memopai','Memo Pie'),voice=st,speed=sp,lang='en-gb' if voice[0]=='b' else 'en-us');return resample_poly(np.asarray(a,'f4'),147,80)
def hr(text,sid,sp,takes):
    import vo_hr as v
    T=v.ear(text);c=[]
    for k in range(takes):
        a=v.gen(T,sid,sp);e=v.wer(T,v.heard(a));c.append((e,spread(a),a))
    m=min(q[0] for q in c);g=[q for q in c if q[0]<=m+.05];b=max(g,key=lambda q:q[1]);return b[2],b[0]
def narrate(parts,lang='en',voice=None,takes=4,log=True):
    out=[];marks=[];t=0
    for p in parts:
        tag,text,mood=p[:3];beat=p[3] if len(p)>3 else .34;say=re.sub(r'\s*\|\s*',' ',text).strip();sp,w,rg=MOOD[mood];e=0
        if lang=='en':a=en(say,voice or 'af_heart*0.6+bf_emma*0.4',sp)
        else:a,e=hr(say,voice or 5,sp*1.13,takes)
        s0=spread(a);a=melody(a,w,rg);a,got,need=phrase(a,text,1.15 if mood=='low' else 1.0);a=a/np.sqrt((a[abs(a)>.02*abs(a).max()/.6]**2).mean())*(.115 if mood in('hook','up') else .10)
        if log:print(tag,round(len(a)/SR,2),'s melody',round(s0,1),'->',round(spread(a),1),'st','wer',round(e,2),'pauses',f'{got}/{need}',flush=True)
        marks.append((tag,t/SR,(t+len(a))/SR));out+=[a,np.zeros(int(beat*SR))];t+=len(a)+int(beat*SR)
    return master(np.concatenate(out)),marks
# usage: python3 narr.py <projdir>   reads script.py there: LANG='en'|'hr'; VOICE=None|...; PARTS=[(tag,text,mood[,beat]),...]
# writes l_<tag>.wav (24 kHz, what score.py expects) + parts.json {tag:[start,end]} of the talk said in one go (use it to set CUT and the start times)
if __name__=='__main__':
    import json,soundfile as sf
    os.chdir(sys.argv[1]);LANG='en';VOICE=None;exec(open('script.py').read())
    x,m=narrate(PARTS,LANG,VOICE);sf.write('talk.wav',x,SR);json.dump({t:[round(a,3),round(b,3)] for t,a,b in m},open('parts.json','w'))
    for t,a,b in m:sf.write(f'l_{t}.wav',resample_poly(x[int(a*SR):int(b*SR)],80,147),24000)
    print('talk',round(len(x)/SR,1),'s')
