from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf');PH=T_('patrick-hand.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));rr=np.random.default_rng(4)
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c):d.text((x,y),s,font=f,fill=hx(c) if isinstance(c,str) else c,anchor='mm')
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=2
    return f(s)
def daisy(d,x,y,r,p='#ffffff',c='#ff9a1f',a0=0,n=10):
    for k in range(n):
        a=a0+2*math.pi*k/n;px,py=x+r*.62*math.cos(a),y+r*.62*math.sin(a);q=Image.new('L',(1,1));e=[(px+r*.40*math.cos(t)*math.cos(a)-r*.17*math.sin(t)*math.sin(a),py+r*.40*math.cos(t)*math.sin(a)+r*.17*math.sin(t)*math.cos(a)) for t in np.linspace(0,6.28,18)];d.polygon(e,fill=hx(p))
    d.ellipse((x-r*.27,y-r*.27,x+r*.27,y+r*.27),fill=hx(c))
# --- the duvet: sunshine yellow with daisies
W,H=1500,1050;im=Image.new('RGB',(W,H),hx('#ffc814'));d=ImageDraw.Draw(im)
for i in range(6):
    for j in range(4):daisy(d,130+i*250,(130 if i%2 else 20)+j*270,92,a0=i+j)
noise(im,4,3).save('duvet.png')
# --- my duvet: sky blue with clouds
im=Image.new('RGB',(W,H),hx('#2f9cf0'));d=ImageDraw.Draw(im)
def cloud(x,y,s):
    for dx,dy,r in((-60,10,46),(0,-14,66),(62,8,50),(110,22,32),(-104,24,30)):d.ellipse((x+dx*s-r*s,y+dy*s-r*s,x+dx*s+r*s,y+dy*s+r*s),fill=(255,255,255))
    d.rounded_rectangle((x-128*s,y+12*s,x+138*s,y+56*s),22*s,fill=(255,255,255))
for i in range(5):
    for j in range(4):cloud(150+i*330+(160 if j%2 else 0),120+j*270,1.0)
noise(im,4,3).save('cloud.png')
# --- tablecloth: red gingham
n=960;a=np.ones((n,n,3),'f4')*np.array(hx('#fffaf0'),'f4');red=np.array(hx('#e3202c'),'f4')
s=((np.arange(n)//80)%2).astype('f4')*.5;k=np.clip(s[:,None]+s[None,:],0,1)[...,None];a=a*(1-k)+red*k;noise(Image.fromarray(a.astype('u1')),5).save('ging.png')
im=Image.new('RGB',(600,600),hx('#fffdf8'));d=ImageDraw.Draw(im)
for i in range(15):
    for (px,py) in((i*42.8,0),(i*42.8,600),(0,i*42.8),(600,i*42.8)):d.ellipse((px-24,py-24,px+24,py+24),fill=hx('#ff8ac0'))
for i in range(5):
    for j in range(5):d.ellipse((90+i*105-15,90+j*105-15,90+i*105+15,90+j*105+15),fill=hx('#ff5aa0'))
noise(im,3).save('hanky.png')
# --- six tea towels
def tt(i,fn):im=Image.new('RGB',(600,800),(255,255,255));fn(ImageDraw.Draw(im));noise(im,4,i).save('tt%d.png'%i)
def t0(d):
    d.rectangle((0,0,600,800),fill=hx('#ffffff'))
    for x in(60,110,490,540):d.rectangle((x,0,x+22,800),fill=hx('#1467c8'))
def t1(d):
    d.rectangle((0,0,600,800),fill=hx('#ff5a8a'))
    for i in range(4):
        for j in range(5):d.ellipse((60+i*150-30+(75 if j%2 else 0),70+j*165-30,60+i*150+30+(75 if j%2 else 0),70+j*165+30),fill=(255,255,255))
def t2(d):
    d.rectangle((0,0,600,800),fill=hx('#1fb58a'))
    for j in range(0,800,160):d.rectangle((0,j,600,j+70),fill=hx('#fff3d0'))
def t3(d):
    d.rectangle((0,0,600,800),fill=hx('#ff7a1f'))
    for j in range(5):
        for i in range(4):x,y=75+i*150,80+j*160;d.polygon([(x,y-52),(x+48,y),(x,y+52),(x-48,y)],fill=hx('#ffe9a8'))
def t4(d):
    d.rectangle((0,0,600,800),fill=hx('#fff6e0'));d.rectangle((0,60,600,110),fill=hx('#e3202c'));d.rectangle((0,690,600,740),fill=hx('#e3202c'));mid(d,300,330,'HELLO',fit(AB,'HELLO',520,300),'#e3202c');mid(d,300,500,'DORIS',fit(AB,'DORIS',520,300),'#1b2f6e')
def t5(d):
    d.rectangle((0,0,600,800),fill=hx('#8a4ae0'))
    for j in range(4):
        for i in range(3):daisy(d,100+i*200,100+j*200,76,'#ffe14a','#ffffff',a0=i)
for i,f in enumerate((t0,t1,t2,t3,t4,t5)):tt(i,f)
# --- Gran's sign on the shed
im=Image.new('RGB',(1300,420),hx('#fff8e6'));d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,1283,403),30,outline=hx('#e3202c'),width=12);mid(d,650,212,'HELLO POPPY!',fit(PM,'HELLO POPPY!',1180,240),'#0b6f78');noise(im,4).save('sign.png')
# --- cup sleeve: POPPY  (wraps once round: text at the centre)
im=Image.new('RGB',(1600,560),hx('#fffaf0'));d=ImageDraw.Draw(im);d.rectangle((0,0,1600,90),fill=hx('#ff7a1f'));d.rectangle((0,470,1600,560),fill=hx('#ff7a1f'))
for cx in(400,1200):mid(d,cx,275,'Poppy',fit(PM,'Poppy',400,280),'#1a1a22')
noise(im,3).save('cup.png')
# --- crisps
im=Image.new('RGB',(900,1200),hx('#e8203a'));d=ImageDraw.Draw(im)
for i in range(24):
    a=2*math.pi*i/24;b=a+math.pi/24;d.polygon([(450,560),(450+1100*math.cos(a),560+1100*math.sin(a)),(450+1100*math.cos(b),560+1100*math.sin(b))],fill=hx('#ff4a4a'))
d.ellipse((70,300,830,820),fill=hx('#ffd21f'));d.ellipse((92,322,808,798),outline=(255,255,255),width=12);mid(d,450,490,'MEGA',fit(FR,'MEGA',520,220),'#b01028');mid(d,450,650,'CRUNCH',fit(FR,'CRUNCH',600,220),'#b01028');mid(d,450,980,'cheese & onion',fit(FR,'cheese & onion',620,110),'#ffffff');d.rectangle((0,0,900,50),fill=hx('#c0142c'));d.rectangle((0,1150,900,1200),fill=hx('#c0142c'));im.save('crisps.png')
# --- moquette: plum with marigold
n=512;im=Image.new('RGB',(n,n),hx('#5a1e5e'));d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):
        x,y=i*128+(64 if j%2 else 0)+32,j*128+64;d.ellipse((x-26,y-26,x+26,y+26),fill=hx('#ff9a1f'));d.ellipse((x-11,y-11,x+11,y+11),fill=hx('#5a1e5e'));d.rectangle((x+50,y-7,x+78,y+7),fill=hx('#1fb5a8'))
noise(im,12,2).save('moq.png')
# --- a notice over the window
im=Image.new('RGB',(1500,210),hx('#ffb41f'));d=ImageDraw.Draw(im);mid(d,750,105,'PLEASE DO NOT WAVE TOWELS',fit(IN,'PLEASE DO NOT WAVE TOWELS',1380,130),'#3a1140');im.save('notice.png')
im=Image.new('RGB',(1500,210),hx('#ffb41f'));d=ImageDraw.Draw(im);mid(d,750,105,'ENJOY THE VIEW!',fit(IN,'ENJOY THE VIEW!',1200,150),'#3a1140');im.save('notice.png')
# --- house plaster
im=Image.new('RGB',(900,900),hx('#ff9a3c'));noise(im,6,8).save('plas.png')
# --- the cat film on my phone
W,H=720,1540;im=Image.new('RGB',(W,H),hx('#12c4b4'));d=ImageDraw.Draw(im);d.rectangle((0,1000,W,H),fill=hx('#ff7ab0'))
d.ellipse((130,560,590,1180),fill=hx('#ff9a1f'));d.ellipse((150,330,570,720),fill=hx('#ffa93a'))
for s in(-1,1):d.polygon([(360+s*190,470),(360+s*178,250),(360+s*60,350)],fill=hx('#ffa93a'));d.ellipse((360+s*92-44,490-44,360+s*92+44,490+44),fill=(255,255,255));d.ellipse((360+s*92-26,494-26,360+s*92+26,494+26),fill=(20,16,20));[d.line((360+s*60,590+q*16,360+s*230,570+q*34),fill=(255,255,255),width=6) for q in(-1,0,1)]
d.polygon([(338,560),(382,560),(360,586)],fill=hx('#ff5a7a'))
d.rounded_rectangle((120,250,600,330),20,fill=hx('#1b2f6e')) if 0 else None
d.polygon([(250,330),(470,330),(360,110)],fill=hx('#e3202c'));d.ellipse((330,80,390,140),fill=(255,255,255))
f=FR(96);mid(d,360,1290,'CAT IN A HAT',fit(FR,'CAT IN A HAT',640,120),'#ffffff')
for k,(c,) in enumerate((('#ff2f55',),('#ffffff',),('#ffffff',))):d.ellipse((610,760+k*130,690,840+k*130),fill=hx(c))
im.save('cat.png')

# --- what her glasses reflect: the sky by day, my train at night
def lens(n,a,b,win):
    im=Image.new('RGB',(400,400));d=ImageDraw.Draw(im)
    for y in range(400):d.line((0,y,400,y),fill=tuple(int(p+(q-p)*y/400) for p,q in zip(hx(a),hx(b))))
    if win:
        for i in range(3):d.rounded_rectangle((38+i*116,190,38+i*116+92,262),10,fill=hx('#ffcf6a'))
    im=im.filter(ImageFilter.GaussianBlur(3));l=Image.new('L',(400,400),0);ImageDraw.Draw(l).polygon([(70,0),(150,0),(40,230),(0,230),(0,140)],fill=120);l=l.filter(ImageFilter.GaussianBlur(7));im.paste((255,255,255),(0,0),l);im.save(n)
lens('lens_d.png','#6fa8dc','#31507e',0);lens('lens_n.png','#4a3a8c','#1d1c4a',1)

im=Image.open('lens_n.png').convert('RGB');c=Image.open('cloud.png').convert('RGB').resize((330,231));im.paste(c,(35,110));im=im.filter(ImageFilter.GaussianBlur(2));im.save('lens_c.png')
