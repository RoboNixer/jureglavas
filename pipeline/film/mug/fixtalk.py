import soundfile as sf,numpy as np,json
from scipy.signal import resample_poly
x,sr=sf.read('talk0.wav');P=json.load(open('parts0.json'));f=220
def edit(a,b,ops):   # ops (t, 'cut', d) | (t,'gap',d), in order; the part keeps its total length
    y=x[int(a*sr):int(b*sr)].copy();out=[];p=0;n=len(y)
    for t,k,d in ops:
        i=int((t-a)*sr);q=y[p:i].copy();q[-f:]*=np.linspace(1,0,f);out.append(q)
        if k=='gap':out.append(np.zeros(int(d*sr)));p=i
        else:p=i+int(d*sr)
        y[p:p+f]*=np.linspace(0,1,f)
    out.append(y[p:]);z=np.concatenate(out);return z
for k,ops in(('7',[(28.765,'gap',.20),(29.33,'cut',.28)]),):
    a,b=P[k];z=edit(a,b,ops);e=min(len(x),int(a*sr)+len(z));x[int(a*sr):int(b*sr)]=0;x[int(a*sr):e]=z[:e-int(a*sr)];P[k]=[a,round(a+len(z)/sr,3)];sf.write(f'l_{k}.wav',resample_poly(z,80,147),24000)
y,_=sf.read('try0.wav');y=y[:int(5.84*sr)];i=int(13.2*sr);x[i:int(19.32*sr)]=0;x[i:i+len(y)]=y*np.sqrt((x[:i]**2).mean()/(x[:i]**2).mean());P['4']=[13.2,19.03];sf.write('l_4.wav',resample_poly(y,80,147),24000)
sf.write('talk.wav',x,sr);json.dump(P,open('parts.json','w'));print(P)
