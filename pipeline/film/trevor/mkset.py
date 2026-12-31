F='/home/claude/w/r/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body18.py').read();j=r('jigsaw/body12.py');n13=r('bins/body13.py')
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#WOOD',cut(n13,'def wood_(','def leaves('))
import os
S_='SETS=dict(A=CA,C=CC,P=CP)'
open('set18.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)',S_))
