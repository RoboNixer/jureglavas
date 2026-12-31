F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body16.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');fe=r('feet/body11.py');dp=r('doorpost/tex5.py')
b=b.replace('#WOOD',cut(n13,'def wood_(','def leaves(')).replace('#STRANDS',cut(n13,'def strandsob(','#FURMAT')).replace('#FURMAT',cut(bb,'def furmat(','def fur(n,ell'))
cv=cut(dp,'class Cv:','def head(').replace('Image.new','PI.new').replace('ImageDraw.','PD.').replace('ImageFilter.','PF_.')
hd=cut(dp,'def head(','def stand(');st=cut(dp,'def stand(','def run(').replace('c=Cv();','c=Cv(2.4,2.2);')
kd=cut(fe,'def kid(H','def dad(').replace('c=Cv();','c=Cv(2.4,2.2);');i=kd.index("    x=sway*1.15;c.poly((x-.30*hh");kd=kd[:i]+"    return c.out()\n"
b=b.replace('#CV',cv).replace('#HEAD',hd).replace('#KIDF',kd).replace('#STAND',st)
b=b[:b.index('def bye():')]+b[b.index('SHW=[];SMX'):]
open('set16.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,P=CP)'))
