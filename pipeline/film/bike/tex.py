from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
PF=lambda s:ImageFont.truetype('pf900.ttf',s);PM=lambda s:ImageFont.truetype('permanent-marker.ttf',s)
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
# wallpaper: broad lemon stripes with a thin coral line and a small sprig (one tile = .36 m)
N=900;im=Image.new('RGB',(N,N),hx('#ffcf3a'));d=ImageDraw.Draw(im);d.rectangle((0,0,N//2,N),fill=hx('#fff0bd'))
for x in(N//2-26,N//2+26,24,N-28):d.rectangle((x-4,0,x+4,N),fill=hx('#f0784a'))
for k in range(2):
    cx,cy=N//4,225+450*k
    for s in(-1,1):
        for j in range(4):x=cx+s*(16+j*9);y=cy+70-j*36;d.ellipse((x-17,y-9,x+17,y+9),fill=hx('#4f9a62'))
    d.line((cx,cy+100,cx,cy-60),fill=hx('#4f9a62'),width=6);d.ellipse((cx-28,cy-98,cx+28,cy-42),fill=hx('#f0784a'));d.ellipse((cx-10,cy-80,cx+10,cy-60),fill=hx('#ffcf3a'))
noise(im,3).save('wallp.png')
# tweed: petrol blue check with orange
N=720;y,x=np.mgrid[0:N,0:N];hb=(((x+np.where((x//12)%2==0,y,-y))%12)<6);a=np.where(hb[...,None],np.array(hx('#1f6f86')),np.array(hx('#154f66'))).astype('f4')
for w0,c,al in((0,'#ff8a3a',.75),(360,'#ffe6b8',.55)):
    for ax in(x,y):m=((ax-w0)%720<12)&hb;a[m]=a[m]*(1-al)+np.array(hx(c))*al
noise(Image.fromarray(a.astype('u1')),9,3).save('tweed.png')
# denim
r=np.random.default_rng(5);a=np.array(hx('#3a5f9c'),'f4')+r.normal(size=(600,600,1))*12+(((x+y)[:600,:600]%8)<3)[...,None]*16;Image.fromarray(np.clip(a,0,255).astype('u1')).save('denim.png')
# duvet: white with coral dots and mint stripes
N=900;im=Image.new('RGB',(N,N),hx('#eafaf4'));d=ImageDraw.Draw(im)
for k in range(6):d.rectangle((k*150,0,k*150+62,N),fill=hx('#58c4ae'))
noise(im,3).save('duvet.png')
# rug
N=900;im=Image.new('RGB',(N,N),hx('#d8442f'));d=ImageDraw.Draw(im)
for k,c in enumerate(('#ffe2b0','#2f7f8a','#ffe2b0','#ff9a4a','#ffe2b0','#2f7f8a','#d8442f')):q=40+k*58;d.ellipse((q,q,N-q,N-q),fill=hx(c))
noise(im,14,4).save('rug.png')
# displays of the bike 640x440
def scr(name,l,bg='#071a2a',bar=None):
    im=Image.new('RGB',(640,440),hx(bg));d=ImageDraw.Draw(im)
    for t,y,s,c in l:
        f=IN(s);d.text((320,y),t,font=f,fill=hx(c),anchor='mm')
    if bar:d.rounded_rectangle((60,bar,580,bar+14),7,fill=hx('#1d4a5a'));d.rounded_rectangle((60,bar,90,bar+14),7,fill=hx('#3dffb0'))
    im.save(name)
scr('s_new.png',[('HELLO!',150,120,'#3dffb0'),('Ready when you are',290,48,'#ffffff')])
scr('s_well.png',[('WELL DONE!',88,92,'#3dffb0'),('Last ride: 2 January',190,46,'#9fc4d4'),('See you',288,76,'#ffffff'),('tomorrow!',368,76,'#ffffff')])
for k in range(4):scr(f's_r{k}.png',[(('04:12','04:13','04:14','04:15')[k],150,170,'#3dffb0'),('2 JANUARY',300,60,'#ffffff')],bar=370)
for k in range(4):scr(f's_m{k}.png',[(('09:57','09:58','09:59','10:00')[k],150,170,'#3dffb0'),('MONDAY',300,64,'#ffffff')],bar=None)
# ---- the view from the window (1300 x 1250): sky, roofs, chimneys
def view(name,top,bot,roof,wall,lit,moon=None,snow=0,sun=None,seed=3,stars=0,tree=None):
    W,H=1300,1250;t=np.linspace(0,1,H)[:,None,None];a=(np.array(hx(top))*(1-t)+np.array(hx(bot))*t)*np.ones((H,W,1));im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im);r=np.random.default_rng(seed)
    for _ in range(stars):x,y_=r.uniform(0,W),r.uniform(0,750);q=r.uniform(1,3);d.ellipse((x-q,y_-q,x+q,y_+q),fill=(230,235,255))
    if moon:
        x,y_,q=moon;g=Image.new('L',(W,H),0);ImageDraw.Draw(g).ellipse((x-q*2.2,y_-q*2.2,x+q*2.2,y_+q*2.2),fill=120);g=g.filter(ImageFilter.GaussianBlur(60));im.paste((200,215,255),(0,0),g);d=ImageDraw.Draw(im);d.ellipse((x-q,y_-q,x+q,y_+q),fill=(250,248,232));d.ellipse((x-q*.3,y_-q*.5,x+q*.1,y_-q*.1),fill=(232,230,214))
    if sun:
        x,y_,q=sun;g=Image.new('L',(W,H),0);ImageDraw.Draw(g).ellipse((x-q*3,y_-q*3,x+q*3,y_+q*3),fill=170);g=g.filter(ImageFilter.GaussianBlur(110));im.paste((255,244,214),(0,0),g);d=ImageDraw.Draw(im)
    x=-60;k=0
    while x<W:
        w=int(r.uniform(260,360));h=int(r.uniform(860,960));d.polygon([(x-14,h),(x+w*.5,h-150),(x+w+14,h)],fill=hx(roof));d.rectangle((x,h,x+w,H),fill=tuple(int(c*(.92+.08*(k%2))) for c in hx(wall)));cx=x+w*.72;d.rectangle((cx,h-170,cx+44,h-60),fill=hx(wall))
        if snow:d.line([(x-14,h-4),(x+w*.5,h-154),(x+w+14,h-4)],fill=(250,252,255),width=26);d.rectangle((cx-6,h-184,cx+50,h-164),fill=(250,252,255))
        for j in range(2):wx=x+w*(.18+.42*j);d.rectangle((wx,h+60,wx+66,h+150),fill=hx(lit) if (k+j)%3!=1 or lit=='#cfe4f2' else tuple(int(c*.8) for c in hx(wall)))
        x+=w+10;k+=1
    if tree:
        for _ in range(900):a_=r.uniform(0,6.28);q=r.random()**.5;x=1120+170*q*math.cos(a_);y_=720+230*q*math.sin(a_);s=r.uniform(9,20);c=hx(tree[r.integers(len(tree))]);d.ellipse((x-s,y_-s*.7,x+s,y_+s*.7),fill=c)
    im=im.filter(ImageFilter.GaussianBlur(3.2));im.save(name);return im
view('w_night.png','#0e1c5c','#5f7fd6','#131c48','#1a2660','#ffd27a',moon=(330,330,105),stars=90)
view('w_jan.png','#8fc4f2','#f2f6ff','#7a8fb4','#c9a08c','#cfe4f2',snow=1,sun=(300,380,90))
view('w_mar.png','#7ab8f0','#e8f4ff','#a8553e','#e0b48c','#cfe4f2',sun=(300,300,90),tree=('#f7b8cc','#ffd6e2','#f29ab8'))
view('w_jun.png','#3f9cf0','#d4efff','#b8583a','#f0c89a','#cfe4f2',sun=(900,260,100),tree=('#4fa04a','#6fbf58','#3a8a40'))
oct_=view('w_oct.png','#7fb4e6','#f4e6d4','#a04f38','#d8a884','#cfe4f2',sun=(300,360,90),tree=('#f09a2a','#e0662a','#ffc04a'))
view('w_dawn.png','#3b4a9a','#ffb08a','#4a3a5c','#6a5070','#ffd88a',tree=('#8a5a4a','#a06a4a'))
view('w_sun.png','#5cb0f4','#eaf6ff','#b8583a','#f0c89a','#cfe4f2',sun=(350,300,110),tree=('#f09a2a','#ffc04a'))
# ---- the window cleaner outside: seen from inside, bust on a ladder, cap, squeegee; arm angle, foam wiped
def cleaner(name,arm,wipe,grin=0):
    W,H=1300,1250;im=oct_.copy().filter(ImageFilter.GaussianBlur(5));S=2;L=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(L);P=lambda *q:[(x*S,y*S) for x,y in q]
    ov,sh,sk,cp='#e8762a','#f6f0e2','#8a5a44','#1f4f9a'
    for x in(640,1010):d.rectangle((x*S,520*S,(x+26)*S,H*S),fill=hx('#b9bec8'))
    for y_ in range(620,1250,120):d.rectangle((640*S,y_*S,1036*S,(y_+20)*S),fill=hx('#a4aab6'))
    d.rounded_rectangle((690*S,640*S,985*S,1400*S),90*S,fill=hx(sh));d.rectangle((735*S,790*S,940*S,1300*S),fill=hx(ov))
    for x in(745,900):d.rectangle((x*S,650*S,(x+32)*S,800*S),fill=hx(ov))
    d.rectangle((800*S,560*S,876*S,670*S),fill=hx(sk));d.ellipse((752*S,400*S,924*S,610*S),fill=hx(sk))
    d.pieslice((742*S,366*S,934*S,560*S),180,360,fill=hx(cp));d.rounded_rectangle((720*S,452*S,956*S,480*S),14*S,fill=hx(cp))
    def limb(p,c,w):
        q=P(*p);d.line(q,fill=hx(c),width=w*S,joint='curve')
        for x,y_ in q:d.ellipse((x-w*S/2,y_-w*S/2,x+w*S/2,y_+w*S/2),fill=hx(c))
    # his left arm (picture right) holds the bucket rung
    limb([(960,700),(1035,830),(1010,930)],sh,70);limb([(1010,930),(1010,945)],sk,58)
    # waving arm, picture left
    a=math.radians(arm);ex,ey=615,760;hx_,hy=ex+190*math.sin(a),ey-190*math.cos(a);limb([(715,700),(ex,ey)],sh,72);limb([(ex,ey),(hx_,hy)],sh,62);ux,uy=math.sin(a),-math.cos(a);cx,cy=hx_+ux*50,hy+uy*50;limb([(hx_,hy),(cx,cy)],sk,50)
    for k in range(-2,3):b=a+k*.24;limb([(cx,cy),(cx+62*math.sin(b),cy-62*math.cos(b))],sk,20)
    b=a-1.15;limb([(hx_+ux*18,hy+uy*18),(hx_+ux*18+56*math.sin(b),hy+uy*18-56*math.cos(b))],sk,20)
    L=L.resize((W,H),Image.LANCZOS);q=np.asarray(L,'f4').copy();q[...,:3]=q[...,:3]*.50+np.array([44,48,72])*.5;L=Image.fromarray(q.astype('u1')).filter(ImageFilter.GaussianBlur(7));im.paste(L,(0,0),L)
    # soap on the glass
    r=np.random.default_rng(8);f=np.zeros((H//2,W//2),'f4')
    for _ in range(1500):
        x,y_=r.uniform(0,W/2),r.uniform(0,H/2)
        if x>240 and x<545 and y_>105 and y_<560 or x>90 and y_>130 and x<330 and y_<420:continue
        q=r.uniform(4,22);cv2.circle(f,(int(x),int(y_)),int(q),float(r.uniform(.25,.75)),-1,cv2.LINE_AA);cv2.circle(f,(int(x-q*.3),int(y_-q*.3)),max(1,int(q*.25)),1.0,-1,cv2.LINE_AA)
    for k in range(5):x=int(r.uniform(20,620));cv2.line(f,(x,int(r.uniform(50,300))),(x+3,int(r.uniform(400,620))),.5,3,cv2.LINE_AA)
    f=cv2.resize(cv2.GaussianBlur(f,(0,0),1.5),(W,H))[...,None]*.85;A=np.asarray(im,'f4');A=A*(1-f)+np.array([248,252,255])*f;Image.fromarray(A.astype('u1')).save(name)
for k,a in enumerate((-28,-10,10,28)):cleaner(f'w_c{k}.png',a,0)
# the picture on the wall
im=Image.new('RGB',(600,800),hx('#fff6e4'));d=ImageDraw.Draw(im);d.ellipse((120,120,480,480),fill=hx('#f0784a'));d.rectangle((0,470,600,800),fill=hx('#2f7f8a'))
for k in range(5):d.line((60+k*20,540+k*52,540-k*20,540+k*52),fill=hx('#ffe2b0'),width=10)
noise(im,5).save('print.png')
# gift tag
im=Image.new('RGB',(500,260),hx('#fff6e4'));d=ImageDraw.Draw(im);d.text((250,90),'NEW YEAR,',font=PM(84),fill=hx('#d8242f'),anchor='mm');d.text((250,185),'NEW ME!',font=PM(96),fill=hx('#d8242f'),anchor='mm');noise(im,3).save('tag.png')
print('TEXOK')
