from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf');PH=T_('patrick-hand.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));rr=np.random.default_rng(4)
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c,rot=0):d.text((x,y),s,font=f,fill=hx(c) if isinstance(c,str) else c,anchor='mm')
# white painted brick, tile .9 x .6 m
W,H=1200,800;im=Image.new('RGB',(W,H),hx('#d9d2c4'));d=ImageDraw.Draw(im);h=Image.new('L',(W,H),60);dh=ImageDraw.Draw(h)
for j in range(8):
    for i in range(-1,5):
        x=i*300+(150 if j%2 else 0);q=int(rr.integers(-9,5));c=tuple(np.clip(np.array(hx('#f6f0e4'))+q,0,255).astype(int));o=rr.integers(-2,3,4)
        for xx in(x,x-1200):d.rounded_rectangle((xx+6,j*100+6+o[0]*.5,xx+294,j*100+94+o[1]*.5),9,fill=tuple(int(v) for v in c));dh.rounded_rectangle((xx+6,j*100+6,xx+294,j*100+94),9,fill=int(200+q*3))
im=noise(im,4);im.save('brick.png');hh=np.asarray(h.filter(ImageFilter.GaussianBlur(3)),'f4')+cv2.GaussianBlur(rr.normal(size=(H,W)).astype('f4'),(0,0),3)*60;Image.fromarray(np.clip(hh,0,255).astype('u1')).save('brick_h.png')
# wallpaper of Greg's flat: pistachio with lemons. tile .5
N=800;im=Image.new('RGB',(N,N),hx('#a9cf8a'));d=ImageDraw.Draw(im)
for i in range(2):
    for j in range(2):
        x,y=200+400*i,200+400*j+(0 if i==0 else -200)
        for yy_ in(y,y+800,y-800):
            for s in(-1,1):d.polygon([(x,yy_-60),(x+s*70,yy_-130),(x+s*130,yy_-90),(x+s*60,yy_-50)],fill=hx('#4f8f4a'))
            d.ellipse((x-62,yy_-60,x+62,yy_+88),fill=hx('#ffd23a'));d.ellipse((x-18,yy_+70,x+18,yy_+108),fill=hx('#ffd23a'));d.ellipse((x-38,yy_-36,x-10,yy_+10),fill=hx('#fff0a0'))
noise(im,3).save('wp_old.png')
# wallpaper of my new flat: peach with white dots-flowers. tile .4
im=Image.new('RGB',(N,N),hx('#ffb38a'));d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):
        x,y=100+200*i,100+200*j+(0)
        if (i+j)%2:[d.ellipse((x+34*math.cos(a)-22,y+34*math.sin(a)-22,x+34*math.cos(a)+22,y+34*math.sin(a)+22),fill=hx('#fff4e6')) for a in np.arange(5)*2*math.pi/5];d.ellipse((x-20,y-20,x+20,y+20),fill=hx('#f0592f'))
        else:d.ellipse((x-10,y-10,x+10,y+10),fill=hx('#fff4e6'))
noise(im,3).save('wp_new.png')
# planks tile 1.2 x 1.2
W=H=1200;im=Image.new('RGB',(W,H),hx('#7a4a26'));d=ImageDraw.Draw(im);gr=np.asarray(Image.open('grain.png').convert('L').resize((1200,1200)),'f4')/255
a=np.zeros((H,W,3),'f4')
for i in range(8):
    x0=i*150;of=int(rr.integers(0,1200));c=np.array(hx('#cf9a5f'),'f4')*(.86+.22*rr.random());g=np.roll(gr,of,0)[:,x0:x0+150];a[:,x0:x0+150]=c*(.72+.42*g[...,None]);a[:,x0:x0+4]*=.45;yq=int(rr.integers(0,1200));a[yq:yq+4,x0:x0+150]*=.45
Image.fromarray(np.clip(a,0,255).astype('u1')).save('planks.png')
# tablecloths: navy with cream dots (old flat), tile .2 ; buttercup gingham (my flat), tile .16
im=Image.new('RGB',(600,600),hx('#1c3f9a'));d=ImageDraw.Draw(im)
for x,y in((150,150),(450,450)):
    d.ellipse((x-44,y-44,x+44,y+44),fill=hx('#fff3da'))
noise(im,5).save('dots.png')
g=np.zeros((400,400,3),'f4')+np.array(hx('#fff8e6'));q=np.array(hx('#ffbe2a'),'f4');m=(np.arange(400)//100)%2
A=(m[:,None]*.5+m[None,:]*.5);g=g*(1-A[...,None])+q*A[...,None];g*=(1+.035*((np.add.outer(np.arange(400),np.arange(400))//3)%2))[...,None];Image.fromarray(np.clip(g,0,255).astype('u1')).save('ging.png')
# tweed for Dad's coat and cap
w=np.zeros((512,512,3),'f4')+np.array(hx('#8a6a3c'));x=np.arange(512);hb=((np.abs((x[None,:]%64)-32)+x[:,None])//8)%2;w=w*(1-.34*hb[...,None]);w[:, (x%256)<10]=np.array(hx('#d8552e'));w[(x%256)<10,:]=w[(x%256)<10,:]*.4+np.array(hx('#d8552e'))*.6;w+=rr.normal(size=(512,512,1))*12;Image.fromarray(np.clip(w,0,255).astype('u1')).save('tweed.png')
# bell plate: three flats
im=Image.new('RGB',(900,1200),hx('#c8a050'));d=ImageDraw.Draw(im);ims=[]
def label(name,w,h,bg,dr,rag=0,seed=1):
    im=noise(Image.new('RGB',(w,h),hx(bg)),5,seed).convert('RGBA');dr(ImageDraw.Draw(im),im)
    if rag:
        r=np.random.default_rng(seed);a=np.asarray(im).copy()
        for s in(0,1):
            e=(np.cumsum(r.normal(size=h))*.8);e-=e.mean();e=np.clip(8+e+4*((np.arange(h)//7)%2),0,26).astype(int)
            for y in range(h):
                if s==0:a[y,:e[y],3]=0
                else:a[y,w-e[y]:,3]=0
        im=Image.fromarray(a)
    im.save(name)
label('b_sally.png',640,190,'#fff6e2',lambda d,i:(mid(d,320,92,'SALLY',IN(120),'#26344a'),d.line((60,110,580,80),fill=hx('#e0182d'),width=16),d.line((70,80,570,116),fill=hx('#e0182d'),width=14)))
label('b_greg.png',700,200,'#f3dc8e',lambda d,i:mid(d,350,98,'GREG',PM(160),'#1a1a22'),1,3)
label('b_up.png',640,190,'#fff6e2',lambda d,i:mid(d,320,92,'HILL',IN(110),'#26344a'));label('b_dn.png',640,190,'#fff6e2',lambda d,i:mid(d,320,92,'N. OWL',IN(110),'#26344a'))
label('n12.png',500,420,'#fff6e2',lambda d,i:0)
for k in('12','4'):
    im=Image.new('RGBA',(600,500),(0,0,0,0));mid(ImageDraw.Draw(im),300,240,k,AB(440),'#ffffff');im.save(f'num{k}.png')
im=Image.new('RGB',(1200,700),hx('#9a6a34'));d=ImageDraw.Draw(im);noise(im,26).save('m0.png');im=Image.open('m0.png');d=ImageDraw.Draw(im);d.rectangle((40,40,1160,660),outline=hx('#3a2412'),width=22);mid(d,600,350,'HOME',AB(330),'#3a2412');a=np.asarray(im,'f4');Image.fromarray(np.clip(a+rr.normal(size=(700,1200,1))*22,0,255).astype('u1')).save('mat.png')
# notes, cards, aprons
def note(name,bg,lines,f,c,w=700,h=700,seed=2):
    im=noise(Image.new('RGB',(w,h),hx(bg)),4,seed);d=ImageDraw.Draw(im)
    for tx,y,s in lines:mid(d,w/2,y,tx,f(s),c)
    im.save(name)
note('fixed.png','#ffe14a',[('All fixed,',210,170),('son!',370,210),('x',560,130)],CV,'#1b2f8a')
def card(name,lines,w=900,h=480,c='#1b2f8a',bg='#fffaf0'):
    im=noise(Image.new('RGB',(w,h),hx(bg)),3,3);d=ImageDraw.Draw(im);d.rectangle((22,22,w-22,h-22),outline=hx('#e8a83a'),width=7)
    for tx,y,s,cc in lines:mid(d,w/2,y,tx,CV(s),cc or c)
    im.save(name);return im
card('c_me.png',[('Sally',225,290,None)]);card('c_sally.png',[('Sally',190,270,None),('(running late) x',372,118,'#c2304a')]);card('c_dad.png',[('Dad',225,300,None)]);card('c_greg.png',[('Greg',225,300,None)])
im=card('c_both.png',[],1300,520);d=ImageDraw.Draw(im);mid(d,350,260,'Sally',CV(300),'#1b2f8a');mid(d,970,260,'Greg',CV(300),'#1b2f8a')
def heart(d,x,y,s,c):P=[(x+s*16*math.sin(t)**3,y-s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,2*math.pi,60)];d.polygon(P,fill=hx(c))
heart(d,688,268,4.6,'#e0182d');im.save('c_both.png')
def apron(name,bg,l,c,c2):
    im=Image.new('RGB',(900,1100),hx(bg));d=ImageDraw.Draw(im)
    for x in range(0,900,90):d.rectangle((x,0,x+22,1100),fill=hx(c2))
    d.rounded_rectangle((110,90,790,470),40,fill=hx(bg));y=190 if len(l)==2 else 160
    for i,(tx,s) in enumerate(l):mid(d,450,150+i*130,tx,AB(s),c)
    d.rounded_rectangle((230,620,670,930),30,outline=hx(c),width=9);noise(im,4).save(name)
apron('ap1.png','#fff3da',[('SUNDAY',120),('CHEF',170)],'#d8294a','#ffc4cf');apron('ap2.png','#fff3da',[('SUNDAY',118),('CHEF',130),("NO. 2",130)],'#d8294a','#ffc4cf')
# splash tiles, teal
im=Image.new('RGB',(800,800),hx('#e8f4ee'));d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):q=int(rr.integers(-16,14));c=tuple(int(v) for v in np.clip(np.array(hx('#ff8a5c'))+q,0,255));d.rounded_rectangle((i*200+6,j*200+6,i*200+194,j*200+194),14,fill=c)
im.save('spl.png')
# the street outside my new door: winter, pastel houses, soft
im=Image.new('RGB',(1000,1400));a=np.zeros((1400,1000,3),'f4');y=np.linspace(0,1,1400)[:,None];a[:]=(np.array(hx('#8fc4f4'))*(1-y)+np.array(hx('#fff0dc'))*y)[:,None,:];im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im)
for i,(c,x) in enumerate((('#f4b8a0',-60),('#9fd0c8',200),('#ffe09a',460),('#c9b4e8',720))):
    d.rectangle((x,520,x+255,1060),fill=hx(c));d.polygon([(x-14,524),(x+128,390),(x+270,524)],fill=hx('#f8fbff'))
    for u in(40,150):
        for v in(600,780):d.rectangle((x+u,v,x+u+66,v+100),fill=hx('#fff4d0'));d.rectangle((x+u+30,v,x+u+36,v+100),fill=hx('#ffffff'))
    d.rectangle((x+95,940,x+160,1060),fill=hx(('#c2304a','#2f6fb0','#1f7a5a','#e0662a')[i]))
d.rectangle((0,1050,1000,1400),fill=hx('#f4f8ff'));im.filter(ImageFilter.GaussianBlur(7)).save('street.png')
