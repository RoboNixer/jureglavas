F='/home/claude/jureglavas/pipeline/film/golddress/set7.py';s=open(F).read()
head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# THE DRAWER (metres). A old cabinet with a palm tree | B kitchen drawer from above | C the drawer outside, full of tulips")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")]
nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")]
cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")]
use=s[s.index("def use(k):"):]
b=open('/home/claude/jureglavas/pipeline/film/calendar/body9.py').read();b=b[:b.index("def paperm(")]
open('set10.py','w').write(head+nd+g+end+"\n"+b+open('body10.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC)\n"+use)
