F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
b=open('body14.py').read();j=r('jigsaw/body12.py');bb=r('bath/set7.py');s=r('sleeve/body11.py');n13=r('bins/body13.py')
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')])
b=b.replace('#FURMAT',bb[bb.index('def furmat('):bb.index('def fur(n,ell')]).replace('#FUR',bb[bb.index('def fur(n,ell'):bb.index('return o',bb.index('def fur(n,ell'))+8]+'\n')
b=b.replace('#KNIT',s[s.index('def knitm('):s.index('def I(p)')]).replace('#SLEEVE','LEN=1.0\n'+s[s.index('class Path:'):s.index('def grey(c,k)')].replace('m=KM','m=None')).replace('#KUV',s[s.index('def kuv('):s.index("kuv(grid('tor'")])
c=r('cake/set2.py');b=b.replace('#CAKE',c[c.index('def cakemesh('):c.index('CH=[]\nfor i in range(8)')])
open('set14.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB)'))
