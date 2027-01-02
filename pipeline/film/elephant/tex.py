from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');CV=T_('caveat.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c):d.text((x,y),s,font=f,fill=hx(c),anchor='mm')
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=3
    return f(s)
# arrow boards
for n,t,bg,c in(('b_his.png',"ARTHUR'S",'#ffd23a','#1c2a5a'),('b_my.png','MINE','#ffffff','#d81f3a')):
    im=noise(Image.new('RGB',(900,300),hx(bg)),4,2);d=ImageDraw.Draw(im);mid(d,450 if 'his' not in n else 480,146,t,fit(PM,t,640,230),c);im.save(n)
for n,t,bg,c in(('n7.png','7','#1f3fb0','#ffffff'),('n9.png','9','#0f8a7a','#ffffff')):
    im=Image.new('RGB',(300,300),hx(bg));d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,284,284),30,outline=hx(c),width=10);mid(d,150,142,t,PF(230),c);im.save(n)
# sticky notes
for k,(L,bg) in enumerate(((("SUNDAY:","cut hedge!"),'#ffe05a'),(("Hedge!","THIS Sunday"),'#ff9fc0'),(("HEDGE!!","really."),'#9fe0ff'),(("Hedge?","2027?!"),'#c8f08a'))):
    im=noise(Image.new('RGB',(600,600),hx(bg)),4,k+3);d=ImageDraw.Draw(im)
    for i,t in enumerate(L):mid(d,300,210+190*i,t,fit(PM,t,500,190),'#1c2450')
    im.save(f'st{k}.png')
# paving slabs 1.8 x 1.8 m, 3 x 3
N=1200;r=np.random.default_rng(4);a=np.zeros((N,N,3),'f4');
for i in range(3):
    for j in range(3):a[i*400:i*400+400,j*400:j*400+400]=np.array((188,180,170))*(1+r.uniform(-.07,.07))
a+=cv2.GaussianBlur(r.normal(size=(N,N)).astype('f4'),(0,0),1.1)[...,None]*26+cv2.GaussianBlur(r.normal(size=(N,N)).astype('f4'),(0,0),30)[...,None]*260
for k in(0,400,800):a[max(0,k-5):k+6]*=.45;a[:,max(0,k-5):k+6]*=.45
Image.fromarray(np.clip(a,0,255).astype('u1')).save('slab.png')
# roof tiles
im=Image.new('RGB',(800,800),hx('#8a4038'));d=ImageDraw.Draw(im)
for y in range(0,800,100):
    for x in range(-50,800,100):
        c=np.array(hx('#b8573f'))*r.uniform(.8,1.12);d.rounded_rectangle((x+(50 if (y//100)%2 else 0)+3,y-30,x+(50 if (y//100)%2 else 0)+97,y+92),30,fill=tuple(int(min(255,q)) for q in c))
noise(im,4).save('roof.png')
# windows: day / night
def win(name,base,cur,lit=0,cat=False):
    W,H=600,760;y=np.linspace(0,1,H)[:,None,None];im=np.array(hx(base[0]))*(1-y)+np.array(hx(base[1]))*y;im=np.repeat(im,W,1);im=Image.fromarray(im.astype('u1'));d=ImageDraw.Draw(im)
    if not lit:d.polygon([(330,0),(460,0),(160,H),(30,H)],fill=tuple(min(255,int(q*1.12)) for q in hx(base[0])));im=im.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(im)
    for s in(0,1):
        for k in range(6):
            x=k*26 if s==0 else W-26-k*26;q=.78+.22*math.sin(k*1.9+1);d.polygon([(x,0),(x+27,0),(x+27-(10 if s==0 else -10),H),(x-(10 if s==0 else -10),H)],fill=tuple(int(v*q) for v in hx(cur)))
    im.filter(ImageFilter.GaussianBlur(1.5)).save(name)
win('w_l.png',('#9fc8e8','#dcebf4'),'#ffd94a');win('w_r.png',('#9fc8e8','#dcebf4'),'#12a08c');win('w_ln.png',('#ffcf7a','#ffb04a'),'#ff9c30',1);win('w_rn.png',('#101a3c','#1a2650'),'#0c3a44',1)
# skies
def sky(name,cols,stars=0,cl=.5,seed=3,clc=(255,255,255)):
    W,H=900,1400;yy=np.linspace(0,1,H);C=np.array([hx(c) for c in cols],'f4');a=np.stack([np.interp(yy,np.linspace(0,1,len(C)),C[:,k]) for k in range(3)],-1)[:,None].repeat(W,1);r=np.random.default_rng(seed)
    n=sum(cv2.resize(r.normal(size=(int(7*f),int(3*f))).astype('f4'),(W,H),interpolation=2)/f**.9 for f in(1,2,4,8,16));m=np.clip((n-.25)*.9,0,1)[...,None]*cl;a=a*(1-m)+np.array(clc,'f4')*m
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if stars:
        d=ImageDraw.Draw(im)
        for _ in range(stars):x,y=r.uniform(0,W),r.uniform(0,H);q=r.uniform(.6,2.4);d.ellipse((x-q,y-q,x+q,y+q),fill=(255,250,230))
        d.ellipse((560,300,690,430),fill=(255,246,214))
    im.save(name)
sky('sk_sep.png',('#3f9be8','#8fd0f8','#ffe7b8'));sky('sk_oct.png',('#5f8fd8','#f3c79a','#ffd9a0'));sky('sk_win.png',('#a9bce0','#d5dff2','#f2eef4'),0,.5);sky('sk_jan.png',('#2f8fe8','#86c8fa','#ffd9c8'));sky('sk_ngt.png',('#0a1238','#16266a','#2a4494'),140,.2,5,(90,110,190))
# pyjama stripes
im=np.zeros((64,64,3),'u1');im[:]=hx('#fff3f6');im[:,0:18]=hx('#ff5f8f');im[:,30:36]=hx('#35b5d8');Image.fromarray(im).save('pj.png')
# a letter
im=noise(Image.new('RGB',(600,400),hx('#fffaf0')),3);d=ImageDraw.Draw(im);d.rectangle((500,30,570,110),fill=hx('#e8402f'));[d.line((60,200+50*k,330-40*k,200+50*k),fill=hx('#3a4a80'),width=9) for k in range(3)];im.save('let.png')
im=noise(Image.new('RGB',(600,400),hx('#ffd9e6')),3);d=ImageDraw.Draw(im);d.rectangle((500,30,570,110),fill=hx('#2f62c8'));[d.line((60,200+50*k,330-40*k,200+50*k),fill=hx('#3a4a80'),width=9) for k in range(3)];im.save('let2.png')
# me in my window, last night
im=Image.open('w_ln.png').copy();d=ImageDraw.Draw(im);c=hx('#4a2030')
d.ellipse((225,300,375,485),fill=c);d.ellipse((262,235,338,315),fill=c);d.rectangle((270,460,330,560),fill=c);d.rounded_rectangle((170,540,430,860),80,fill=c)
for q in(-1,1):d.line([(300+q*120,600),(300+q*190,470),(300+q*85,360)],fill=c,width=52,joint='curve');d.ellipse((300+q*85-34,330,300+q*85+34,398),fill=c)
for s in(0,1):
    for k in range(5):x=k*26 if s==0 else 600-26-k*26;q=.75+.25*math.sin(k*1.9+1);d.rectangle((x,0,x+27,760),fill=tuple(int(v*q) for v in hx('#3fb8a0')))
im.filter(ImageFilter.GaussianBlur(2.5)).save('w_me.png')
