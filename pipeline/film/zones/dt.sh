cd ~/vid/zones; python3 mkset.py && python3 dogtest.py $1 2>&1 | grep -vE "^Fra|Saved|Time:|^$|bpy.rna" | tail -20
python3 - $1 <<'P'
import sys,os
from PIL import Image
k=sys.argv[1].split(',');n=-(-len(k)//3);W=Image.new('RGB',(1620,n*540))
for i,q in enumerate(k):
    if os.path.exists(f'd_{q}.jpg'):W.paste(Image.open(f'd_{q}.jpg'),(i%3*540,i//3*540))
W.save('ds.jpg')
P
