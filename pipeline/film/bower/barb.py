import numpy as np,cv2
from PIL import Image
# feather: alpha not needed, shape is mesh; barbs as fine lines
h,w=512,128;yy,xx=np.mgrid[0:h,0:w].astype('f4');u=(xx-w/2)/(w/2);b=.5+.5*np.sin((yy*.9+abs(u)*46)*1.0);n=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(h,w)).astype('f4'),(0,0),2)*6
s=np.clip(.86+.14*b+.05*n-.18*np.exp(-(u/.05)**2)-.20*abs(u)**3,0,1)*np.clip(.62+.50*(1-yy/h)**.0*(yy/h*-1+1.0)**.35,0,1.05);Image.fromarray((np.clip(s,0,1)*255).astype('u1')).save('barb.png')