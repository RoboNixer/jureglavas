import sherpa_onnx,glob,os,sys,soundfile as sf,numpy as np
from scipy.signal import resample_poly
d=glob.glob(os.path.expanduser('~/tts/asr/sherpa*/'))[0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'base.en-encoder.int8.onnx',decoder=d+'base.en-decoder.int8.onnx',tokens=d+'base.en-tokens.txt',num_threads=2)
def h(x):s=R.create_stream();s.accept_waveform(16000,x.astype('f4'));R.decode_stream(s);return s.result.text.strip()
x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,16000,sr) if sr!=44100 else resample_poly(x,160,441)
for q in sys.argv[2:]:
    a,b=map(float,q.split('-'));y=np.concatenate([np.zeros(4000),x[int(a*16000):int(b*16000)],np.zeros(8000)]);print(q,'|',h(y))
