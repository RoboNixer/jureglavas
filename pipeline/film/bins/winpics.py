import numpy as np,cv2,math,random
from PIL import Image,ImageDraw,ImageFilter
def base(c0,c1,w=700,h=800,cx=.5,cy=.45):
    yy,xx=np.mgrid[0:h,0:w];d=np.clip(np.hypot((xx/w-cx),(yy/h-cy)*1.1)/.75,0,1)[...,None];A=np.array([int(c0[i:i+2],16) for i in(1,3,5)],'f4');B=np.array([int(c1[i:i+2],16) for i in(1,3,5)],'f4');return Image.fromarray((A*(1-d)+B*d).astype('u1'))
def curt(im,c):
    w,h=im.size;d=ImageDraw.Draw(im)
    for s in(0,1):
        for i in range(7):
            x=i*22;q=tuple(int(int(c[k:k+2],16)*(.72+.28*(i%2))) for k in(1,3,5));X=x if s==0 else w-x-24;d.polygon([(X,0),(X+26,0),(X+26-(8 if s==0 else -8)*(i/7),h),(X-(8 if s==0 else -8)*(i/7),h)],fill=q)
im=base('#ffe2a0','#f29a3c');d=ImageDraw.Draw(im);k=(92,40,30)   # nursery: cot and mobile
d.line((350,0,350,120),fill=k,width=6);d.line((210,120,490,120),fill=k,width=8)
for x,l,s in((210,120,'s'),(300,190,'m'),(400,150,'s'),(490,210,'m')):
    d.line((x,120,x,120+l),fill=k,width=4)
    if s=='s':d.polygon([(x+30*math.cos(a*math.pi/5-math.pi/2)*(1 if a%2==0 else .45),150+l+30*math.sin(a*math.pi/5-math.pi/2)*(1 if a%2==0 else .45)) for a in range(10)],fill=k)
    else:d.ellipse((x-28,122+l,x+28,178+l),fill=k);d.ellipse((x-10,114+l,x+42,166+l),fill=(250,190,100))
d.rectangle((170,560,540,580),fill=k);[d.rectangle((180+i*42,580,190+i*42,800),fill=k) for i in range(9)]
curt(im,'#ff8fb4');im.save('w_nur.png')
im=base('#ffdf98','#e8842c',cx=.3);d=ImageDraw.Draw(im);k=(70,34,24)   # Walter: standard lamp, wing chair, small tree
d.polygon([(130,300),(260,300),(300,430),(90,430)],fill=(255,240,190));d.rectangle((190,430,200,800),fill=k);d.rounded_rectangle((330,470,560,830),60,fill=k);d.rounded_rectangle((300,620,600,830),40,fill=k)
curt(im,'#3f6fc0');im.save('w_wal.png')
im=base('#33415a','#141c2c');curt(im,'#8a92a8');im.save('w_dark.png')
im=base('#7f97ad','#3c5268',cy=.2);curt(im,'#e8e6ea');im.save('w_day.png')

im=base('#ffd9a0','#f0a868',cy=.5);d=ImageDraw.Draw(im)
import numpy as np
a=np.asarray(im,'f4').copy();x=np.arange(700);a*=(.86+.14*np.sin(x/700*2*np.pi*13)[None,:,None])*(1-.35*np.exp(-((x-350)/7.)**2))[None,:,None];Image.fromarray(a.clip(0,255).astype('u1')).save('w_shut.png')
