from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
rng=np.random.default_rng(4)
def hw(s):
    f=ImageFont.truetype('caveat.ttf',s)
    f.set_variation_by_axes([700]);return f
def noise(n,oct=(4,8,16,32,64,128)):
    q=np.zeros((n,n))
    for i,s in enumerate(oct):q+=np.asarray(Image.fromarray(rng.random((s,s)).astype('f4')).resize((n,n),Image.BICUBIC))/(1.6**i)
    return (q-q.min())/(q.max()-q.min())
C=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')
# board: honed marble, cream and slate green, thin grout, worn
n=2048;q=noise(n);v=noise(n,(3,6,12,24,48));vein=np.exp(-((v-.5)/.012)**2);y,x=np.mgrid[0:n,0:n];sq=n/8;fx,fy=(x/sq).astype(int),(y/sq).astype(int);im=np.zeros((n,n,3),'f4')
lt=C('#e9dfc8')*(.86+.22*q[...,None])*(1-.16*vein[...,None]);dk=C('#2f4f48')*(.72+.55*q[...,None])+vein[...,None]*38
for a in range(8):
    for b in range(8):
        k=rng.uniform(.92,1.06);m=(fx==a)&(fy==b);im[m]=((lt if (a+b)%2==0 else dk)[m])*k   # top-left (a8) is light
gx,gy=np.minimum(x%sq,sq-x%sq),np.minimum(y%sq,sq-y%sq);g=np.clip(1-np.minimum(gx,gy)/3.2,0,1)[...,None];im=im*(1-g)+C('#8c8574')*g
Image.fromarray(np.clip(im,0,255).astype('u1')).save('board.png')
def chalk(fn,lines,w=1000,h=760):
    b=np.kron(noise(512)[...,None],np.ones((2,2,1)))[:h,:w]*20+C('#1f2a2c');im=Image.fromarray(np.clip(b,0,255).astype('u1'));l=Image.new('L',(w,h),0);d=ImageDraw.Draw(l)
    for tx,y,s,_ in lines:
        f=hw(s)
        while f.getlength(tx)>w-120:s-=4;f=hw(s)
        d.text(((w-f.getlength(tx))/2,y),tx,font=f,fill=255,stroke_width=2)
    gr=np.clip(rng.random((h,w))*1.1+.30,0,1);a=np.asarray(l,'f4')/255*gr;out=np.asarray(im,'f4');k=0
    yy=np.arange(h);colr=np.ones((h,1,3),'f4')*C('#fbfaf2')
    for tx,y,s,c in lines:colr[int(y+s*.15):int(y+s*1.15)]=C(c)
    out=out*(1-a[...,None])+colr*a[...,None];Image.fromarray(np.clip(out,0,255).astype('u1')).save(fn)
chalk('sign1.png',[("DON'T TOUCH!",70,215,'#ffd166'),("It's Mia's",300,215,'#fbfaf2'),('move.',480,215,'#fbfaf2')])
chalk('sign2.png',[('CHECKMATE!',60,225,'#ffd166'),('Rematch?',300,215,'#fbfaf2'),('x Grandad',520,165,'#fbfaf2')])

chalk('sign3.png',[('Sundays at 5',70,215,'#ffd166'),('Grandad',290,215,'#fbfaf2'),('vs Mia',480,215,'#fbfaf2')])
