F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py');m=r('mug/setb.py');sd=r('mug/body19.py')
mf=c[c.index('def mf(u,v):'):c.index("kuv(grid('mf'")]+c[c.index('def tf(u,v):'):c.index("kuv(grid('tf'")]+c[c.index('def cf(u,v):'):c.index("kuv(grid('c",c.index('def cf(u,v):'))]
b=b.replace('#HELP',cut(n13,'from scipy','#FURMAT')+cut(n13,'def slip2(','#PLANTS')).replace('#FUR',cut(bb,'def furmat(','class Dog:')).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#KNIT',cut(s,'def knitm(','def I(p)')+s[s.index('def kuv('):s.index("kuv(grid('tor'")]).replace('#MITT',mf).replace('#TWIG',cut(m,'def twig(','e=DR[\'dec\']')).replace('#SDF',"from skimage.measure import marching_cubes\n"+sd[sd.index('def sdfmesh('):sd.index('# ------------------------------------------------------------------ THE CUPS')].replace('v,f,_,_=marching_cubes(D_,0)','v,f,_,_=marching_cubes(D_,0);f=f if np.einsum("ij,ij->i",v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()>0 else f[:,::-1]'))
b=b.replace('#TRAINER',cut(r('bike/body19.py'),'def trainer(','FT=empty('))
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,H=CH,T=CT,K=CK,P=CP,N=CN)'))
