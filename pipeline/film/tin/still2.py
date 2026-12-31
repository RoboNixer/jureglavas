# Story pictures: finished look, no captions. python3 still2.py t1,t2 -> st/<t>.jpg
import subprocess,sys,os,glob,shutil
ts=sys.argv[1].split(',');os.makedirs('st',exist_ok=True)
code="import sys;sys.argv=['film.py'];exec(open('film.py').read())\nfor q in %r:pose(float(q));shoot('st/r_'+q+'.jpg',1080,1920,10)"%ts
subprocess.run(['python3','-c',code],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
os.makedirs('sf',exist_ok=True)
for q in ts:shutil.copy(f'st/r_{q}.jpg',f'sf/{int(float(q)*24+1e-6):04d}.jpg')
src=open('comp.py').read();src=src[:src.index('if len(sys.argv)>1:')].replace(':caps(im,t)',':pass').replace("def chip(tx,a_,y=300","def chip(tx,a_,y=-900").replace("if k0 in PJ and t<10:","if 0:");os.environ['FD']='sf';sys.argv=['comp.py'];exec(src)
for q in ts:frame(int(float(q)*24+1e-6)).save(f'st/{q}.jpg',quality=93)
