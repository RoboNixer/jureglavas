from PIL import Image
import numpy as np
for m in('jun','aug','oct','dec'):
    x=np.asarray(Image.open(f'm_{m}.jpg').convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip((l+(x-l)*1.42)*1.12,0,1)**1.22;Image.fromarray((x*255).astype('u1')).save(f'x_{m}.jpg',quality=95)
