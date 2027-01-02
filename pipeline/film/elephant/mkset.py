F='/home/claude/mm/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');j=r('jigsaw/body12.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py');pa=r('parcel/body.py');rk=r('rocket/body.py')
mf=c[c.index('def mf(u,v):'):c.index("kuv(grid('mf'")]+c[c.index('def tf(u,v):'):c.index("kuv(grid('tf'")]+c[c.index('def cf(u,v):'):c.index("kuv(grid('c",c.index('def cf(u,v):'))]
hd=cut(pa,'def whead(','def ehead(')+cut(pa,'def torso(','# ------------------------------------------------------------------ hands for close-ups').replace('def __init__(s,par,km,hd,r=.056,sk=None)','def __init__(s,par,km,hd,r=.056,hand=None,cuff=None)').replace('mitt(P,skin,km)','mitt(P,hand or skin,cuff or km)')
b=b.replace('#HELP',cut(n13,'from scipy','#FURMAT')).replace('#FUR',cut(bb,'def furmat(','class Dog:')).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')]).replace('#KNIT',cut(s,'def knitm(','def I(p)')+s[s.index('def kuv('):s.index("kuv(grid('tor'")]).replace('#MITT',mf).replace('#HEADS',hd).replace('#COAT',cut(rk,'def coat(','skin=mat(').replace('A_)','A)').replace('    if ears:\n','    if True:\n'))
open('set.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,P=CP)'))
