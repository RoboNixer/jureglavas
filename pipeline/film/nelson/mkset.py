R='/home/claude/mm/pipeline/film/'
s=open(R+'golddress/set7.py').read()
head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# THE CAT WHO TELLS THE TIME (metres). A (x=0) lilac wall, window and sill, floor with the bowl | B (x=40) London 1833: roof with the time ball, river, ship's rail | C (x=60) phone on the blanket")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")]
nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")]
cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")]
use=s[s.index("def use(k):"):]
b=open(R+'bath/set7.py').read();fur=b[b.index("def furmat("):b.index("class Dog:")]
d=open(R+'dover/body8.py').read().split('\n');helpers='\n'.join(d[0:11])
open('set12.py','w').write(head+nd+g+end+"\n"+helpers+"\n"+fur+open('body12.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC)\n"+use)
