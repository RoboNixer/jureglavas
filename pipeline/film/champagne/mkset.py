R='/home/claude/jureglavas/pipeline/film/'
s=open(R+'golddress/set7.py').read();head=s.split("# ------------------------------------------------------------------ sequins")[0].replace("# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room","# DAD'S CHAMPAGNE (metres). A cobalt kitchen worktop | B cupboard with two doors | C inside of the fridge")
g=s[s.index("def grid(n,f,nu"):s.index("def itp(T,z)")];nd="def nodes(m):return m.node_tree.nodes,m.node_tree.links\n"
hat=s[s.index("def hat(parent"):s.index("HAT=hat(HER")]
end=s[s.index("def area(n,loc"):s.index("\ncol=CA;A1=")];cam=s[s.index("w=bpy.data.worlds.new"):s.index("SETS=dict(")];use=s[s.index("def use(k):"):]
b=open(R+'calendar/body9.py').read();b=b[:b.index("def wood_(")]
f=open(R+'bath/set7.py').read();fur=f[f.index("def furmat("):f.index("class Dog:")]
d=open(R+'drawer/body10.py').read();gob=d[d.index("def gobo("):d.index("SA=sun('sa')")]
open('set10.py','w').write(head+nd+g+hat+end+"\n"+b+fur+"dark=mat('dk','#120a06',.9)\n"+gob+open('body10.py').read()+"\n"+cam+"SETS=dict(A=CA,B=CB,C=CC)\n"+use)
