# finished look of test stills: python3 pv.py t1,t2 (reads p_*.jpg)
import sys,os,shutil,glob
os.makedirs('pv',exist_ok=True);[os.remove(p) for p in glob.glob('pv/*')];ts=[]
for q in sys.argv[1].split(','):
    h=q[-1] if q[-1] in'ab' else '';t=float(q.rstrip('ab'));k=int(t*24+1e-6);shutil.copy(f"p_{t:05.2f}{h}.jpg",f"pv/{k:04d}{h}.jpg")
    if t not in ts:ts.append(t)
os.environ['FD']='pv';sys.argv=['comp.py'];src=open('comp.py').read();exec(src[:src.index("FR=sorted(glob")])
S_=Image.new('RGB',(min(5,len(ts))*360,-(-len(ts)//5)*640))
for i,t in enumerate(ts):S_.paste(frame(int(t*24+1e-6)).resize((360,640)),(i%5*360,i//5*640))
S_.save('pv.jpg',quality=90)
