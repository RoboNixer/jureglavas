import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/mm/pipeline/film')
import narr;from narr import *
narr.MOOD=dict(hook=(1.17,1.38,1.0),tell=(1.16,1.30,0.0),low=(1.04,1.18,-1.2),up=(1.15,1.42,1.2))
for i,tx in enumerate(("So Sam got me a smaller cup. Then an espresso. In October, it was an egg cup! | And I forgot that, too.","So Sam got me a smaller cup. Then an espresso cup. By October, it was an egg cup! | I forgot that, too.")):
    x,m=narrate([('4',tx,'tell',.1)],'en',None);sf.write(f'try{i}.wav',x,SR)
