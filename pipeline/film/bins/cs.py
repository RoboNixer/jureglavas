import sys,os
os.environ['FD']=sys.argv[1];a0,b0,st0=map(float,sys.argv[2:5]);OUT_=sys.argv[5];C_=int(sys.argv[6]) if len(sys.argv)>6 else 8;sys.argv=['comp.py']
src=open('comp.py').read();exec(src[:src.index("if len(sys.argv)>1:")])
ts=np.arange(a0,b0,st0);c=C_;w,h=216,384;S=Image.new('RGB',(c*w,-(-len(ts)//c)*(h+16)));d=ImageDraw.Draw(S)
for i,t in enumerate(ts):S.paste(frame(int(t*FPS+1e-6)).resize((w,h)),(i%c*w,i//c*(h+16)+16));d.text((i%c*w+4,i//c*(h+16)+2),f'{t:.2f}',fill='#fff')
S.save(OUT_,quality=88)
