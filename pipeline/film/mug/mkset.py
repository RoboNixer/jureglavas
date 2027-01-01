F='/home/claude/mm/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body19.py').read();n13=r('bins/body13.py');j=r('jigsaw/body12.py');s=r('sleeve/body11.py');c=r('cuckoo/body14.py');ra=r('rain/body.py')
for k,f in(('#SETA','seta.py'),('#SETB','setb.py'),('#SETCD','setcd.py'),('#SETF','setf.py')):b=b.replace(k+'\n',open(f).read()+'\n')
b=b.replace('#SETP','')
mf=c[c.index('def mf(u,v):'):c.index("kuv(grid('mf'")]+c[c.index('def tf(u,v):'):c.index("kuv(grid('tf'")]+c[c.index('def cf(u,v):'):c.index("kuv(grid('c",c.index('def cf(u,v):'))]
wm=cut(ra,'def wmat(','def alpham(').replace('def wmat(','def wmat_(')
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#WOOD',cut(n13,'def wood_(','def leaves(')).replace('#FURMAT',cut(n13,'def leaves(','def strandsob(')+wm).replace('#KNIT',cut(s,'def knitm(','def I(p)')).replace('#KUV',s[s.index('def kuv('):s.index("kuv(grid('tor'")]).replace('#MITT',mf)
b=b.replace('#TULIP',cut(s,'def tulip(',"TU=empty('tu_'")).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')])
b="KEYS=['k%d'%k for k in(0,7,13,19,24,30,36,42,49)]+['c1','c2']\n"+b
open('set19.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,C=CC,D=CD,F=CF,E=CE,P=CP)'))
