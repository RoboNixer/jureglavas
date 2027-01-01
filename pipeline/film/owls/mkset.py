F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
j=r('jigsaw/body12.py');b=open('body.py').read()
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#FUR',cut(r('bath/set7.py'),'def furmat(','class Dog:'))
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,P=CP)'))
