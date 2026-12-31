F='/home/claude/jureglavas/pipeline/film/'
b=open('body13.py').read()
ba=open(F+'bath/set7.py').read();fm=ba[ba.index("def furmat("):ba.index("def fur(n,ell")]
sl=open(F+'sleeve/body11.py').read();kn=sl[sl.index("def knitm("):sl.index("def I(p)")]
gd=open(F+'golddress/set7.py').read();sp=gd[gd.index("def slipper("):gd.index("shg=mat('shog'")]
pl=sl[sl.index("def tulip("):sl.index("TU=empty('tu_'")]+sl[sl.index("def sunflower("):sl.index("for i,(x_,y_,h_,s_) in enumerate(((3.00")]
b=b.replace('#FURMAT',fm).replace('#KNIT',kn).replace('#SLIPPER',sp).replace('#PLANTS',pl)
pre=open(F+'jigsaw/_pre.py').read();po=open(F+'jigsaw/_post.py').read().replace("SETS=dict(A=CA,B=CB,C=CC,D=CD,E=CE,F=CF,G=CG)","SETS=dict(A=CA,N=CN,W=CW,P=CP,F=CF)")
open('set13.py','w').write(pre+b+po)
