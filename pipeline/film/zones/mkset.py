import sys
F='/home/claude/memo/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
j=r('jigsaw/body12.py');n13=r('bins/body13.py');s=r('sleeve/body11.py');ck=r('cuckoo/body14.py');sd=r('mug/body19.py')
mit=cut(ck,'def mf(u,v):','# ----') if 0 else ''
pre=r('jigsaw/_pre.py')+j[:j.index('# ---------------------------------------------------------------- A:')]+"""
def I(p):return os.path.abspath(p)
from skimage.measure import marching_cubes
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
"""+cut(n13,'def wood_(','def leaves(')+s[s.index('def knitm('):s.index('def I(p)')]+s[s.index('def kuv('):s.index("kuv(grid('tor'")]+sd[sd.index('def sdfmesh('):sd.index('# ------------------------------------------------------------------ THE CUPS')].replace('v,f,_,_=marching_cubes(D_,0)','v,f,_,_=marching_cubes(D_,0);f=f if np.einsum("ij,ij->i",v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()>0 else f[:,::-1]')
post=r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=ALLSETS')
body=open('rooms.py').read().replace('#DOG',open('dog.py').read())
open('set20.py','w').write(pre+"\nCA=setcol('A');A=empty('A')\n"+body+post)
open('settest.py','w').write(pre+"\nCA=setcol('A');A=empty('A')\n"+open('dog.py').read()+"\nALLSETS=dict(A=CA)\n"+post)
