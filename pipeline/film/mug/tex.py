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
PM=lambda s:ImageFont.truetype('permanent-marker.ttf',s);PHF=lambda s:ImageFont.truetype('patrick-hand.ttf',s)
def words(name,lines,col,seed=1,rough=3):   # brush writing on glaze: uneven ink, alpha
    W=1024;l=Image.new('L',(W,W),0);d=ImageDraw.Draw(l)
    for tx,y,w,dx in lines:
        f=fit(PM,tx,w,460);d.text((W/2+dx,y),tx,font=f,fill=255,anchor='mm')
    a=np.asarray(l,'f4')/255;r=np.random.default_rng(seed);n=lambda k:cv2.resize(r.normal(size=(W//k,W//k)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC)
    yy,xx=np.mgrid[0:W,0:W].astype('f4');a=cv2.remap(a,xx+n(24)*rough,yy+n(24)*rough,1);a=np.clip((cv2.GaussianBlur(a,(0,0),2.2)-.5)*3.2+.5,0,1);ink=np.clip(1-.10*n(10)-.10*n(40),.68,1)
    c=np.array(hx(col),'f4');im=np.dstack([np.repeat((c*1.0)[None,None],W,0).repeat(W,1),a*ink*255]);Image.fromarray(np.clip(im,0,255).astype('u1'),'RGBA').save(name)
words('w_marry.png',[('MARRY',405,830,0),('ME?',640,560,0)],'#0c1a5e')
words('w_yes.png',[('YES!',520,800,0)],'#c4102a',4)
# gingham cloth, turquoise
W=1024;n=8;c0,c1,c2=[np.array(hx(q),'f4') for q in('#f6fbf8','#67cfc6','#12a79d')];g=np.zeros((W,W),'f4');s=W//n
k=(np.arange(W)//s)%2;g=(k[:,None]+k[None]);im=np.where(g[...,None]==0,c0,np.where(g[...,None]==1,c1,c2));r=np.random.default_rng(3);yy,xx=np.mgrid[0:W,0:W]
wv=(.5+.5*np.sin(xx*2*np.pi/8))*(.5+.5*np.sin(yy*2*np.pi/8+np.pi*((xx//8)%2)));im=im*(.90+.14*wv[...,None])+r.normal(size=(W,W,1))*3;Image.fromarray(np.clip(im,0,255).astype('u1')).save('ging.png');Image.fromarray((wv*255).astype('u1')).save('ging_h.png')
# cream wallpaper with little turquoise teapots? no: small leaves, very pale, so shadows read
W=800;im=np.ones((W,W,3),'f4')*np.array(hx('#ffe9bd'),'f4');P=Image.fromarray(im.astype('u1'));d=ImageDraw.Draw(P)
def leaf(x,y,a,l,c):
    q=[(x+l*math.cos(a)*u-l*.20*math.sin(a)*math.sin(math.pi*u)*sg,y+l*math.sin(a)*u+l*.20*math.cos(a)*math.sin(math.pi*u)*sg) for sg,us in((1,np.linspace(0,1,12)),(-1,np.linspace(1,0,12))) for u in us];d.polygon(q,fill=c)
for i in range(4):
    for j in range(4):
        x,y=100+i*200,(100+j*200+(i%2)*100)%800
        for oy in(-800,0,800):
            for a in(-2.2,-1.57,-.94):leaf(x,y+oy,a,52,'#f6d596')
P.save('wallp.png')
# car plate, sign, teabag tag, butter, milk, egg box, drawings
def card(name,w,h,c,lines,seed=1,border=None,font=PM):
    P=paper(w,h,c,4,seed).convert('RGB');d=ImageDraw.Draw(P)
    if border:d.rounded_rectangle((14,14,w-14,h-14),30,outline=border,width=12)
    for tx,y,mw,sz,col in lines:d.text((w/2,y),tx,font=fit(font,tx,mw,sz),fill=col,anchor='mm')
    P.save(name)
card('plate.png',800,190,'#ffd21f',[('TEA 4 2',100,620,170,'#111111')],1,'#111111',IN)
card('sign.png',1100,620,'#fff8e6',[('SHE FINISHED',215,930,230,'#d8152c'),('HER TEA!',420,860,260,'#d8152c')],2)
P=paper(260,300,'#fffaf0',3,5);d=ImageDraw.Draw(P);d.rectangle((0,0,260,60),fill='#d8152c')
def heart(d,x,y,s,c):
    t=np.linspace(0,2*np.pi,60);d.polygon([(x+s*16*math.sin(a)**3/17,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/17) for a in t],fill=c)
heart(d,130,175,72,'#d8152c');P.save('tag.png')
card('milk.png',400,560,'#eaf6ff',[('MILK',250,320,150,'#1660c8')],3,None,IN);card('butter.png',700,260,'#ffe27a',[('BUTTER',130,560,150,'#a05a00')],4,None,IN);card('jam.png',400,260,'#fffdf4',[('plum jam',130,320,110,'#6a1a5a')],5,None,CV)
# asphalt
W=1024;r=np.random.default_rng(8);g=r.normal(size=(W,W))*16+cv2.resize(r.normal(size=(64,64)).astype('f4'),(W,W),interpolation=2)*6+122;Image.fromarray(np.clip(np.dstack([g,g,g*1.05]),0,255).astype('u1')).save('asph.png')
