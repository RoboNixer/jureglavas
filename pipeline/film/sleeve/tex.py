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
# --- stripes: 11.5 m of sleeve, a new wool every month (cuff first = the oldest wool... he started at the cuff in February)
SC=['#d81f2a','#fff3dc','#1f5fd0','#ff6f9c','#12a594','#ffc21f','#d81f2a','#7a3cc4','#fff3dc','#ff6a1f','#1f5fd0','#ff6f9c'];LEN=11.5
def stripes(name,cols,seg=.30,thin='#fff3dc',L=LEN,n=4096):
    im=np.zeros((n,4,3),'u1')
    for i in range(n):
        d=i/n*L;k=int(d/seg);f=(d/seg)%1;c=cols[k%len(cols)]
        if .86<f<.93:c=thin if c!=thin else '#d81f2a'
        im[i,:]=hx(c)
    Image.fromarray(im[::-1]).save(name)
stripes('st_main.png',SC);stripes('st_sock.png',['#12a594','#ffd0dd'],.12,'#fff3dc');stripes('st_cardi.png',['#6d1f4a'],9,'#6d1f4a')
# --- blueprints
def blue(name,kind,val):
    w,h=1200,1500;im=paper(w,h,'#1450b4',5,4);d=ImageDraw.Draw(im,'RGBA')
    for x in range(0,w,50):d.line([(x,0),(x,h)],fill=(255,255,255,34 if x%250 else 70),width=2)
    for y in range(0,h,50):d.line([(0,y),(w,y)],fill=(255,255,255,34 if y%250 else 70),width=2)
    W_=(255,255,255,255);lw=11;d.rectangle((34,34,w-34,h-34),outline=W_,width=7)
    def ln(p,wd=lw,c=W_):d.line(p,fill=c,width=wd,joint='curve')
    def dim(x0,y0,x1,y1,t,f,off=(0,0)):
        ln([(x0,y0),(x1,y1)],6);a=math.atan2(y1-y0,x1-x0)
        for X,Y,s in((x0,y0,1),(x1,y1,-1)):
            for b in(-.45,.45):ln([(X,Y),(X+s*34*math.cos(a+b),Y+s*34*math.sin(a+b))],6)
        d.text(((x0+x1)/2+off[0],(y0+y1)/2+off[1]),t,font=f,fill=W_,anchor='mm')
    if kind=='jumper':
        d.text((600,150),'JUMPER',font=AB(150),fill=W_,anchor='mm')
        # body, neck, right sleeve finished; left sleeve dashed = unknown
        ln([(420,430),(520,390),(560,430),(640,430),(680,390),(780,430)]);ln([(420,430),(400,560),(410,1180),(790,1180),(800,560),(780,430)]);ln([(410,1110),(790,1110)],6)
        P=[(780,430),(870,500),(995,960),(900,990),(800,640)];P2=[(1200-x,y) for x,y in P]
        for (ax,ay),(bx,by) in list(zip(P,P[1:]))+list(zip(P2,P2[1:])):
            n=max(2,int(math.hypot(bx-ax,by-ay)/40))
            for i in range(0,n,1):
                if i%2==0:ln([(ax+(bx-ax)*i/n,ay+(by-ay)*i/n),(ax+(bx-ax)*(i+.9)/n,ay+(by-ay)*(i+.9)/n)],lw)
        im2=im;hand_(d,600,1325,'ARM:  '+(val or '?')+' cm',250,'#ffe14a')
        d.ellipse((66,1186,1134,1462),outline=hx('#ff4a3d')+(255,),width=16);d.arc((54,1176,1146,1472),200,330,fill=hx('#ff4a3d')+(255,),width=13)
        ln([(1000,985),(985,1190)],14,hx('#ff4a3d')+(255,));ln([(955,1140),(983,1196),(1026,1150)],14,hx('#ff4a3d')+(255,))
    else:
        hand_(d,600,170,'What size are',215,'#ffffff');hand_(d,600,360,'your feet?',270,'#ffe14a')
        ln([(420,500),(420,940),(330,1050),(230,1110),(200,1200),(260,1290),(420,1300),(640,1190),(720,1060),(720,500),(420,500)],14);ln([(420,590),(720,590)],7);ln([(420,940),(560,1060),(720,1060)],7);ln([(300,1075),(370,1290)],7)
        hand_(d,930,900,'? cm',220,'#ffe14a');hand_(d,890,1340,'x Grandad',140,'#ffffff')
    im=im.convert('RGB');im.save(name)
def hand_(d,x,y,s,sz,fill='#ffffff'):f=CV(sz);d.text((x,y),s,font=f,fill=fill,anchor='mm',stroke_width=max(2,sz//38),stroke_fill=fill)
blue('bp_q.png','jumper',None);blue('bp_61.png','jumper','61');blue('bp_sock.png','sock',None)
# --- notes, tags, signs
def note(name,w,h,c,L,seed=3,hole=None):
    im=paper(w,h,c,4,seed);d=ImageDraw.Draw(im)
    for x,y,s,sz,col in L:
        while CV(sz).getlength(s)>w*.88:sz-=2
        hand_(d,x,y,s,sz,col)
    if hole:x,y=hole;d.ellipse((x-34,y-34,x+34,y+34),fill='#d9462c');d.ellipse((x-17,y-17,x+17,y+17),fill='#2a1a10')
    im.save(name)
note('t_long.png',1000,700,'#fff2d2',[(530,230,'Long enough',230,'#16255e'),(530,410,'now, love?',230,'#16255e'),(640,590,'x Grandad',150,'#c4142e')],hole=(90,350))
note('t_61.png',900,560,'#fff2d2',[(490,200,'61 cm,',240,'#16255e'),(490,400,'exactly! x',210,'#c4142e')],hole=(90,280))
for m,c in(('MAY','#ff5a8a'),('AUGUST','#ffb400'),('FEB','#d81f2a')):
    im=paper(700,360,'#fff6e2',4,5);d=ImageDraw.Draw(im);d.rectangle((0,0,700,58),fill=c);d.text((350,212),m,font=fit(AB,m,620,210),fill='#16255e',anchor='mm');im.save(f's_{m}.png')
im=Image.new('RGB',(900,1050),'#f7f5ee');d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,874,1024),50,outline='#c8102e',width=26)
d.rounded_rectangle((190,110,710,480),60,fill='#c8102e')
for i in range(4):d.rounded_rectangle((232+i*112,160,232+i*112+92,290),16,fill='#f7f5ee')
d.rectangle((190,345,710,372),fill='#f7f5ee')
for x in(310,590):d.ellipse((x-52,430,x+52,534),fill='#1a1a1a');d.ellipse((x-20,462,x+20,502),fill='#f7f5ee')
d.text((450,670),'BUS',font=AB(230),fill='#16255e',anchor='mm');d.text((450,880),'STOP',font=AB(230),fill='#16255e',anchor='mm');im.save('flag.png')
# --- tape measure 0..80 cm, digits upright when the tape runs up the frame; 100 px = 1 cm, 300 px wide
n=80;im=paper(300,n*100,'#ffcf1a',3,6);d=ImageDraw.Draw(im)
for i in range(n*10):
    y=n*100-i*10;l=150 if i%10==0 else 95 if i%5==0 else 58;d.line([(0,y),(l,y)],fill='#15120a',width=5 if i%10==0 else 3)
for i in range(1,n):
    red=i%10==0 or i==61;f=AB(96);d.text((222,n*100-i*100+2),str(i),font=fit(AB,str(i),130,96),fill='#d3141e' if red else '#15120a',anchor='mm')
im.save('tape.png')
n=np.random.default_rng(3).normal(size=(1024,64)).astype('f4');n=np.random.default_rng(3).normal(size=(64,1024)).astype('f4');n=cv2.GaussianBlur(cv2.resize(n,(1024,1024),interpolation=2),(0,0),1.2)
n=sum(cv2.resize(np.random.default_rng(3+k).normal(size=(3+k*2,1024//(1+k))).astype('f4'),(1024,1024),interpolation=2)/(1+.5*k) for k in range(4))
n=cv2.GaussianBlur(n,(0,0),1.4);X,Y=np.meshgrid(np.arange(1024,dtype='f4'),np.arange(1024,dtype='f4'));n=cv2.remap(n,X+14*np.sin(Y/170)+7*np.sin(Y/61+1),Y,1,borderMode=2);n=(n-n.min())/(n.max()-n.min());Image.fromarray((120+n*135).astype('u1')).save('grain.png')
