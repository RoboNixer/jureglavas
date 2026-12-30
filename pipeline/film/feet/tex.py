# TEXTURES for the feet film: knitted socks (stitch by stitch), pyjama plaids, clock dial, sparkler packets, notes
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math,cv2,glob
R=np.random.default_rng(4)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],'f4')
def hw(s,w=700):f=ImageFont.truetype('caveat.ttf',s);f.set_variation_by_axes([w]);return f
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='ExtraBold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
# ---- a knitted V stitch
CW,CH=20,16
def tile():
    S=4;h=np.zeros((CH*S*2,CW*S),'f4');Y,X=np.mgrid[0:CH*S*2,0:CW*S].astype('f4')
    for k in(-1,1):
        for dy in(-1,0,1,2):
            cx=CW*S*(.5+k*.245);cy=CH*S*(dy+.5);a=k*.52;x=(X-cx)*math.cos(a)+(Y-cy)*math.sin(a);y=-(X-cx)*math.sin(a)+(Y-cy)*math.cos(a);h=np.maximum(h,np.clip(1-(x/(CW*S*.235))**2-(y/(CH*S*.80))**2,0,1)**.5*(1-.10*np.sin(y*.55+x*.8)**2))
    return cv2.resize(h[:CH*S],(CW,CH),interpolation=cv2.INTER_AREA)
T=tile();NC,NR=40,84   # stitches round, rows toe -> cuff
def sock(name,fn):
    g=np.zeros((NR,NC,3),'f4')
    for r in range(NR):
        for c in range(NC):g[r,c]=hx(fn(r,c))
    g*=R.uniform(.93,1.05,(NR,NC,1));im=np.kron(g,np.ones((CH,CW,1)));H=np.tile(T,(NR,NC));im*=(.34+.74*H)[...,None];n=cv2.GaussianBlur(R.normal(size=H.shape).astype('f4'),(0,0),1.0)*18;im+=n[...,None]
    Image.fromarray(np.clip(im,0,255).astype('u1')).save(f's_{name}.png');Image.fromarray((np.clip(H+n/140,0,1)*255).astype('u1')).save('s_h.png')
def rib(r):return r>=NR-9
HEART=["0110110","1111111","1111111","0111110","0011100","0001000"];TREE=["0001000","0011100","0111110","0011100","0111110","1111111","0001000"];STAR=["0001000","1001001","0101010","0011100","0101010","1001001","0001000"]
def motif(M,r,c,r0,step):   # upright when the toes point up (row 0 = toe)
    q=(r-r0)%step
    if r<r0 or q>=len(M):return False
    c2=(c+(4 if ((r-r0)//step)%2 else 0))%8;return c2<7 and M[q][c2]=='1'
def m1(base,toe,mot,M,step=11,r0=17):return lambda r,c:toe if r<9 or rib(r) or 40<=r<50 and False else (mot if motif(M,r,c,r0,step) else base)
def st(a,b,n=4,toe=None):return lambda r,c:(toe if toe and (r<9 or rib(r)) else (a if (r//n)%2 else b))
def dots(a,b,toe):return lambda r,c:toe if r<9 or rib(r) else (b if (r%7 in(0,1) and (c+(4 if (r//7)%2 else 0))%8 in(0,1)) else a)
sock('me0',m1('#e9e2d2','#e2483d','#e2483d',HEART));sock('me1',st('#f3b52c','#1f8f86',4,'#1f8f86'));sock('me2',dots('#e86f9a','#fff4e4','#fff4e4'));sock('me3',m1('#2f9c6a','#f6efe0','#f6efe0',TREE,12));sock('me4',st('#ef6b3a','#f7ead2',3,'#7a2f8f'));sock('me5',m1('#7ec8c9','#f2b52a','#ffffff',STAR,12))
sock('me',m1('#f6efe2','#19a08e','#e23a55',HEART,11))        # last year: hearts
sock('pe0',st('#2c4a8f','#dfe6f2',5,'#2c4a8f'));sock('pe1',m1('#7b2f3e','#efe2c8','#efe2c8',TREE,12));sock('pe2',st('#58616e','#8d97a5',2,'#f2b52a'));sock('pe3',dots('#1f7f78','#f6c546','#f6c546'));sock('pe4',m1('#33415f','#e8534a','#f2efe6',STAR,12));sock('pe5',st('#4f8f3a','#f0d24a',6,'#4f8f3a'))
sock('pe',st('#243f86','#f4c22f',4,'#243f86'))               # last year: navy and yellow stripes
sock('k1',st('#ff7a3c','#ffe07a',4,'#ff7a3c'));sock('k2',dots('#8f63d8','#ffffff','#ffd23c'))
# ---- pyjama cloth
def plaid(name,b,s1,s2,n=6,sz=768):
    X=np.arange(sz);def_=lambda t:((t*n/sz)%1);w1=lambda t:(np.abs(def_(t)-.5)<.16).astype('f4');w2=lambda t:((np.abs(def_(t)-.10)<.020)|(np.abs(def_(t)-.90)<.020)).astype('f4');B=hx(b)[None,None];im=np.ones((sz,sz,3),'f4')*B
    a=.42*(w1(X)[None]+w1(X)[:,None]);im=im*(1-a[...,None])+hx(s1)*a[...,None];a=np.clip(.55*(w2(X)[None]+w2(X)[:,None]),0,1);im=im*(1-a[...,None])+hx(s2)*a[...,None];tw=(np.add.outer(X,X)%6<3)*.08+.96;im*=tw[...,None];im+=cv2.GaussianBlur(R.normal(size=(sz,sz)).astype('f4'),(0,0),1.2)[...,None]*10;Image.fromarray(np.clip(im,0,255).astype('u1')).save(f'p_{name}.png')
plaid('me','#cfe3f5','#4a86c6','#f2f7ff');plaid('pe','#b5262f','#143a34','#f2d68a');plaid('k1','#ffd23c','#ff8a3c','#ffffff',8);plaid('k2','#a9e0d0','#4fb8a8','#ffffff',8);plaid('robe','#1d4d45','#0e2a3a','#e6b93c',4)
def duvet():
    s=1024;im=Image.new('RGB',(s,s),'#1f9aa6');d=ImageDraw.Draw(im);r=np.random.default_rng(3)
    for i in range(6):
        for j in range(6):
            x=(i+.5+(.5 if j%2 else 0))*s/6%s;y=(j+.5)*s/6;c=['#ffe07a','#ff8a5c','#ffffff'][(i+2*j)%3];q=[]
            for k in range(10):a=k*math.pi/5-math.pi/2+(i*j)%5*.2;ra=34 if k%2==0 else 15;q.append((x+ra*math.cos(a),y+ra*math.sin(a)))
            d.polygon(q,fill=c)
    im.save('duvet.png')
duvet()
# ---- the clock dial
from PIL import features as _f
FE=['lnum'] if _f.check('raqm') else None
def dial():
    s=1600;im=Image.new('RGB',(s,s),'#fff6e2');d=ImageDraw.Draw(im);c=s/2;f=ImageFont.truetype('pf900.ttf',208)
    for i in range(60):
        a=i*math.pi/30;r0,r1=(c*.88,c*.945) if i%5 else (c*.84,c*.945);w=9 if i%5 else 24;d.line((c+r0*math.sin(a),c-r0*math.cos(a),c+r1*math.sin(a),c-r1*math.cos(a)),fill='#1c2a33',width=w)
    for i in range(1,13):
        a=i*math.pi/6;x,y=c+c*.665*math.sin(a),c-c*.665*math.cos(a);t=str(i);b=d.textbbox((0,0),t,font=f,features=FE);d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=f,features=FE,fill='#d5311f' if i==12 else '#1c2a33')
    f=F(44,'Bold');t='MIDNIGHT, SHARP';d.text((c-d.textlength(t,font=f)/2,c+190),t,font=f,fill='#7a7466') if 0 else None
    im.save('dial.png')
dial()
# ---- sparkler packet (front of the box)
def pack(name,bg,c2):
    w,h=420,1500;im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);r=np.random.default_rng(len(name))
    for cx,cy,q in((210,420,1.0),(110,820,.55),(320,1010,.6)):
        for k in range(26):
            a=k*2*math.pi/26+r.normal()*.05;l=170*q*r.uniform(.7,1.05);d.line((cx+22*q*math.cos(a),cy+22*q*math.sin(a),cx+l*math.cos(a),cy+l*math.sin(a)),fill=c2 if k%2 else '#ffffff',width=int(9*q));e=l+14*q;d.ellipse((cx+e*math.cos(a)-7*q,cy+e*math.sin(a)-7*q,cx+e*math.cos(a)+7*q,cy+e*math.sin(a)+7*q),fill='#ffe9a0')
        d.ellipse((cx-22*q,cy-22*q,cx+22*q,cy+22*q),fill='#fff')
    d.rectangle((0,0,w,150),fill=c2);f=F(66);t='SPARK';d.text(((w-d.textlength(t,font=f))/2,8),t,font=f,fill=bg);t='LERS';d.text(((w-d.textlength(t,font=f))/2,74),t,font=f,fill=bg)
    l=Image.new('L',(800,170),0);ImageDraw.Draw(l).text((0,0),'SPARKLERS',font=F(128),fill=255);l=l.crop(l.getbbox()).rotate(90,expand=True);im.paste('#ffffff',(w-l.width-18,1470-l.height),l) if 0 else None
    d.rectangle((0,1330,w,1500),fill=c2);f=F(100);t='x 5';d.text(((w-d.textlength(t,font=f))/2,1352),t,font=f,fill=bg);im.save(f'pk_{name}.png')
for i,(a,b) in enumerate((('#122a78','#ffc62e'),('#7a1c86','#ffd45e'),('#0d6b62','#ffcf3a'),('#c4241c','#ffe07a'),('#1b1f4f','#ff8f3c'),('#0f5aa8','#ffd23c'),('#8a1540','#ffc62e'))):pack(str(i),a,b)
def tag(fn,lines,w=900,h=520,bg='#fff6df',sz=150,col='#c02338'):
    im=Image.new('RGB',(w,h),bg);a=np.asarray(im,'f4');a+=cv2.GaussianBlur(R.normal(size=(h,w)).astype('f4'),(0,0),2)[...,None]*8;im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im);y=(h-len(lines)*sz*.86)/2-sz*.12
    for t in lines:f=hw(sz);d.text(((w-d.textlength(t,font=f))/2,y),t,font=f,fill=col,stroke_width=2,stroke_fill=col);y+=sz*.86
    im.save(fn)
tag('tag.png',['For OUR midnight','x Pete'],sz=136)
# ---- hall wallpaper
def wallp():
    s=512;im=Image.new('RGB',(s,s),'#f0b545');d=ImageDraw.Draw(im)
    for i in range(4):
        for j in range(4):
            x=(i+(.5 if j%2 else 0))*s/4;y=(j+.5)*s/4
            for dx in(0,-s,s):d.ellipse((x+dx-30,y-44,x+dx+30,y+44),outline='#fbe3a4',width=7);d.ellipse((x+dx-10,y-16,x+dx+10,y+16),fill='#d9662b')
    im.save('hallp.png')
wallp()
