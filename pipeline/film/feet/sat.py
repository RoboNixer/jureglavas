from PIL import Image;import numpy as np
for p in('chat1','chat2','lockA','lockB'):
    x=np.asarray(Image.open(p+'.png').convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*1.45,0,1)**1.25;Image.fromarray((x*255).astype('u1')).save('x_'+p+'.png')
