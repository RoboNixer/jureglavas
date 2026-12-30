F='/home/claude/jureglavas/pipeline/film/golddress/set7.py';s=open(F).read()
head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# THE STRANGERS IN MUM'S FRAME (metres). A periwinkle living room wall with a white mantelpiece | B downstairs loo | C phone on a coral knitted throw")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")]
nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")]
cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")]
use=s[s.index("def use(k):"):]
open('set10.py','w').write(head+nd+g+end+"\n"+open('body10.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC)\n"+use)
