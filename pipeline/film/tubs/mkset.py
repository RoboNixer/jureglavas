F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body16.py').read();j=r('jigsaw/body12.py');bb=r('bath/set7.py');s=r('sleeve/body11.py');n13=r('bins/body13.py');c=r('cuckoo/body14.py')
b=b.replace('#HELP',n13[:n13.index('#FURMAT')]).replace('#LIGHT',j[:j.index('# ---------------------------------------------------------------- A:')])
b=b.replace('#FURMAT',cut(bb,'def furmat(','def fur(n,ell')).replace('#FUR',bb[bb.index('def fur(n,ell'):bb.index('return o',bb.index('def fur(n,ell'))+8]+'\n').replace('#KNIT',cut(s,'def knitm(','def I(p)')).replace('#KUV',cut(s,'def kuv(',"kuv(grid('tor'"))
_mt=cut(c,'def mf(u,v):','slm=mat(')
b=b.replace('#MITT',"GMT=empty('gmt',(0,0,0),A);MA_=empty('ma_',(0,0,0),GMT)\nMR=knitm('mrg',c='#ffb400');MW=knitm('mwg',c='#fff4e0')\n"+_mt.replace(',MA)',',MA_)')+"\nGCD=knitm('gcd',c='#e0457b');kuv(grid('sl',lambda u,v:((.050+.012*v)*math.cos(2*pi*u)*(1+.03*math.sin(v*17+u*6)),(.040+.014*v)*math.sin(2*pi*u)*(1+.03*math.sin(v*17+u*6)),-.108-.75*v),48,60,GCD,MA_),5,14)\n")
b=b.replace('#DUCK',bb[bb.index('def duck('):bb.index('return e',bb.index('def duck('))+8])
open('set16.py','w').write(r('jigsaw/_pre.py')+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF)'))
