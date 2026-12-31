F='/home/claude/w/r/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body17.py').read();j=r('jigsaw/body12.py');bb=r('bath/set7.py');s=r('sleeve/body11.py');n13=r('bins/body13.py');c=r('cuckoo/body14.py')
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#WOOD',cut(n13,'def wood_(','def leaves(')).replace('#STRANDS',cut(n13,'def strandsob(','#FURMAT'))
b=b.replace('#FURMAT',cut(bb,'def furmat(','def fur(n,ell')).replace('#FUR',bb[bb.index('def fur(n,ell'):bb.index('return o',bb.index('def fur(n,ell'))+8]+'\n')
b=b.replace('#KNIT',"def I(p):return os.path.abspath(p)\n"+cut(s,'def knitm(','def I(p)')).replace('class Path:pass\n','').replace('#SLEEVE','LEN=1.0\n'+cut(s,'class Path:','def grey(c,k)').replace('m=KM','m=None')).replace('#KUV',cut(s,'def kuv(',"kuv(grid('tor'"))
b=b.replace('#MITT',cut(c,'def mf(u,v):','slm=mat('))
if "def I(p)" in b:b="def I(p):return os.path.abspath(p)\n"+b
open('set17.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,C=CC,P=CP)'))
