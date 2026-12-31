F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body16.py').read();n13=r('bins/body13.py');bb=r('bath/set7.py');fe=r('feet/body11.py');j=r('jigsaw/body12.py')
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#FURMAT',cut(n13,'def slip2(','#PLANTS')+cut(bb,'def furmat(','def fur(n,ell')).replace('#FUR',bb[bb.index('def fur(n,ell'):bb.index('return o',bb.index('def fur(n,ell'))+8]+'\n')
b=b.replace('#FOOT',cut(fe,'def imgb(','def lamp(')+cut(fe,'SK_=[','# ================================================================== A the red'))
b=b.replace("'s_h.png',.92,.9,.0030,.25,punch=1.18","'s_h.png',.92,.9,.0030,.10,punch=1.55")
b=b.replace('ds=.002;s0=-.70','ds=.0035;s0=-1.75')
b=b.replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')])
b=b.replace('#CLOCK',cut(fe,'# THE CLOCK','# sideboard with a lamp').replace("mint=mat('mint','#2fb79c'","mint=mat('mint','#2456c8'"))
open('set16.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,D=CD,G=CG,P=CP)'))
