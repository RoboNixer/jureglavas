import sys,os
os.environ['FD']='an';sys.argv=['comp.py'];src=open('comp.py').read();exec(src[:src.index("FR=sorted(glob")])
srcf=lambda k:Image.open(f'an/{k//6*6:04d}.jpg')
from PIL import Image as Q
for part,(a,b) in enumerate(((0,15),(15,30),(30,44.2))):
    ts=np.arange(a,b,.5);c=10;w,h=198,352;S=Q.new('RGB',(c*w,-(-len(ts)//c)*(h+14)));d=ImageDraw.Draw(S)
    for i,t in enumerate(ts):S.paste(frame(int(t*FPS+1e-6)).resize((w,h)),(i%c*w,i//c*(h+14)+14));d.text((i%c*w+4,i//c*(h+14)+1),f'{t:.2f}',fill='#fff')
    S.save(f'as{part}.jpg',quality=88)
