from PIL import Image;import numpy as np
A='/tmp/hm/ara3d-data/package/assets/textures/';hx=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)],'f4')
def dye(o,out,c,box,k=1.25):
    i0=Image.open(A+f'outfit_{o}.jpg').convert('RGB');a=np.asarray(i0,'f4')/255;d=np.asarray(Image.open(A+f'outfit_{o}_dye.jpg').convert('RGB').resize(i0.size,3),'f4')/255;h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];xx=xx/w;yy=yy/h;m=np.zeros((h,w),bool)
    for x0,x1,y0,y1 in box:m|=(xx>x0)&(xx<x1)&(yy>y0)&(yy<y1)
    r=np.where(m[...,None],a,np.clip(d*k,0,1.1)*hx(c));Image.fromarray((np.clip(r,0,1)*255).astype('u1')).save('/root/vid/tent/'+out)
dye('male_casualsuit05','o_tom.png','#d9541a',[(0,.60,.55,1)])
dye('male_casualsuit05','o_zoe.png','#b82a5a',[(0,.60,.55,1)])
dye('male_casualsuit03','o_ben.png','#2f5fa8',[(.04,.86,0,.585)])
dye('male_casualsuit01','o_mia.png','#d9a21a',[(.335,.73,0,1)])
