F='/home/claude/jureglavas/pipeline/film/';r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
n=r('nelson/body12.py');j=r('jigsaw/body12.py');ba=r('bath/set7.py');bi=r('bins/body13.py');ra=r('rain/body.py')
b=open('body19.py').read()
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#CAT',n[:n.index('# ================================================================== A the window')]).replace('#FUR',cut(ba,'def furmat(','class Dog:')).replace('#WOOD',cut(bi,'def wood_(','def leaves(')).replace('#MON',cut(ra,'def monstera(','FN=['))
open('set19.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,P=CP,D=CD)'))
