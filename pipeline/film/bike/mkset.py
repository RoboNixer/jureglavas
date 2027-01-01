F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body19.py').read();j=r('jigsaw/body12.py');n13=r('bins/body13.py');s=r('sleeve/body11.py')
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#WOOD',cut(n13,'def wood_(','def leaves('))
b=b.replace('#KNIT',s[s.index('def knitm('):s.index('def I(p)')]).replace('#SLEEVE','LEN=1.0\n'+s[s.index('class Path:'):s.index('def grey(c,k)')].replace('m=KM','m=None')).replace('#KUV',s[s.index('def kuv('):s.index("kuv(grid('tor'")])
open('set19.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,P=CP)'))
