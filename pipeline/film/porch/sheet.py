import sys,glob
from PIL import Image
f=sorted(sys.argv[1:] or glob.glob('p_*.jpg'));n=len(f);c=min(7,n);S=Image.new('RGB',(c*284,((n+c-1)//c)*504))
for i,p in enumerate(f):
    a=Image.open(p);a.thumbnail((284,504));S.paste(a,(i%c*284,i//c*504))
S.save('t.jpg')
