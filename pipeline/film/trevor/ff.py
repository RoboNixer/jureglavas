import sys,os
os.environ.setdefault('FD','fr');TT_=[float(q) for q in sys.argv[1].split(',')];sys.argv=['x'];src=open('comp.py').read();exec(src[:src.index("if len(sys.argv)>1:")])
S=Image.new('RGB',(720*len(TT_),1280))
for i,t in enumerate(TT_):S.paste(frame(int(t*24+1e-6)).resize((720,1280),Image.LANCZOS),(i*720,0))
S.save('s.jpg',quality=90)
