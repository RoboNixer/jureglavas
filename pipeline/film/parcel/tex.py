from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf');PH=T_('patrick-hand.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));rr=np.random.default_rng(4)
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c):d.text((x,y),s,font=f,fill=hx(c) if isinstance(c,str) else c,anchor='mm')
# wallpaper: duck-egg with little airmail envelopes and swallows. tile .44
N=1000;im=Image.new('RGB',(N,N),hx('#a9dbe4'));d=ImageDraw.Draw(im)
def env(x,y,a):
    w,h=150,100;l=Image.new('RGBA',(240,240));e=ImageDraw.Draw(l);x0,y0=45,70;e.rounded_rectangle((x0,y0,x0+w,y0+h),8,fill=hx('#fffaf0'))
    for k in range(0,w,30):
        for yy in(y0,y0+h-10):e.polygon([(x0+k+4,yy+10),(x0+k+12,yy),(x0+k+22,yy),(x0+k+14,yy+10)],fill=hx('#e8402f') if (k//30)%2 else hx('#2f62c8'))
    e.line((x0+10,y0+14,x0+w/2,y0+h*.62,x0+w-10,y0+14),fill=hx('#9fb8c4'),width=5);l=l.rotate(a,resample=3)
    for ox in(0,N,-N):
        for oy in(0,N,-N):im.paste(l,(int(x-120+ox),int(y-120+oy)),l)
def swal(x,y,s):
    for ox in(0,N,-N):
        for oy in(0,N,-N):
            X,Y=x+ox,y+oy;c=hx('#2f6f9a');d.polygon([(X,Y),(X-s*70,Y-46),(X-s*20,Y-14),(X+s*30,Y-52),(X+s*16,Y),(X+s*44,Y+14),(X+s*12,Y+16),(X-s*34,Y+44),(X-s*16,Y+12)],fill=c)
env(250,250,14);env(750,750,-12);swal(750,250,1);swal(250,750,-1);noise(im,3).save('wall.png')
# certificate
W,H=1200,900;im=Image.new('RGB',(W,H),hx('#fff6df'));d=ImageDraw.Draw(im)
for k,(c,w) in enumerate((('#b8862e',16),('#d8b060',6))):d.rectangle((34+k*30,34+k*30,W-34-k*30,H-34-k*30),outline=hx(c),width=w)
mid(d,600,180,'WALTER PIKE',PF(104),'#1c2a5a');mid(d,600,285,'POSTMAN',IN(54,'ExtraBold'),'#b8862e');mid(d,600,440,'40 YEARS',PF(170),'#c81e2a');mid(d,600,610,'PARCELS LOST: 0',IN(92),'#1c2a5a')
d.ellipse((530,690,670,830),fill=hx('#c81e2a'));d.polygon([(560,800),(540,880),(585,850)],fill=hx('#a81822'));d.polygon([(640,800),(660,880),(615,850)],fill=hx('#a81822'));mid(d,600,758,'40',PF(78),'#fff0c8');noise(im,4).save('cert.png')
# notes of an old postman
def note(name,lines,bg,rule='#9fc4dc',seed=2,w=900,h=680):
    im=noise(Image.new('RGB',(w,h),hx(bg)),4,seed);d=ImageDraw.Draw(im)
    for y in range(120,h-40,112):d.line((30,y+52,w-30,y+52),fill=hx(rule),width=4)
    d.line((96,0,96,h),fill=hx('#f0a0a0'),width=4)
    for tx,y,s in lines:
        while CV(s).getlength(tx)>w-230:s-=3
        mid(d,w/2+36,y,tx,CV(s),'#14307e')
    im.save(name)
note('n1.png',[("I've got",130,190),('your parcel!',300,190),('No rush. Walter, No. 4',520,130)],'#fff9e6');note('n2.png',[('I knocked!',200,230),('Nobody in. W.',430,190)],'#ffe98a',seed=3);note('n3.png',[("It's no",200,230),('trouble! W.',430,210)],'#d4f0c0',seed=4);note('n4.png',[('It likes',210,240),('the radio.',450,220)],'#ffd0b8',seed=5);note('n5.png',[('It says',200,260),('hello!',450,270)],'#cfe2ff',seed=6)
# cardboard + the front of the parcel: two printed signs that look like eyes, a label like a mouth
def card(w,h,seed):
    r=np.random.default_rng(seed);a=np.zeros((h,w,3),'f4')+np.array(hx('#cf9a5e'),'f4');a*=(1+.030*np.sin(np.arange(w)*2*math.pi/15))[None,:,None];f=cv2.GaussianBlur(r.normal(size=(h,w)).astype('f4'),(0,0),6)*26+cv2.GaussianBlur(r.normal(size=(h,w)).astype('f4'),(0,0),1.2)*9;a+=f[...,None];return Image.fromarray(np.clip(a,0,255).astype('u1'))
card(1024,1024,1).save('card.png')
W,H=1020,1380;S=3000   # 3 px a mm: .34 x .46 m
im=card(W,H,2);d=ImageDraw.Draw(im);tp=hx('#e6cf9c')
d.rectangle((W/2-75,0,W/2+75,150),fill=tp)
for s in(-1,1):
    x,y,r=W/2+s*205,205,82;d.ellipse((x-r,y-r,x+r,y+r),fill=hx('#17130f'))
    if s<0:   # glass
        d.polygon([(x-32,y-44),(x+32,y-44),(x+20,y+4),(x-20,y+4)],fill=hx('#fff8ea'));d.rectangle((x-5,y,x+5,y+36),fill=hx('#fff8ea'));d.rectangle((x-22,y+34,x+22,y+44),fill=hx('#fff8ea'))
    else:   # umbrella
        d.pieslice((x-46,y-46,x+46,y+46),180,360,fill=hx('#fff8ea'));d.rectangle((x-4,y-4,x+4,y+34),fill=hx('#fff8ea'));d.arc((x-4,y+18,x+24,y+46),0,180,fill=hx('#fff8ea'),width=8)
d.rounded_rectangle((235,330,785,545),18,fill=hx('#fffdf6'));d.text((275,352),'EMMA REED',font=IN(66),fill=hx('#16181e'));d.text((275,446),'Flat 3',font=IN(60,'Bold'),fill=hx('#16181e'));R=np.random.default_rng(3);x=520
while x<745:w=int(R.integers(3,11));d.rectangle((x,452,x+w,522),fill=hx('#16181e'));x+=w+int(R.integers(4,10))
d.rounded_rectangle((702,350,768,414),6,fill=hx('#e8402f'));mid(d,735,382,'1st',IN(30),'#ffffff')
im.save('front.png')
# jumper stripes along v, knit
im=np.zeros((64,8,3),'u1')
for i in range(64):im[i,:]=hx('#1f4fd0') if (i//8)%2==0 else hx('#fff1d6')
Image.fromarray(im).save('st_j.png')
# planks, rug, cloth, canvas
W=H=1200;gr=np.asarray(Image.open('grain.png').convert('L').resize((1200,1200)),'f4')/255;a=np.zeros((H,W,3),'f4')
for i in range(8):x0=i*150;c=np.array(hx('#b8793f'),'f4')*(.86+.22*rr.random());g=np.roll(gr,int(rr.integers(0,1200)),0)[:,x0:x0+150];a[:,x0:x0+150]=c*(.72+.42*g[...,None]);a[:,x0:x0+4]*=.45;y=int(rr.integers(0,1200));a[y:y+4,x0:x0+150]*=.45
Image.fromarray(np.clip(a,0,255).astype('u1')).save('planks.png')
W,H=1400,1000;im=Image.new('RGB',(W,H),hx('#1f4a8a'));d=ImageDraw.Draw(im)
for k,(c,w) in enumerate((('#fff0d0',26),('#e8402f',50),('#ffc63a',16))):o=30+[0,40,110][k];d.rectangle((o,o,W-o,H-o),outline=hx(c),width=w)
for i in range(6):
    for j in range(4):x,y=270+i*172,260+j*160;d.polygon([(x,y-52),(x+52,y),(x,y+52),(x-52,y)],fill=hx(('#ffc63a','#fff0d0','#e8402f')[(i+j)%3]));d.polygon([(x,y-24),(x+24,y),(x,y+24),(x-24,y)],fill=hx('#1f4a8a'))
noise(im,12).save('rug.png')
im=Image.new('RGB',(600,600),hx('#fff6e4'));d=ImageDraw.Draw(im)
for i in range(3):
    for j in range(3):
        x,y=100+200*i,100+200*j
        for a in np.arange(5)*2*math.pi/5:d.ellipse((x+24*math.cos(a)-17,y+24*math.sin(a)-17,x+24*math.cos(a)+17,y+24*math.sin(a)+17),fill=hx('#f0665a' if (i+j)%2 else '#f5b83a'))
        d.ellipse((x-12,y-12,x+12,y+12),fill=hx('#fff6e4'));d.polygon([(x+44,y+44),(x+74,y+52),(x+60,y+70)],fill=hx('#7ab86a'))
noise(im,4).save('cloth.png')
im=Image.new('RGB',(560,1200),hx('#fff6e6'));d=ImageDraw.Draw(im)
for x in range(0,560,140):d.rectangle((x,0,x+70,1200),fill=hx('#ff5a4a'))
noise(im,7).save('canv_r.png')
# the seaside, painted soft
W,H=1600,1700;y=np.linspace(0,1,H)[:,None];a=np.zeros((H,W,3),'f4');sky=(np.array(hx('#3fa4ea'))*(1-np.clip(y/.62,0,1))+np.array(hx('#c8ecfa'))*np.clip(y/.62,0,1))[:,None,:];a[:]=sky
im=Image.fromarray(a.astype('u1'));l=Image.new('L',(W,H),0);d=ImageDraw.Draw(l)
for cx,cy,s in((330,560,1.2),(1180,420,1.5),(820,760,.8),(1450,860,.9),(120,880,.7)):
    for k in range(9):q=rr.uniform(-1,1);r=s*(70-34*abs(q))*rr.uniform(.8,1.15);d.ellipse((cx+q*190*s-r,cy-r*.9-10,cx+q*190*s+r,cy+r*.55),fill=235)
im.paste(hx('#ffffff'),(0,0),l.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im);hz=1060
for yy in range(hz,H):u=(yy-hz)/(H-hz);c=np.array(hx('#1f86c8'))*(1-u)+np.array(hx('#5ad0d8'))*u;d.line((0,yy,W,yy),fill=tuple(int(v) for v in c))
for k in range(420):u=rr.random()**1.6;yy=hz+8+u*(H-hz);w=10+90*u;x=rr.uniform(0,W);d.line((x,yy,x+w*rr.uniform(.5,1.4),yy),fill=hx('#d8f6fa'),width=int(2+5*u))
d.polygon([(1180,1046),(1262,1046),(1244,1066),(1196,1066)],fill=hx('#e8402f'));d.polygon([(1222,930),(1222,1040),(1290,1040)],fill=hx('#ffffff'));d.polygon([(1214,950),(1214,1040),(1164,1040)],fill=hx('#fff0c8'))
im.filter(ImageFilter.GaussianBlur(3)).save('sea.png')
# tag, numbers, snapshot of the seaside is made later
def tagc(name,lines,w=900,h=560):
    im=noise(Image.new('RGB',(w,h),hx('#fffaf0')),3,3);d=ImageDraw.Draw(im);d.rectangle((22,22,w-22,h-22),outline=hx('#e8402f'),width=9)
    for tx,y,s,c in lines:mid(d,w/2,y,tx,CV(s),c)
    im.save(name)
tagc('tag.png',[('For Walter!',150,200,'#c81e2a'),('Happy birthday.',310,140,'#14307e'),("Sorry I'm so late! x",440,124,'#14307e')])
for k in('3','4'):
    im=Image.new('RGBA',(600,500),(0,0,0,0));mid(ImageDraw.Draw(im),300,240,k,AB(440),'#fff3d0');im.save(f'num{k}.png')
im=Image.new('RGB',(600,600),hx('#e8402f'));d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):x,y=75+150*i,75+150*j;d.ellipse((x-34,y-34,x+34,y+34),fill=hx('#fffaf0'))
im.save('dots.png')
print('tex ok')
