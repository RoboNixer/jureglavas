import sys;sys.path.insert(0,'/home/claude/mm/pipeline/film/brenda')
import numpy as np,cv2
src=open('/home/claude/mm/pipeline/film/brenda/view.py').read();exec(src[:src.index('def save(')])
im=view('noon');cv2.imwrite('sky.png',(np.clip(im,0,1)**(1/2.2)*255).astype('u1')[...,::-1])
