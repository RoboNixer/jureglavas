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
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
n=640;w=np.array(hx('#a3172c'),'f4')*np.ones((n,n,3),'f4')
def band(x0,wd,c,k):
    global w
    for ax in(0,1):
        m=np.zeros(n,'f4');m[x0:x0+wd]=k;m=m[:,None] if ax==0 else m[None,:];w=w*(1-m[...,None])+np.array(hx(c),'f4')*m[...,None]
for o in range(0,n,160):band(o+20,46,'#1b2f6e',.62);band(o+98,8,'#ffe9b8',.85);band(o+118,8,'#ffe9b8',.6)
tw=((np.add.outer(np.arange(n),np.arange(n))//3)%2)*10-5;Image.fromarray(np.clip(w+tw[...,None]+np.random.default_rng(1).normal(size=(n,n,1))*6,0,255).astype('u1')).save('tartan.png')
