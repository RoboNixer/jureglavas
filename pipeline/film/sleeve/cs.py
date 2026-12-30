# contact sheet through comp.py: python3 cs.py FD t0 t1 step out.jpg
import sys,os
os.environ['FD']=sys.argv[1];a0,b0,st0=map(float,sys.argv[2:5]);OUT_=sys.argv[5];sys.argv=['comp.py']
src=open('comp.py').read();exec(src[:src.index("FR=sorted(glob")])
ts=np.arange(a0,b0,st0);c=8;w,h=216,384;S=Image.new('RGB',(c*w,-(-len(ts)//c)*(h+16)));d=ImageDraw.Draw(S)
for i,t in enumerate(ts):S.paste(frame(int(t*FPS+1e-6)).resize((w,h)),(i%c*w,i//c*(h+16)+16));d.text((i%c*w+4,i//c*(h+16)+2),f'{t:.2f}',fill='#fff')
S.save(OUT_,quality=88)
