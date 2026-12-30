F='/home/claude/jureglavas/pipeline/film/golddress/set7.py';s=open(F).read()
head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# GRANDAD'S ELEVEN-METRE SLEEVE (metres). A (x=0) marigold living room | B (x=40) cat flap, garden path, bus stop | C (x=60) phone on the sleeve on the bench | D (x=80) my table at 7 pm")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")]
nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")]
cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")]
use=s[s.index("def use(k):"):]
b=open('/home/claude/jureglavas/pipeline/film/bath/set7.py').read()
fur=b[b.index("def furmat("):b.index("class Dog:")]
dog=b[b.index("class Dog:"):b.index("def BRS():")]+"def BRS():return mat('brass','#b98a3c')\ndef hatmat():return mat('hatm','#2f62d8',.5)\n"
d=open('/home/claude/jureglavas/pipeline/film/dover/body8.py').read().split('\n')
helpers='\n'.join(d[0:11])
open('set11.py','w').write(head+nd+g+end+"\n"+helpers+"\n"+fur+dog+open('body11.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC,D=CD)\n"+use)
