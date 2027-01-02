F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('bear.py').read()+"\n"+open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py');sd=r('mug/body19.py');pa=r('parcel/body.py');el=r('elephant/body.py')
mf=c[c.index('def mf(u,v):'):c.index("kuv(grid('mf'")]+c[c.index('def tf(u,v):'):c.index("kuv(grid('tf'")]+c[c.index('def cf(u,v):'):c.index("kuv(grid('c",c.index('def cf(u,v):'))]
hd=cut(pa,'def ehead(','def torso(')+cut(pa,'def torso(','class Man:')+cut(pa,'class Man:','# ------------------------------------------------------------------ hands for close-ups')
hn=cut(pa,'def hand(','# ------------------------------------------------------------------ THE PARCEL')
H=cut(n13,'from scipy','#FURMAT')+"\n"+cut(bb,'def furmat(','class Dog:')+"\n"+j[:j.index('# ---------------------------------------------------------------- A:')]+"\n"+cut(s,'def knitm(','def I(p)')+s[s.index('def kuv('):s.index("kuv(grid('tor'")]+"\n"+mf
H+="\nfrom skimage.measure import marching_cubes\n"+sd[sd.index('def sdfmesh('):sd.index('# ------------------------------------------------------------------ THE CUPS')].replace('v,f,_,_=marching_cubes(D_,0)','v,f,_,_=marching_cubes(D_,0);f=f if np.einsum("ij,ij->i",v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()>0 else f[:,::-1]')
H+="\nF3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')\nskin=mat('skin','#e0a582',.5);CRM=mat('crm','#fbf3e0',.45,coat=.2);BHR=furmat('bhr','#4a2412','#a05a2c',.5)\n"
H+=cut(el,'def mitt(','def loftb(')+cut(el,'def loftb(','WHR=')+hd.replace("'#ffd21f',.5),e,cyc=True);return p","'#ffb41f',.5),e,cyc=True);return p")+cut(pa,'def cuffs(','def hand(')+hn
open('set.py','w').write(r('jigsaw/_pre.py')+H+"\n"+b+"\n"+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,P=CP)'))
