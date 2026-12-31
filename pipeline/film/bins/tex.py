# knit tile (height + shade), stripes of the sleeve, blueprints, tags, bus stop flag, tape measure, wood grain
import numpy as np,cv2,math,glob,os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
FB=[p for p in glob.glob('/usr/share/fonts/**/*.*tf',recursive=True)];AB_=[p for p in FB if 'ArchivoBlack' in p.replace(' ','')][0];AB=lambda s:ImageFont.truetype(AB_,s)
IN=lambda s,w='Bold':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
def hx(c):return tuple(int(c[i:i+2],16) for i in(1,3,5))
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=2
    return f(s)
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
# --- stockinette: 8 x 8 stitches, every stitch a V of two leaning strands that dive under the row above
C_,R_=8,8;pw,ph=128,96;Wt,Ht=C_*pw,R_*ph;yy,xx=np.mgrid[0:Ht,0:Wt].astype('f4');H=np.zeros((Ht,Wt),'f4');A=np.zeros_like(H);rg=np.random.default_rng(2)
for r in range(-2,R_+2):
    for c in range(-1,C_+1):
        q=np.random.default_rng((r%R_)*50+(c%C_));j=q.normal(size=4)*.03
        for s in(-1,1):
            x0,y0=(c+.5+s*.07)*pw,(r-.18+j[0])*ph;x1,y1=(c+.5+s*(.36+j[1]))*pw,(r+1.12+j[2])*ph
            dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy);u=((xx-x0)*dx+(yy-y0)*dy)/L/L;d=((xx-x0)*dy-(yy-y0)*dx)/L;bow=np.sin(np.clip(u,0,1)*np.pi)*7*s;d=d-bow
            w=33*(1+j[3])*(.62+.38*np.sin(np.clip(u*1.05+.05,0,1)*np.pi)**.6);k=np.clip(1-(d/w)**2,0,1);h=np.sqrt(k)*(.72+.28*np.sin(np.clip(u,0,1)*np.pi)+.16*u)*((u>-.02)&(u<1.02))
            h=h*(1+.055*np.sin((d*.9+u*L*.55)*.42))
            m=h>H;H=np.where(m,h,H)
H=H/H.max();Hb=cv2.GaussianBlur(H,(0,0),1.1);Image.fromarray((Hb*255).astype('u1')).save('knit_h.png')
ao=np.clip((Hb-cv2.GaussianBlur(Hb,(0,0),16))*1.3+.86,0,1.12)*(.40+.60*np.clip(Hb*1.35,0,1)**.8);Image.fromarray(np.clip(ao*235,0,255).astype('u1')).save('knit_s.png')
FT=lambda p:(lambda s:ImageFont.truetype(p,s))
WK=FT('homemade-apple.ttf');MK=FT('permanent-marker.ttf');PK=FT('patrick-hand.ttf')
def rich(im,p,k=1.25,g=1.2):
    x=np.asarray(im.convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*k,0,1)**g;o=Image.fromarray((x*255).astype('u1'))
    if im.mode=='RGBA':o.putalpha(im.getchannel('A'))
    o.save(p)
def hand(d,x,y,s,f,c,sw=0):d.text((x,y),s,font=f,fill=c,anchor='mm',stroke_width=sw,stroke_fill=c)
# bricks: one tile = 4 x 8 courses, 0.9 m x 0.6 m
W,H=1200,800;r=np.random.default_rng(4);im=Image.new('RGB',(W,H),'#cbb9a8');hm=Image.new('L',(W,H),60);d=ImageDraw.Draw(im);dh=ImageDraw.Draw(hm);cs=['#b4513a','#c4634a','#a8432f','#bd5a40','#cf7455','#9c3d2c']
for j in range(8):
    for i in range(-1,5):
        x=(i+.5*(j%2))*300;y=j*100;c=cs[r.integers(len(cs))]
        for q in((0,W) if x<0 else (0,)):
            d.rounded_rectangle((x+q+6,y+6,x+q+294,y+94),8,fill=c);dh.rounded_rectangle((x+q+6,y+6,x+q+294,y+94),12,fill=int(200+r.integers(-25,40)))
        if x+294>W:c2=c;d.rounded_rectangle((x-W+6,y+6,x-W+294,y+94),8,fill=c2);dh.rounded_rectangle((x-W+6,y+6,x-W+294,y+94),12,fill=200)
a=np.asarray(im,'f4');n=r.normal(size=(H,W))*9+cv2.resize(r.normal(size=(27,40)).astype('f4'),(W,H))*9;Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1')).save('brick.png');h=np.asarray(hm,'f4')+r.normal(size=(H,W))*8;cv2.imwrite('brick_h.png',cv2.GaussianBlur(np.clip(h,0,255),(0,0),2.5))
# sticky notes
def note(p,bg,L,F,c,seed,sz):
    im=paper(900,900,bg,3,seed);d=ImageDraw.Draw(im);y=450-(len(L)-1)*sz*.52
    for i,s in enumerate(L):hand(d,450+(-1)**i*10,y+i*sz*1.04,s,fit(F,s,800,sz),c,3)
    rich(im,p,1.35,1.25)
note('n_me.png','#ffe14a',['Ben!','Thanks for','the bins!','x'],CV,'#16307a',3,215)
note('n_ben.png','#ff8fb4',['No,','thank YOU!','x Ben'],MK,'#26262b',5,190)
# Walter's card on the biscuit tin
im=paper(1200,1000,'#fffaf0',3,9);d=ImageDraw.Draw(im)
for i in range(7):d.line((60,235+i*118,1140,235+i*118),fill='#c9d8ea',width=3)
for i,(s,z) in enumerate((('To the Council',88),('Thank you for',86),('doing my bin!',96),('Walter, No. 6  x',82))):hand(d,600,185+i*205,s,fit(WK,s,1040,z),'#1c2f86',2)
rich(im,'n_wal.png',1.2,1.2)
# white painted digits for the bins (alpha), brass style house numbers use the same
for k in '86':
    im=Image.new('RGBA',(600,800),(255,255,255,0));d=ImageDraw.Draw(im);f=PK(900);d.text((300,400),k,font=f,fill=(255,255,255,255),anchor='mm',stroke_width=30,stroke_fill=(255,255,255,255));a=np.asarray(im).copy();q=np.random.default_rng(int(k));n=cv2.resize(q.normal(size=(100,75)).astype('f4'),(600,800));a[...,3]=np.where(n>2.15,0,a[...,3]);Image.fromarray(a).save(f'd_{k}.png')
# foil balloon print, mug prints
im=Image.new('RGBA',(900,900),(255,255,255,0));d=ImageDraw.Draw(im)
for i,s in enumerate(("It's","a girl!")):hand(d,450,330+i*230,s,fit(CV,s,760,300),'#ffffff',9)
im.save('balloon.png')
for s,c in(('HIM','#17346f'),('ME','#a81645')):
    im=Image.new('RGBA',(1000,500),(255,255,255,0));d=ImageDraw.Draw(im);d.text((500,250),s,font=AB(330),fill=c,anchor='mm');im.save(f'mug_{s}.png')
# biscuit tin: red with white stars, lid text
im=Image.new('RGB',(2400,500),'#c3132a');d=ImageDraw.Draw(im);q=random.Random(3)
def star(x,y,R,c):
    for k in range(6):
        a=k*math.pi/3;d.line((x,y,x+R*math.cos(a),y+R*math.sin(a)),fill=c,width=6)
        for u in(.55,.8):
            for s in(-1,1):b=a+s*.9;d.line((x+R*u*math.cos(a),y+R*u*math.sin(a),x+R*u*math.cos(a)+R*.25*math.cos(b),y+R*u*math.sin(a)+R*.25*math.sin(b)),fill=c,width=5)
for i in range(12):star(100+i*200,250,78,'#fff4e0');star(200+i*200,110,34,'#ffd45e');star(200+i*200,390,34,'#ffd45e')
d.rectangle((0,0,2400,26),fill='#ffd45e');d.rectangle((0,474,2400,500),fill='#ffd45e');im.save('tin.png')
im=Image.new('RGB',(1000,1000),'#c3132a');d=ImageDraw.Draw(im);star(500,500,380,'#fff4e0');d.ellipse((40,40,960,960),outline='#ffd45e',width=20);im.save('tinlid.png')
def sky(p,L,stars=0,sd=1):
    w,h=1400,900;a=np.zeros((h,w,3),'f4');Y=np.linspace(0,1,h)
    for k in range(3):a[...,k]=np.interp(Y,[q[0] for q in L],[hx(q[1])[k] for q in L])[:,None]
    r=np.random.default_rng(sd);a+=r.normal(size=(h,w,1))*1.2
    if stars:
        for _ in range(stars):x,y=r.integers(5,w-5),int(r.uniform(5,h*.75));cv2.circle(a,(int(x),y),int(r.choice([1,1,1,2])),(255,250,235),-1,cv2.LINE_AA)
    return a
def clouds(a,c,k,sd,y0,y1):
    h,w=a.shape[:2];r=np.random.default_rng(sd);n=sum(cv2.resize(r.normal(size=(int(5*2**i),int(5*2**i))).astype('f4'),(w,h),interpolation=2)/1.8**i for i in range(5));m=np.clip((n-.35)*.7,0,1)*np.clip((np.linspace(0,1,h)-y0)/.15,0,1)[:,None]*np.clip((y1-np.linspace(0,1,h))/.15,0,1)[:,None]*k;return a*(1-m[...,None])+np.array(hx(c),'f4')*m[...,None]
sv=lambda a,p:Image.fromarray(np.clip(a,0,255).astype('u1')).save(p)
sv(clouds(sky(0,[(0,'#5b86e0'),(.45,'#f7a7c4'),(.8,'#ffd0a0'),(1,'#ffe6c0')]),'#ffd9e4',.8,3,.05,.8),'sk_dawn.png')
sv(clouds(sky(0,[(0,'#2f8cf0'),(.7,'#a6dcff'),(1,'#e6f6ff')]),'#ffffff',.95,5,.0,.75),'sk_day.png')
sv(sky(0,[(0,'#050b2c'),(.6,'#142664'),(1,'#3c4a9a')],420,2),'sk_night.png')
# tartan cloth for Walter's slippers
n=640;w=np.array(hx('#a3172c'),'f4')*np.ones((n,n,3),'f4')
def band(x0,wd,c,k):
    global w
    for ax in(0,1):
        m=np.zeros(n,'f4');m[x0:x0+wd]=k;m=m[:,None] if ax==0 else m[None,:];w=w*(1-m[...,None])+np.array(hx(c),'f4')*m[...,None]
for o in range(0,n,160):band(o+20,46,'#1b2f6e',.62);band(o+98,8,'#ffe9b8',.85);band(o+118,8,'#ffe9b8',.6)
tw=((np.add.outer(np.arange(n),np.arange(n))//3)%2)*10-5;Image.fromarray(np.clip(w+tw[...,None]+np.random.default_rng(1).normal(size=(n,n,1))*6,0,255).astype('u1')).save('tartan.png')
