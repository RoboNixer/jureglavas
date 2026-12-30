# textures: wood grain, Gran's notes, old seed label, takeaway menus, petal, leaf, bulb skin, soil bits
import numpy as np,cv2,glob,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
AB=lambda s:ImageFont.truetype([p for p in fl if 'ExtraBold' in p and 'Italic' not in p and 'Display' not in p][0],s)
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.ones((h,w,3),'f4')*np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4');a+=r.normal(size=(h,w,1))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)[...,None]*g;return Image.fromarray(a.clip(0,255).astype('u1'))
def hand(d,x,y,s,f,c,sw=2):d.text((x,y),s,font=f,fill=c,anchor='mm',stroke_width=sw,stroke_fill=c)
def rich(im,p,k=1.3,g=1.3):
    x=np.asarray(im.convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*k,0,1)**g;o=Image.fromarray((x*255).astype('u1'))
    if im.mode=='RGBA':o.putalpha(im.getchannel('A'))
    o.save(p)
r=np.random.default_rng(6);n=cv2.resize(r.random((512,5)).astype('f4'),(1024,1024),interpolation=2)*.55+cv2.resize(r.random((170,3)).astype('f4'),(1024,1024),interpolation=2)*.8+cv2.resize(r.random((1024,40)).astype('f4'),(1024,1024),interpolation=2)*.35
X,Y=np.meshgrid(np.arange(1024,dtype='f4'),np.arange(1024,dtype='f4'));n=cv2.remap(n,X,Y+14*np.sin(X/170)+7*np.sin(X/61+1),1,borderMode=2);n=(n-n.min())/(n.max()-n.min());Image.fromarray((120+n*135).astype('u1')).save('grain.png')
# a small red tulip in crayon, used on the notes
def tul(d,x,y,s,c):
    d.line((x,y,x+4*s,y+58*s),fill='#2f8f3a',width=int(8*s));d.ellipse((x+4*s,y+26*s,x+34*s,y+40*s),fill='#2f8f3a')
    d.polygon([(x-24*s,y-40*s),(x-11*s,y-20*s),(x,y-44*s),(x+11*s,y-20*s),(x+24*s,y-40*s),(x+22*s,y+4*s),(x,y+16*s),(x-22*s,y+4*s)],fill=c)
im=paper(900,620,'#fff8e6',4,3);d=ImageDraw.Draw(im);d.rectangle((14,14,886,606),outline='#e0341c',width=12)
hand(d,385,150,'TULIPS!',CV(215),'#d3182c',7);hand(d,450,345,'Plant before Christmas',CV(92),'#1c2f78',3);hand(d,480,495,'x Gran',CV(150),'#1c2f78',4);tul(d,770,140,1.7,'#e0182c');rich(im,'note.png',1.2,1.15)
im=paper(1000,560,'#fffdf2',3,4);d=ImageDraw.Draw(im);hand(d,500,165,'NOW',CV(230),'#d3182c',8);hand(d,500,330,"they're lovely.",CV(170),'#1c2f78',5);hand(d,560,472,'x Gran',CV(140),'#1c2f78',4);rich(im,'lovely.png',1.2,1.1)
im=paper(900,420,'#f3e3bc',7,5);d=ImageDraw.Draw(im);d.rectangle((18,18,882,402),outline='#5a3a1c',width=6);d.text((450,120),'DATE PALM SEED',font=AB(88),fill='#3a2412',anchor='mm');d.line((90,195,810,195),fill='#5a3a1c',width=4);hand(d,450,295,'2,000 years old',CV(150),'#3a2412',5);rich(im,'seed.png',1.15,1.25)
for k,(t1,c1) in enumerate((('WARDS & CO.','#6b4a28'),('MOSS','#6b4a28'),('FERNS','#6b4a28'),('SHELLS','#6b4a28'),('FEATHERS','#6b4a28'),('BUTTONS','#6b4a28'))):
    im=paper(900,420,'#ead9b2',7,9+k);d=ImageDraw.Draw(im);d.rectangle((18,18,882,402),outline=c1,width=5);hand(d,450,210,t1.title(),CV(190),'#3a2412',4);rich(im,f'lab{k}.png',1.1,1.3)
# menus
im=paper(700,1000,'#d8202c',4,6);d=ImageDraw.Draw(im);d.text((350,130),'PIZZA',font=AB(190),fill='#fff3d8',anchor='mm');d.ellipse((110,260,590,740),fill='#e8a53a');d.ellipse((140,290,560,710),fill='#f7cf52')
rr=random.Random(3)
for _ in range(13):a,q=rr.uniform(0,6.28),rr.uniform(0,165);x,y=350+q*math.cos(a),500+q*math.sin(a);d.ellipse((x-32,y-32,x+32,y+32),fill='#b5281c')
for _ in range(16):a,q=rr.uniform(0,6.28),rr.uniform(0,180);x,y=350+q*math.cos(a),500+q*math.sin(a);d.ellipse((x-16,y-9,x+16,y+9),fill='#2f7a34')
d.text((350,850),'TAKEAWAY',font=AB(100),fill='#fff3d8',anchor='mm');d.text((350,935),'open till midnight',font=AB(48),fill='#ffd45e',anchor='mm');rich(im,'menu1.png')
im=paper(700,1000,'#0f7f86',4,7);d=ImageDraw.Draw(im);d.text((350,120),'NOODLES',font=AB(130),fill='#fff3d8',anchor='mm');d.polygon([(130,430),(570,430),(500,720),(200,720)],fill='#fff3d8')
for k in range(9):pts=[(170+k*42+16*math.sin(j*.8+k),430-j*13) for j in range(9)];d.line(pts,fill='#f7c23a',width=15)
d.line((420,180,600,470),fill='#c22a2a',width=16);d.line((470,170,630,460),fill='#c22a2a',width=16);d.text((350,850),'2 FOR 1',font=AB(130),fill='#ffd45e',anchor='mm');rich(im,'menu2.png')
# petal: pale, tinted per object. dark-to-light streaks, yellowish base
H,W=512,384;r=np.random.default_rng(2);s=cv2.resize(r.random((6,150)).astype('f4'),(W,H),interpolation=2)*.6+cv2.resize(r.random((3,40)).astype('f4'),(W,H),interpolation=2)*.7;s=(s-s.min())/(s.max()-s.min());yy=np.linspace(1,0,H)[:,None];xx=np.linspace(-1,1,W)[None];L=.72+.28*s+.10*np.abs(xx)**2;L=np.clip(L,0,1)
b=np.clip(1-yy*5.5,0,1)[...,None];rgb=np.repeat(L[...,None],3,2);rgb=rgb*(1-b)+np.array([1,.95,.45])*b;Image.fromarray((rgb*255).astype('u1')).save('petal.png')
s=cv2.resize(r.random((2,110)).astype('f4'),(W,H),interpolation=2);s=(s-s.min())/(s.max()-s.min());base=np.array([74,132,74],'f4')*(.72+.42*s[...,None]);base=base*(1-.22*yy[...,None])+np.array([150,178,140])*.22*yy[...,None];Image.fromarray(base.clip(0,255).astype('u1')).save('tleaf.png')
s=cv2.resize(r.random((1,34)).astype('f4'),(W,H),interpolation=2)[...,None]*np.ones((1,1,3))+cv2.resize(r.random((9,24)).astype('f4'),(W,H),interpolation=2)[...,None]*.5;s=(s-s.min())/(s.max()-s.min());base=np.array([158,98,52],'f4')*(.70+.50*s);rim=(cv2.resize(r.random((12,16)).astype('f4'),(W,H),interpolation=2)>.845)[...,None];base=np.where(rim,np.array([205,160,104]),base);Image.fromarray(cv2.GaussianBlur(base.clip(0,255).astype('u1'),(5,5),0)).save('skin.png')
im=Image.new('RGB',(512,512),'#f6f3ee');d=ImageDraw.Draw(im);[d.rectangle((x,0,x+22,512),fill='#2450b8') for x in range(0,512,64)];im.save('pj.png')
sh=['note.png','lovely.png','seed.png','lab1.png','menu1.png','menu2.png','petal.png','tleaf.png','skin.png'];S=Image.new('RGB',(1500,640),'#777')
for i,p in enumerate(sh):q=Image.open(p).convert('RGB');q.thumbnail((290,310));S.paste(q,(i%5*300,i//5*320))
S.save('tex.jpg')
