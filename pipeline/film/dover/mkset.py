# set8.py = helpers of golddress/set7.py + the Dover sets
F='/home/claude/jureglavas/pipeline/film/golddress/set7.py';s=open(F).read()
head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# WAITING IN DOVER (metres). A Dad's garage with a painted bedsheet | B my bedroom: bike under laundry, map | C close-ups: phones, postcards")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")]
nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")]
cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")]
use=s[s.index("def use(k):"):]
open('set8.py','w').write(head+nd+g+end+"\n"+open('body8.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC)\n"+use)
open('bikeonly.py','w').write(head+nd+g+open('body8.py').read().split('# ==== A')[0])
