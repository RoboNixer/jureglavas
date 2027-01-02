F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py');sd=r('mug/body19.py');pa=r('parcel/body.py');el=r('elephant/body.py');rn=r('rain/body.py')
mf=c[c.index('def mf(u,v):'):c.index("kuv(grid('mf'")]+c[c.index('def tf(u,v):'):c.index("kuv(grid('tf'")]+c[c.index('def cf(u,v):'):c.index("kuv(grid('c",c.index('def cf(u,v):'))]
hd=cut(pa,'def ehead(','def torso(')+cut(pa,'def torso(','class Man:')+cut(pa,'class Man:','# ------------------------------------------------------------------ hands for close-ups')
hn=cut(pa,'def hand(','# ------------------------------------------------------------------ THE PARCEL')
b=b.replace('#HELP',cut(n13,'from scipy','#FURMAT')).replace('#FUR',cut(bb,'def furmat(','class Dog:')).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#KNIT',cut(s,'def knitm(','def I(p)')+s[s.index('def kuv('):s.index("kuv(grid('tor'")]).replace('#MITT',mf)
b=b.replace('#SDF',"from skimage.measure import marching_cubes\n"+sd[sd.index('def sdfmesh('):sd.index('# ------------------------------------------------------------------ THE CUPS')].replace('v,f,_,_=marching_cubes(D_,0)','v,f,_,_=marching_cubes(D_,0);f=f if np.einsum("ij,ij->i",v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()>0 else f[:,::-1]'))
b=b.replace('#ARM',cut(el,'def mitt(','def loftb(')+cut(el,'def loftb(','WHR=')).replace('#HEADS',hd).replace('#HAND',hn).replace('#FERN',cut(rn,'def fern(','def monstera(')).replace('#FEATH',open('feath.py').read()).replace('#BIRD',open('bird.py').read())
b=b.replace("o=grid('ro',lambda u,v:((.074+.012*math.sin(pi*v))*math.cos(2*pi*u),.01+(.074+.012*math.sin(pi*v))*math.sin(2*pi*u),.515+.075*v),56,10,km,par);kuv(o,8,1.3)","o=grid('ro',lambda u,v:((.070+.020*v)*math.cos(2*pi*u),.01+(.070+.020*v)*math.sin(2*pi*u),.585-.050*v),56,6,km,par)") #COLLAR
b=b.replace('a.set((q*.190,.0,sh),e,h);s.B[q>0].location=(q*.190,.0,sh)','a.set((q*.172,.0,sh),e,h);s.B[q>0].location=(q*.172,.0,sh)').replace('def arms(s,L,R,sh=.43)','def arms(s,L,R,sh=.405)')
assert '.585-.050*v' in b
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,P=CP)'))
