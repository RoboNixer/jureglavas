F='/home/claude/mm/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py')
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#FURMAT',cut(bb,'def furmat(','def fur(n,ell')).replace('#FUR',bb[bb.index('def fur(n,ell'):bb.index('return o',bb.index('def fur(n,ell'))+8]+'\n')
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')])
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,P=CP)'))
