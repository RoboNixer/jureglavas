F='/home/claude/jureglavas/pipeline/film/'
r=lambda p:open(F+p).read()
def cut(s,a,b):i=s.index(a);return s[i:s.index(b,i+len(a))]
b=open('body15.py').read();n13=r('bins/body13.py');s=r('sleeve/body11.py');bb=r('bath/set7.py');b7=r('bath/set7b.py');c=r('cuckoo/body14.py');pre=r('jigsaw/_pre.py')
help_=n13[:n13.index('#FURMAT')]+"HB_=None\n"+cut(n13,'def soles(','BX8=')+cut(n13,'def cap(','for i,(a,b) in enumerate(segs)')
b=b.replace('#HELP',help_).replace('#FURMAT',cut(bb,'def furmat(','def fur(n,ell')).replace('#KNIT',cut(s,'def knitm(','def I(p)')).replace('#KUV',cut(s,'def kuv(',"kuv(grid('tor'")).replace('#PLANTS',cut(s,'def sunflower(','for i,(x_,y_,h_,s_) in enumerate(((3.00'))
b=b.replace('#FIR',cut(b7,'def firtree(','FT_=[').replace("trm=mat('trm','#3a2a22',.9);",'')+"\n").replace('#BURST',cut(b7,'class Burst','# lead, collar').replace('FL.energy=2700*m;FL.color=tuple(c/m) if m>1e-4 else (1,1,1)','fill(F3,(0,-3,7),(0,0,1),float(420*m)+.01,4);F3.data.color=tuple(c/m) if m>1e-4 else (1,1,1)'))
b=b.replace('#WELLY','').replace('11*k*(.75','6.5*k*(.75').replace("'Emission Strength').default_value=6;return 0","'Emission Strength').default_value=4;return 0").replace('Burst((-.9,17,6.9)','Burst((-1.6,17,5.6)').replace('Burst((2.6,20,10.2)','Burst((3.0,20,6.6)').replace('Burst((-4.2,21,11.2)','Burst((-4.6,21,7.6)').replace('Burst((1.0,18,11.0)','Burst((1.6,18,7.2)').replace('Burst((4.8,22,8.4)','Burst((4.6,22,8.4)').replace('Burst((-1.8,19,12.4)','Burst((-1.0,19,8.0)')
b=b.replace('#MITT',cut(c,'def mf(u,v):','slm=mat(')).replace('SCR,P)',"['h1','h2','p1','p2','p3','q0','q1','q2','q3','q4','n0','n1','n2','c0','c1','c2','l0','l1'],P)")
b=b.replace('cu.bevel_depth=.045','cu.bevel_depth=.065').replace("'#ff3f8e',3.4,80","'#ff3f8e',2.9,130").replace("'#ffc23a',3.8,90","'#ffc23a',3.6,150").replace("'#49c0ff',3.4,80","'#49c0ff',3.3,130").replace("'#8dff6a',2.8,70","'#8dff6a',2.8,120").replace("'#ffe9b0',4.4,110","'#ffe9b0',4.2,170")
_mt=cut(c,'def mf(u,v):','slm=mat(')
_arm="GMT=empty('gmt',(0,0,0),KT);MA_=empty('ma_',(0,0,0),GMT)\nMR=knitm('mrg',c='#e8372c');MW=knitm('mwg',c='#fff4e0')\n"+_mt.replace(',MA)',',MA_)')+"\nGCD=knitm('gcd',c='#2f7a3d');kuv(grid('sl',lambda u,v:((.050+.012*v)*math.cos(2*pi*u)*(1+.03*math.sin(v*17+u*6)),(.040+.014*v)*math.sin(2*pi*u)*(1+.03*math.sin(v*17+u*6)),-.108-.95*v),48,60,GCD,MA_),5,14)\nSTR=tube('str',[(0,0,0),(.01,0,-.03),(.012,0,-.10)],.0045,mat('teaw','#b5651f',.05,coat=1),TB)\n"
b=b.replace('#ARM',_arm)
open('set15.py','w').write(pre+b+r('jigsaw/_post.py').replace('SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)','SETS=dict(A=CA,J=CJ,P=CP,I=CI)'))
