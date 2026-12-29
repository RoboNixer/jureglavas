# run after `paint.py romef` (Rome painted without a mask): makes romef_t.jpg (painted), romep_t.jpg (bare cotton + pencil) and rome_edge.png (ragged brush front); body8.py front(v) moves the front
import numpy as np,cv2,paint
from PIL import Image,ImageDraw,ImageFilter
PW,PH=paint.PW,paint.PH
a=np.asarray(Image.open('romef.jpg'),'f4')/255;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.3,0,1)**1.4*255).astype('u1')).save('romef_t.jpg',quality=93)
g=np.random.default_rng(2);c=np.ones((PH,PW,3),'f4')*np.array(paint.hx('#efe6d3'),'f4');wv=(np.sin(np.arange(PW)*2.1)[None]+np.sin(np.arange(PH)*2.1)[:,None])*.02;c*=(1+wv)[...,None]
L=Image.new('RGB',(PW,PH),'#fff');paint.colosseum(ImageDraw.Draw(L),False,'#6a6e78');p=np.asarray(L.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255;p=1-(1-p)*(.55+.45*cv2.resize(g.random((PH//4,PW//4)).astype('f4'),(PW,PH)))[...,None];c=np.clip(c*p/255,0,1)**1.4;Image.fromarray((c*255).astype('u1')).save('romep_t.jpg',quality=93)
Y,X=np.mgrid[0:PH,0:PW].astype('f4');r=cv2.resize(g.random((PH//26,14)).astype('f4'),(PW,PH),interpolation=cv2.INTER_NEAREST);r=cv2.GaussianBlur(r,(0,0),sigmaX=30,sigmaY=3);b=cv2.resize(g.random((PH//4,30)).astype('f4'),(PW,PH),interpolation=1)
e=X/PW+.035*np.sin(Y/170)+.02*np.sin(Y/61)+.07*(r-.5)+.025*(b-.5);Image.fromarray((np.clip(e,0,1)*65535).astype('u2')).save('rome_edge.png')
