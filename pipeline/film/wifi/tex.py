from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c):d.text((x,y),s,font=f,fill=hx(c) if isinstance(c,str) else c,anchor='mm')
# hand-made glazed tiles, pine green: 8 x 8, colour + height (each one tilted a little)
n=8;p=128;N=n*p;r=np.random.default_rng(5);C=np.zeros((N,N,3),'f4');H=np.zeros((N,N),'f4');yy,xx=np.mgrid[0:p,0:p]/p-.5
for i in range(n):
    for j in range(n):
        b=np.array(hx('#12694f'),'f4')*(1+r.normal()*.16)+np.array([r.normal()*5,r.normal()*9,r.normal()*7]);e=np.minimum(.5-abs(xx),.5-abs(yy));g=np.clip((e-.022)/.03,0,1);t=xx*r.normal()*.30+yy*r.normal()*.30;w=cv2.GaussianBlur(r.normal(size=(p,p)).astype('f4'),(0,0),16)*3
        C[i*p:i*p+p,j*p:j*p+p]=(b*(1+.25*t+w)[...,None])*g[...,None]+np.array(hx('#d8cfae'),'f4')*(1-g[...,None]);H[i*p:i*p+p,j*p:j*p+p]=g*(.7+t*.6+w*.5)
Image.fromarray(np.clip(C,0,255).astype('u1')).save('tiles.png');Image.fromarray((np.clip(H,0,1)*255).astype('u1')).save('tiles_h.png')
# spaghetti drawing used on the poster, the banner and the drum
def spag(im,cx,cy,s,sd=3,bowl=True,col='#ffd24a',bc='#f6efe0'):
    d=ImageDraw.Draw(im);R=np.random.default_rng(sd)
    for k in range(46):
        a0=R.uniform(0,6.28);r0=R.uniform(.25,.95);pts=[(cx+s*(r0*math.cos(a0+u*2.6)*(1-.2*u)),cy-s*(.10+.36*math.sqrt(max(0,1-r0*r0))+.18*math.sin(a0*3+u*5)*.5)+s*.13*math.sin(a0+u*2.6)) for u in np.linspace(0,1,24)]
        d.line(pts,fill=hx('#b87410'),width=int(s*.075),joint='curve');d.line(pts,fill=hx(col),width=int(s*.05),joint='curve')
    d.ellipse((cx-s*.36,cy-s*.66,cx+s*.36,cy-s*.30),fill=hx('#d8261c'))
    for a in(-1,1):
        x0,y0,x1,y1=cx+a*s*.10,cy-s*.45,cx+a*s*.85,cy-s*1.45;d.line((x0,y0,x1,y1),fill=hx('#7a4416'),width=int(s*.085));d.line((x0,y0,x1,y1),fill=hx('#e6ab62'),width=int(s*.06));d.ellipse((x1-s*.06,y1-s*.06,x1+s*.06,y1+s*.06),fill=hx('#e6ab62'))
    if bowl:d.pieslice((cx-s*1.05,cy-s*.85,cx+s*1.05,cy+s*.85),0,180,fill=hx(bc));d.rectangle((cx-s*1.05,cy-s*.03,cx+s*1.05,cy+s*.05),fill=hx('#2a50d0'))
# poster
W,Hh=1000,1400;im=Image.new('RGB',(W,Hh),hx('#ff2f7e'));d=ImageDraw.Draw(im)
for k in range(24):
    a=k*math.pi/12;d.polygon([(500,800),(500+1500*math.cos(a),800+1500*math.sin(a)),(500+1500*math.cos(a+.131),800+1500*math.sin(a+.131))],fill=hx('#ff5a98'))
spag(im,500,900,290);mid(d,500,150,'COLD',FR(270),'#ffe14a');mid(d,500,350,'SPAGHETTI',FR(166),'#fffaf0');d.rectangle((0,1190,W,Hh),fill=hx('#1a1650'));mid(d,500,1262,'FRI 11 DEC, 7 PM',IN(96),'#ffe14a');mid(d,500,1350,'TOWN HALL',IN(64),'#ffffff');noise(im,4).save('poster.png')
# bass drum skin
im=Image.new('RGB',(1000,1000),hx('#f8f2e4'));d=ImageDraw.Draw(im);spag(im,500,560,235,5,bc='#16c2c8');mid(d,500,215,'COLD',FR(150),'#e0206a');mid(d,500,860,'SPAGHETTI',FR(128),'#e0206a');noise(im,3).save('skin.png')
# the paper on my chair
im=noise(Image.new('RGB',(1000,720),hx('#fffdf4')),3);d=ImageDraw.Draw(im);mid(d,500,340,'MUM',PM(310),'#14141a');d.polygon([(0,0),(150,0),(0,70)],fill=hx('#e8d9a0'));im.save('mum.png')
im=noise(Image.new('RGB',(1000,720),hx('#fffdf4')),3);d=ImageDraw.Draw(im);mid(d,500,300,'RESERVED',PM(170),'#14141a');im.save('resv.png')
# evening street in the kitchen window
W,Hh=900,1100;g=np.linspace(0,1,Hh)[:,None,None];a=(np.array(hx('#101a4a'),'f4')*(1-g)+np.array(hx('#5a6fc8'),'f4')*g)*np.ones((Hh,W,3),'f4');im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im);R=np.random.default_rng(8)
for _ in range(60):x,y=R.uniform(0,W),R.uniform(0,420);d.ellipse((x-2,y-2,x+2,y+2),fill=(240,240,255))
x=-40
while x<W:
    w=int(R.integers(190,260));h=int(R.integers(330,470));y=Hh-h;c=hx(['#2a2f66','#332a60','#22386a'][int(R.integers(0,3))]);d.rectangle((x,y,x+w,Hh),fill=c);d.polygon([(x-14,y),(x+w/2,y-120),(x+w+14,y)],fill=hx('#1a1c44'))
    for i in range(2):
        for j in range(2):
            if R.random()>.25:d.rectangle((x+34+i*(w/2-10),y+50+j*130,x+34+i*(w/2-10)+56,y+50+j*130+80),fill=hx(['#ffcf6a','#ffb347'][int(R.integers(0,2))]))
    x+=w
im.filter(ImageFilter.GaussianBlur(2)).save('street.png')
# stair runner
im=Image.new('RGB',(600,600),hx('#c42a3a'));d=ImageDraw.Draw(im)
for x in(40,90,500,550):d.rectangle((x,0,x+22,600),fill=hx('#ffd9a0'))
for k in range(6):d.polygon([(300,k*100+10),(350,k*100+50),(300,k*100+90),(250,k*100+50)],fill=hx('#ffd9a0'))
noise(im,9).save('runner.png')
# stripes wallpaper of the stairs
im=Image.new('RGB',(512,512),hx('#ffcf5a'));d=ImageDraw.Draw(im)
for k in range(4):d.rectangle((k*128,0,k*128+60,512),fill=hx('#ffe09a'))
noise(im,3).save('stripes.png')
# band poster in his room
im=Image.new('RGB',(700,980),hx('#16c2c8'));d=ImageDraw.Draw(im);mid(d,350,170,'LOUD',FR(230),'#1a1650');mid(d,350,380,'LOUDER',FR(170),'#1a1650');mid(d,350,620,'MUM',FR(250),'#ff2f7e');mid(d,350,820,"CAN'T HEAR",FR(112),'#1a1650');noise(im,4).save('loud.png')
# check for the oven gloves
n=512;a=np.ones((n,n,3),'f4')*np.array(hx('#fff4e0'),'f4')
for k in range(4):
    for ax in(0,1):s=[slice(None)]*2;s[ax]=slice(k*128,k*128+64);a[tuple(s)]=a[tuple(s)]*.0+a[tuple(s)]*np.array([.93,.52,.50])
noise(Image.fromarray(np.clip(a,0,255).astype('u1')),5).save('check.png')

im=Image.new('RGB',(1600,360),hx('#ffe14a'));d=ImageDraw.Draw(im);mid(d,800,170,'COLD SPAGHETTI',FR(178),'#e0206a');noise(im,4).save('ban.png')
