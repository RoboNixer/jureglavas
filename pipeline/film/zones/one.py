import sys,os
TT_=sys.argv[1].split(',');os.environ['FD']=sys.argv[2] if len(sys.argv)>2 else 'fr';sys.argv=['comp.py']
src=open('comp.py').read();exec(src[:src.index("if len(sys.argv)>1:")])
for q in TT_:frame(int(float(q)*FPS+1e-6)).save(f'full_{float(q):05.2f}.jpg',quality=93)
