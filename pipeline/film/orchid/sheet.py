import sys,glob
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]));n=int(sys.argv[3]) if len(sys.argv)>3 else 6;w=int(sys.argv[4]) if len(sys.argv)>4 else 300;h=int(w*16/9);S=Image.new('RGB',(n*w,((len(F)-1)//n+1)*h))
for i,f in enumerate(F):im=Image.open(f).convert('RGB').resize((w,h));ImageDraw.Draw(im).text((8,6),f[-9:-4],fill='#f0f');S.paste(im,(i%n*w,i//n*h))
S.save(sys.argv[2],quality=88)
