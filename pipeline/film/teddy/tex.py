import numpy as np,cv2,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')
def sv(n,a):Image.fromarray(np.clip(a,0,255).astype('u1')).save(n)
def fbm(w,h,s,oct=6,seed=1,ax=1.0):
    r=np.random.default_rng(seed);o=np.zeros((h,w),'f4');a=1;t=0
    for k in range(oct):
        gw,gh=max(2,int(w/s*2**k)),max(2,int(h/s*2**k*ax));o+=a*cv2.resize(r.random((gh+2,gw+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.52
    return o/t
def grad(w,h,st):
    y=np.linspace(0,1,h);p=[q[0] for q in st];C=np.stack([hx(q[1]) for q in st]);g=np.stack([np.interp(y,p,C[:,i]) for i in range(3)],1);return np.repeat(g[:,None],w,1).astype('f4')
def clouds(a,lo,hi,seed,col,sh,s=420,ax=2.2,top=0,bot=1):
    h,w=a.shape[:2];n=fbm(w,h,s,7,seed,ax);n=(n-n.min())/(n.max()-n.min());m=np.clip((n-lo)/(hi-lo),0,1);m=m*m*(3-2*m);y=np.linspace(0,1,h)[:,None];m*=np.clip((y-top)/.1,0,1)*np.clip((bot-y)/.15,0,1)
    l=np.clip((n-np.roll(n,18,0))*9+.55,0,1)[...,None];c=hx(sh)*(1-l)+hx(col)*l;return a*(1-m[...,None])+c*m[...,None]
W=1600
sv('sky_day.png',clouds(grad(W,W,[(0,'#1f7ce0'),(.55,'#7cc4f6'),(.9,'#d8f0ff'),(1,'#f2fbff')]),.52,.74,3,'#ffffff','#b8d4f2',top=.05,bot=.97))
sv('sky_sun.png',clouds(grad(W,W,[(0,'#4a5cc8'),(.35,'#b07cd0'),(.62,'#ff9a8a'),(.85,'#ffc46a'),(1,'#ffe9a8')]),.50,.76,8,'#ffd0b0','#d87aa0',top=.05,bot=.97))
sv('sky_eg.png',clouds(grad(W,W,[(0,'#2b8fd6'),(.6,'#9ad6ee'),(.92,'#ffe9c0'),(1,'#ffe2a8')]),.62,.9,5,'#ffffff','#e0e4ee',top=.05,bot=.9))
a=grad(W,W,[(0,'#2f9bef'),(.5,'#8fd4fb'),(1,'#e2f6ff')]);sv('sky_be.png',clouds(a,.56,.78,11,'#ffffff','#c2dcf4',top=.05,bot=.97))
# above the clouds
a=grad(W,W,[(0,'#1464d0'),(.42,'#6ab4f4'),(.60,'#ffe4c8'),(1,'#ffffff')]);n=fbm(W,W,260,7,21,2.6);y=np.linspace(0,1,W)[:,None];k=np.clip((y-.56+.16*(n-.5))*9,0,1);l=np.clip((n-np.roll(n,14,0))*11+.6,0,1)[...,None];c=hx('#a9c2ea')*(1-l)+hx('#fffaf2')*l;sv('sky_air.png',a*(1-k[...,None])+c*k[...,None])
# waffle
n=512;yy,xx=np.mgrid[0:n,0:n];q=np.minimum(abs(((xx+yy)%128)-64),abs(((xx-yy)%128)-64));r=np.clip((q-50)/12,0,1)[...,None];h=fbm(n,n,60,4,2)[...,None];sv('waffle.png',(hx('#c9822f')*(1-r)+hx('#f0b65c')*r)*(.8+.4*h));sv('waffle_h.png',np.repeat(r*255,3,2))
# gingham patch, seat cloth, wallpaper with little stars, striped towel, stone
g=np.ones((400,400,3),'f4')*hx('#fff4e4')
for k in range(0,400,80):g[:,k:k+40]=g[:,k:k+40]*.45+hx('#e02a34')*.55;
for k in range(0,400,80):g[k:k+40]=g[k:k+40]*.45+hx('#e02a34')*.55
sv('ging.png',g)
n=512;a=np.ones((n,n,3),'f4')*hx('#1e8a96');r=np.random.default_rng(1);a+=r.normal(size=(n,n,1))*9
im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):x,y=i*128+(64 if j%2 else 0),j*128+40;d.polygon([(x,y-15),(x+15,y),(x,y+15),(x-15,y)],fill='#ffc24a')
im.save('seat.png')
n=720;im=Image.new('RGB',(n,n),'#e9a13a');d=ImageDraw.Draw(im)
def star(x,y,r_,c):d.polygon([(x+r_*(1 if k%2==0 else .42)*math.sin(k*math.pi/5),y-r_*(1 if k%2==0 else .42)*math.cos(k*math.pi/5)) for k in range(10)],fill=c)
for i,(x,y) in enumerate(((120,100),(480,100),(300,280),(660,280),(120,460),(480,460),(300,640),(660,640))):star(x,y,34,'#fff3d2');d.ellipse((x+110,y+56,x+126,y+72),fill='#c9741e')
a=np.asarray(im,'f4')+np.random.default_rng(3).normal(size=(n,n,1))*4;sv('wallp.png',a)
n=400;a=np.zeros((n,n,3),'f4')
for i in range(8):a[:,i*50:(i+1)*50]=hx(('#ffffff','#ff6a4a')[i%2])
sv('strip.png',a+np.random.default_rng(3).normal(size=(n,n,1))*6)
# blocks: pyramid and wall
def blocks(nm,c,cm,rows,cols,seed,v=22):
    R=random.Random(seed);im=Image.new('RGB',(1024,1024),cm);d=ImageDraw.Draw(im);h=1024/rows
    for r_ in range(rows):
        x=-R.uniform(0,1)*1024/cols
        while x<1024:w=1024/cols*R.uniform(.7,1.35);k=R.uniform(-v,v);d.rounded_rectangle((x+2,r_*h+2,x+w-2,(r_+1)*h-2),5,fill=tuple(int(max(0,min(255,q+k))) for q in hx(c)));x+=w
    a=np.asarray(im,'f4');n=fbm(1024,1024,120,6,seed);sv(nm,a*(.72+.56*n[...,None]))
blocks('pyr.png','#e2b069','#9a6a34',30,14,4);blocks('stone.png','#d9cdb6','#8f8470',5,4,7,16)
# flags for the ice creams
def flag(nm,t,c,bg,heart=False):
    im=Image.new('RGB',(520,220),bg);d=ImageDraw.Draw(im);f=ImageFont.truetype('permanent-marker.ttf',132)
    w=f.getlength(t)
    while w>(360 if heart else 440):f=ImageFont.truetype('permanent-marker.ttf',f.size-6);w=f.getlength(t)
    x=(520-w-(90 if heart else 0))/2;d.text((x,110),t,font=f,fill=c,anchor='lm')
    if heart:
        X,Y=x+w+52,112;P=[(X+2.5*16*math.sin(q)**3,Y-2.5*(13*math.cos(q)-5*math.cos(2*q)-2*math.cos(3*q)-math.cos(4*q))) for q in np.linspace(0,6.28,60)];d.polygon(P,fill='#e8203a')
    im.save(nm)
flag('f0.png','MUM','#c2185b','#ffffff');flag('f1.png','GERALD','#8a5a00','#ffffff');flag('f2.png','ELLIE','#1b6e2e','#ffffff',True)
# sleeping mask with sewn lashes
im=Image.new('RGB',(900,400),'#7a4fd0');d=ImageDraw.Draw(im)
for cx in(240,660):
    d.arc((cx-110,80,cx+110,260),20,160,fill='#ffffff',width=14)
    for a_ in(35,62,90,118,145):q=math.radians(a_);x,y=cx+110*math.cos(q),170+90*math.sin(q);d.line((x,y,x+46*math.cos(q),y+50*math.sin(q)),fill='#ffffff',width=13)
im.save('mask.png')

# lilac duvet with little white clouds of dots, clock, photo placeholders
n=700;im=Image.new('RGB',(n,n),'#a98be8');d=ImageDraw.Draw(im)
for i in range(7):
    for j in range(7):x,y=i*100+(50 if j%2 else 0),j*100+50;d.ellipse((x-15,y-15,x+15,y+15),fill='#fff2fb')
a=np.asarray(im,'f4')+np.random.default_rng(5).normal(size=(n,n,1))*5;sv('duv.png',a)
import os,glob
fb=[p for p in glob.glob('/usr/share/fonts/**/Inter*',recursive=True) if 'Bold' in p and 'Italic' not in p and 'Display' not in p][0]
for i,tm in enumerate(('23:48','23:31','00:07')):
    im=Image.new('RGB',(600,260),'#140c1c');d=ImageDraw.Draw(im);d.text((300,130),tm,font=ImageFont.truetype(fb,190),fill='#ff7a3a',anchor='mm');im.save('ck%d.png'%i)
for i in range(5):
    if not os.path.exists('ph%d.png'%i):sv('ph%d.png'%i,np.ones((300,300,3),'f4')*hx(('#7ac0f0','#ffd070','#e0a050','#60c0b0','#ff90a0')[i]))
im=Image.new('RGB',(720,1540),'#222')
im.save('cam.png')
