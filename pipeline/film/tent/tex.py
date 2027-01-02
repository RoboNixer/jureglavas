import numpy as np,cv2,math,random
from PIL import Image,ImageDraw,ImageFont
hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')
def sv(n,a):Image.fromarray(np.clip(a,0,255).astype('u1')).save(n)
def fbm(w,h,s,oct=7,seed=1,ax=1.0,g=.52):
    r=np.random.default_rng(seed);o=np.zeros((h,w),'f4');a=1;t=0
    for k in range(oct):
        gw,gh=max(2,int(w/s*2**k)),max(2,int(h/s*2**k*ax));o+=a*cv2.resize(r.random((gh+2,gw+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=g
    o/=t;return (o-o.min())/(o.max()-o.min())
def grad(w,h,st):
    y=np.linspace(0,1,h);p=[q[0] for q in st];C=np.stack([hx(q[1]) for q in st]);g=np.stack([np.interp(y,p,C[:,i]) for i in range(3)],1);return np.repeat(g[:,None],w,1).astype('f4')
def warp(n,k,seed):
    h,w=n.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'));a=fbm(w,h,500,4,seed)-.5;b=fbm(w,h,500,4,seed+1)-.5;return cv2.remap(n,X+a*k,Y+b*k*.5,1,borderMode=2)
W,H=2400,1500
# sunset: rows of clouds that get thinner towards the horizon, lit from below on the right
yy,xx=np.mgrid[0:H,0:W].astype('f4');v=yy/H;per=1/(1.06-v)            # perspective: clouds get flat and small near the horizon
base=grad(W,H,[(0,'#2b4f9e'),(.30,'#5d82c4'),(.52,'#c79fc0'),(.70,'#ffad84'),(.86,'#ffcf7e'),(1,'#ffe9b0')])
sun=np.exp(-(((xx-W*.63)/(W*.30))**2+((yy-H*.97)/(H*.42))**2));base+=sun[...,None]*np.array([70,52,10],'f4')
def layer(seed,lo,hi,s):   # a flat sheet of cloud seen from below: far clouds are small and squashed
    e=(1-v)*.95+.085;U=((xx/W-.5)*1.9/e*s+900)%2300;Z=(1/e*s+300)%2300;N0=2400
    n=fbm(N0,N0,420,9,seed,1.0,.56);n=warp(n,240,seed+5);g=lambda dx,dz:cv2.remap(n,(U+dx).astype('f4'),(Z+dz).astype('f4'),1,borderMode=4)
    q=g(0,0);d=q-g(10,26);m=np.clip((q-lo)/(hi-lo),0,1);return m*m*(3-2*m),np.clip(.50-d*7,0,1)
a=base
for seed,lo,hi,s,o in((3,.47,.66,330,.97),(17,.56,.80,620,.6)):
    m,l=layer(seed,lo,hi,s);m=m*np.clip((1.0-v)/.12,0,1)*o;lit=hx('#ffd9a8')*(1-v[...,None])+hx('#ffb27a')*v[...,None];dk=hx('#6a6aa6')*(1-v[...,None])+hx('#c8708a')*v[...,None];c=dk*(1-l[...,None])+lit*l[...,None];a=a*(1-m[...,None])+c*m[...,None]
sv('sky_sun.png',cv2.GaussianBlur(a,(0,0),1.1))
# rain: heavy slate clouds, one pale strip over the mountains
a=grad(W,H,[(0,'#2a3340'),(.45,'#4a5868'),(.80,'#7d8c98'),(1,'#a9b6bd')])
for seed,lo,hi,s,o in((31,.30,.62,300,.92),(41,.45,.75,560,.6)):
    m,l=layer(seed,lo,hi,s);m=m*np.clip((1.0-v)/.15,0,1)*o;c=hx('#27303c')*(1-l[...,None])+hx('#8795a2')*l[...,None];a=a*(1-m[...,None])+c*m[...,None]
sv('sky_rain.png',cv2.GaussianBlur(a,(0,0),1.4))
# labels
f=ImageFont.truetype('permanent-marker.ttf',150);im=Image.new('RGB',(620,300),'#fff6e2');d=ImageDraw.Draw(im);d.text((310,150),'TENT',font=f,fill='#1d2433',anchor='mm');im.save('tentlab.png')
# ripstop weave (height), quilt colour noise, wallpaper hall
n=512;yy,xx=np.mgrid[0:n,0:n];h=.5+.25*np.sin(xx*2*np.pi/8)*np.sin(yy*2*np.pi/8);h[(xx%64)<3]=1;h[(yy%64)<3]=1;sv('weave.png',np.repeat((h*255)[...,None],3,2))
# plank floor for the hall
im=np.zeros((1024,1024,3),'f4');R=random.Random(4)
for i in range(8):
    x0=i*128;y=-R.randint(0,500)
    while y<1024:L=R.randint(420,760);c=hx('#b9824e')*R.uniform(.82,1.12);im[max(0,y):max(0,min(1024,y+L-4)),x0:x0+125]=c;y+=L
g=fbm(1024,1024,60,6,5,.12)[...,None];sv('floor.png',im*(.72+.5*g))
