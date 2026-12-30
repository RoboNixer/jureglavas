import glob,sys
from PIL import Image
f=sorted(glob.glob('c_*.jpg'));a,b,c=map(int,sys.argv[1:4]);f=f[a:b];w,h=270,480;W=Image.new('RGB',(c*w,-(-len(f)//c)*h))
for i,p in enumerate(f):W.paste(Image.open(p).resize((w,h)),(i%c*w,i//c*h))
W.save('cs.jpg',quality=88)
