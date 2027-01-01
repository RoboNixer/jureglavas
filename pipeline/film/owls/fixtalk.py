import soundfile as sf,numpy as np,json
from scipy.signal import resample_poly
x,sr=sf.read('talk.wav');I=lambda t:int(t*sr)
def mv(x,a,b,to):  # take silence a..b out, put it back at 'to' (to<a)
    g=x[I(a):I(b)];return np.concatenate([x[:I(to)],g,x[I(to):I(a)],x[I(b):]])
x=mv(x,9.74,10.02,9.25);x=mv(x,25.53,25.86,25.25)
sf.write('talk.wav',x,sr);m=json.load(open('parts.json'))
for t,(a,b) in m.items():sf.write(f'l_{t}.wav',resample_poly(x[I(a):I(b)],80,147),24000)
