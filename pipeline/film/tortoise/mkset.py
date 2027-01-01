F='/home/claude/mm/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');ra=r('rain/body.py');m=r('mug/body19.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py')
b=open('clive.py').read()+open('body.py').read()
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#FUR',cut(bb,'def furmat(','class Dog:')).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#KNIT',cut(s,'def knitm(','def I(p)')+s[s.index('def kuv('):s.index("kuv(grid('tor'")])
b=b.replace('#SDF','from skimage.measure import marching_cubes\n'+cut(m,'def sdfmesh(','# ------------------------------------------------------------------ THE CUPS').replace('v,f,_,_=marching_cubes(D_,0)','v,f,_,_=marching_cubes(D_,0);f=f if np.einsum("ij,ij->i",v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()>0 else f[:,::-1]'))
b=b.replace('#WMAT',cut(ra,'def wmat(','def alpham(')).replace('#HEAD',cut(ra,'def head(','PRL,PRH=head('))
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,W=CW,P=CP,H=CH)'))
