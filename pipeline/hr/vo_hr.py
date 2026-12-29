# Croatian narration for the film kit. usage: python3 vo_hr.py <projdir>
# Reads <projdir>/script_hr.py:  L=[('1','Caption text','spoken text or None',speed), ...]   (optional SID=6)
# Writes l_<tag>.wav (24 kHz mono, same as the English vo.py, so score.py works unchanged) + vo_hr.json (what the checker heard).
# Spoken text is spelled for the ear: Memopaj, Votsap, numbers in words. If the third field is None the caption text is spoken with those swaps.
import sherpa_onnx,os,sys,json,re,glob,numpy as np,soundfile as sf
from scipy.signal import resample_poly
H=os.path.expanduser('~/tts/hr/');d=glob.glob(H+'sherpa-onnx-supertonic*')[0]+'/';w=H+'sherpa-onnx-whisper-small/'
TTS=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=2,provider='cpu')))
REC=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=w+'small-encoder.int8.onnx',decoder=w+'small-decoder.int8.onnx',tokens=w+'small-tokens.txt',language='hr',task='transcribe',num_threads=2)
def gen(text,sid,speed,lang='hr'):
    g=sherpa_onnx.GenerationConfig();g.sid=sid;g.num_steps=16;g.speed=speed
    g.extra={'lang':lang}      # assign the WHOLE dict: g.extra['lang']='hr' silently does nothing and gives an American r
    assert dict(g.extra)=={'lang':lang}
    return np.asarray(TTS.generate(text,g).samples,'f4')
def heard(a):
    x=resample_poly(a,160,441).astype('f4') if TTS.sample_rate==44100 else a
    s=REC.create_stream();s.set_option('max_tokens_per_second','25');s.accept_waveform(16000,np.concatenate([np.zeros(4000,'f4'),x,np.zeros(8000,'f4')]));REC.decode_stream(s);return s.result.text
N=lambda s:re.sub(r'[^a-zčćžšđ0-9 ]','',s.lower().replace('-','')).split()
def wer(a,b):
    a,b=N(a),N(b);D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,D[0]=D[0],i
        for j,y in enumerate(b,1):p,D[j]=D[j],min(D[j]+1,D[j-1]+1,p+(x!=y))
    return D[-1]/max(1,len(a))
def ear(s):return s.replace('Memopai','Memopaj').replace('WhatsAppu','Votsapu').replace('WhatsApp','Votsap')
if __name__=='__main__':
    if os.path.exists(os.path.join(sys.argv[1],'script.py')) and 'PARTS' in open(os.path.join(sys.argv[1],'script.py')).read():   # the lively way (default since 2026-12-29)
        import subprocess;sys.exit(subprocess.call([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','film','narr.py'),sys.argv[1]]))
    os.chdir(sys.argv[1]);exec(open('script_hr.py').read());SID=globals().get('SID',5);out={}
    for t,cap,spk,sp in L:
        spk=spk or ear(cap);best=None
        for k in range(9):
            a=gen(spk,SID,sp);h=heard(a);e=wer(spk,h)
            if best is None or e<best[0]:best=(e,a,h)
            if best[0]==0 and k>=1:break
        e,a,h=best;i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-1000):i[-1]+3000];a=resample_poly(a,80,147) if TTS.sample_rate==44100 else a
        sf.write(f'l_{t}.wav',a/abs(a).max()*.85,24000);out[t]=dict(said=spk,heard=h,wer=round(e,2),dur=round(len(a)/24000,2));print(t,out[t],flush=True)
    json.dump(out,open('vo_hr.json','w'),ensure_ascii=False,indent=1)
