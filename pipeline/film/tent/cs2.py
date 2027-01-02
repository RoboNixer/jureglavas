import os,sys;os.environ['FD']=sys.argv[1];os.environ['CS']='1';a0,b0,st=map(float,sys.argv[2:5]);O=sys.argv[5];C=int(sys.argv[6]);sys.argv=['x']
exec(open('comp.py').read());ts=np.arange(a0,b0,st);w,h=234,416;S=Image.new('RGB',(C*w,-(-len(ts)//C)*(h+14)));d=ImageDraw.Draw(S)
for i,t in enumerate(ts):S.paste(frame(int(t*24+1e-6)).resize((w,h)),(i%C*w,i//C*(h+14)+14));d.text((i%C*w+4,i//C*(h+14)+1),f'{t:.2f}',fill='#fff')
S.save(O,quality=88)
