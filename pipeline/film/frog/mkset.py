F='/home/claude/jureglavas/pipeline/film/';import re
k=open(F+'kevin/set9.py').read();b=open(F+'bath/set7.py').read()
base=k[:k.index('# ==================================================================== A hallway')].replace('# KEVIN THE CRICKET (metres). A pink hallway wall y=0 (camera looks +y): smoke alarm "Kevin" z=1.95, cardboard cricket house on the floor | B red shopping basket | C bedside table at 3 am | D floor close-up with the phone','# FROG GREEN: helpers from kevin/set9.py + fur from bath/set7.py + body10.py (glued by mkset.py)')
fur=b[b.index('def furmat('):b.index('class Dog:')];ph=k[k.index('def screenm('):k.index('PB,RB=phone(')];tail=re.sub(r"SETS=dict\(.*?\)","SETS=dict(A=CA,C=CC,D=CD,E=CE)",k[k.index("w=bpy.data.worlds.new('w')"):])  .replace('exposure=.45','exposure=.85').replace("look='AgX - Medium High Contrast'","look='AgX - Punchy'")
open('set10.py','w').write(base+'import cv2\n'+fur+ph+open('body10.py').read()+tail)
