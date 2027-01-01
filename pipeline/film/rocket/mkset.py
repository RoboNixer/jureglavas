F='/home/claude/mm/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');ra=r('rain/body.py');m=r('mug/body19.py')
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#WOOD','').replace('#FURMAT',cut(bb,'def furmat(','def fur(n,ell')).replace('#FUR',bb[bb.index('def fur(n,ell'):bb.index('return o',bb.index('def fur(n,ell'))+8]+'\n')
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#RAINH',cut(ra,'def ptl(','# ================================================================== A the living').replace("'drop','#d9f1ff',.05,emit=.20","'drop','#8fd0ff',.05,emit=.28")).replace('#FERN',cut(ra,'def fern(','def monstera(')).replace('#SDF','from skimage.measure import marching_cubes\n'+cut(m,'def sdfmesh(','# ------------------------------------------------------------------ THE CUPS'))
b='KN=[0,4,8,12,16,20,24,28,32,36,39]\n'+b
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,C=CC,D=CD,P=CP)'))
