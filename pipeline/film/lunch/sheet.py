import sys,glob
from PIL import Image
f=sys.argv[2:];n=len(f);c=int(sys.argv[1]);w,h=360,640;W=Image.new('RGB',(c*w,-(-n//c)*h))
for i,p in enumerate(f):W.paste(Image.open(p).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
W.save('sheet.jpg',quality=88)
