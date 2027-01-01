F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py');l=r('lunch/body.py');rn=r('rain/body.py')
mf=c[c.index('def mf(u,v):'):c.index("kuv(grid('mf'")]+c[c.index('def tf(u,v):'):c.index("kuv(grid('tf'")]+c[c.index('def cf(u,v):'):c.index("kuv(grid('c",c.index('def cf(u,v):'))]
b=b.replace('#HELP',cut(n13,'from scipy','#FURMAT')+cut(n13,'def slip2(','#PLANTS')).replace('#FUR',cut(bb,'def furmat(','class Dog:')).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#KNIT',cut(s,'def knitm(','def I(p)')+s[s.index('def kuv('):s.index("kuv(grid('tor'")]).replace('#MITT',mf)
b=b.replace('#ARM',cut(l,'def mitt(','def loftb(')+cut(l,'def loftb(','def legs(')+cut(l,'def head_(','def flatcap(')).replace('#LEAVESB',cut(l,'def leavesb(','leavesb(')).replace('#FOOD',FOOD_(l) if 0 else l[l.index("PLT=mat('plate'"):l.index('def fork(par')]).replace('#HEAD',cut(rn,'def head(parent','PRL,PRH='))
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,P=CP)'))
