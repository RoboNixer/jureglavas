F='/home/claude/jureglavas/pipeline/film/golddress/set7.py';s=open(F).read()
head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# FEET (metres). A red living room seen from the sofa (camera looks +y, wall y=2.9, table top z=.42) | B the children's bed (x=20) | C breakfast table with the phone (x=40) | D snowy doorstep (x=60)")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")]
nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")]
b=open('/home/claude/jureglavas/pipeline/film/bath/set7.py').read();fur=b[b.index('def furmat('):b.index('class Dog:')]
cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")]
use=s[s.index("def use(k):"):].replace("exposure=.45","exposure=.75").replace("look='AgX - Medium High Contrast'","look='AgX - Punchy'")
open('set11.py','w').write(head+"import cv2\n"+nd+g+end+"\n"+fur+open('body11.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC,D=CD)\n"+use)
