import numpy as np,cv2,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
def F(s,w='Bold'):return ImageFont.truetype([p for p in glob.glob('/usr/share/fonts/**/Inter*',recursive=True) if w in p and 'Italic' not in p and 'Display' not in p][0],s)
C=lambda s:ImageFont.truetype('caveat.ttf',s)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],'f4')
# ---- wood grain
R=np.random.default_rng(3);n=R.normal(size=(1024,1024)).astype('f4');n=cv2.GaussianBlur(n,(0,0),sigmaX=60,sigmaY=1.4);n2=cv2.GaussianBlur(R.normal(size=(1024,1024)).astype('f4'),(0,0),sigmaX=18,sigmaY=.8);n=n/n.std()+.5*n2/n2.std();X,Y=np.meshgrid(np.arange(1024,dtype='f4'),np.arange(1024,dtype='f4'));n=cv2.remap(n,X,Y+14*np.sin(X/170)+7*np.sin(X/61+1),1,borderMode=2);n=(n-n.min())/(n.max()-n.min());Image.fromarray((120+n*135).astype('u1')).save('grain.png')
# ---- what the cat sees: the same street of roofs in every month, at six in the evening
W,H=1000,1500
def grad(cs):
    ys=np.linspace(0,1,H);k=np.linspace(0,1,len(cs));P=np.stack([np.interp(ys,k,[hx(c)[i] for c in cs]) for i in range(3)],1);return np.repeat(P[:,None],W,1).astype('f4')
def street(name,sky,far,near,win,lit,snow=0,trees=None,sun=None,stars=0,rain=0,fairy=0,seed=4,clouds=None):
    a=grad(sky);rn=np.random.default_rng(seed)
    if clouds:
        n=sum(cv2.resize(rn.normal(size=(6*2**k,3*2**k)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)/1.7**k for k in range(5));n=np.clip((n-.35)/2.2,0,1)[...,None]*np.clip(1.15-np.linspace(0,1.5,H),0,1)[:,None,None];a=a*(1-n*.8)+hx(clouds)*n*.8
    if sun:
        yy,xx=np.mgrid[0:H,0:W];d=np.hypot(xx-sun[0],yy-sun[1]);a+=np.exp(-(d/260)**1.2)[...,None]*hx(sun[2])*.9
    im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
    for _ in range(stars):x,y=rn.integers(0,W),int(rn.integers(0,900));r=rn.random()*2.2+.8;d.ellipse((x-r,y-r,x+r,y+r),fill='#fff4d8')
    rr=random.Random(seed)
    for row,(base,c,hh) in enumerate(((1010,far,150),(1190,near,210))):
        x=-80-60*row
        while x<W:
            w=rr.randint(170,260)+40*row;h=hh+rr.randint(-40,50);cc=tuple(int(v*rr.uniform(.85,1.12)) for v in hx(c));cc=tuple(min(255,q) for q in cc);rf=tuple(int(q*.62) for q in cc);y=base-h;ro=85+18*row
            d.rectangle((x,y,x+w,H),fill=cc);P=[(x-14,y+4),(x+w/2,y-ro),(x+w+14,y+4)];d.polygon(P,fill=rf)
            cx=x+w*.72;d.rectangle((cx,y-ro+6,cx+30,y-10),fill=rf);d.rectangle((cx-5,y-ro-2,cx+35,y-ro+12),fill=cc)
            if snow:d.line((P[0],P[1],P[2]),fill='#f2f6ff',width=22);d.rectangle((cx-7,y-ro-14,cx+37,y-ro+2),fill='#f6f9ff')
            if fairy:
                for k in range(15):
                    u=k/14;px=x+u*w;py=y+8+18*math.sin(u*math.pi*3)**2;cq=('#ffd36b','#ff5648','#58c8ff','#7dff8a')[k%4];d.ellipse((px-7,py-7,px+7,py+7),fill=cq)
            for i in range(2):
                for j in range(3):
                    wx=x+w*(.17+.40*i);wy=y+34+j*96;ww=w*.25;on=rr.random()<lit;d.rectangle((wx-5,wy-5,wx+ww+5,wy+63),fill=tuple(min(255,int(q*1.18)) for q in cc));d.rectangle((wx,wy,wx+ww,wy+58),fill=win if on else tuple(int(q*.45) for q in cc));d.line((wx+ww/2,wy,wx+ww/2,wy+58),fill=cc,width=4);d.line((wx,wy+29,wx+ww,wy+29),fill=cc,width=4)
            x+=w+rr.randint(6,30)
        if trees and row==0:
            for tx in(130,520,900):
                d.rectangle((tx-9,960,tx+9,1200),fill='#4a3424')
                for _ in range(420):
                    q=rn.normal(size=2)*[62,52];r=rn.integers(8,20);c2=trees[rn.integers(len(trees))];d.ellipse((tx+q[0]-r,925+q[1]-r,tx+q[0]+r,925+q[1]+r),fill=c2)
    im=im.filter(ImageFilter.GaussianBlur(6.5))
    a=np.asarray(im,'f4');g=cv2.GaussianBlur(np.clip(a-150,0,255),(0,0),22)*.7;a=np.clip(a+g*(1 if lit>.3 else .3),0,255)
    if rain:
        l=Image.new('L',(W,H));q=ImageDraw.Draw(l)
        for _ in range(900):x,y=rn.integers(0,W),rn.integers(0,H);L=rn.integers(30,80);q.line((x,y,x-L*.18,y+L),fill=int(rn.integers(40,120)),width=2)
        a=a+np.asarray(l,'f4')[...,None]*.5
    Image.fromarray(np.clip(a,0,255).astype('u1')).save(name)
street('o_hook.jpg',['#2c3f92','#7a58b0','#f08a70','#ffc46a'],'#6a5a94','#4a3f7c','#ffd27a',.75,clouds='#ff9f8a')
street('o_jan.jpg',['#16235e','#2f4a96','#7088c8','#a5b4e0'],'#5868a4','#3a4888','#ffcf70',.8,snow=1,stars=40)
street('o_apr.jpg',['#5fb4f2','#9ad4fa','#d8eefc','#fff0dc'],'#e8b49a','#d98a72','#fff4c8',.1,trees=['#ffb8d2','#ff9cc0','#ffd6e4'],clouds='#ffffff')
street('o_aug.jpg',['#3f9cf0','#80c4ff','#ffe0a0','#ffc266'],'#e8a070','#cf7850','#fff0b8',.1,trees=['#5cab48','#79c254','#3f8c3c'],sun=(760,560,'#ffe29a'))
street('o_nov.jpg',['#1b2440','#34405f','#545d78','#6d7288'],'#434c66','#2e364e','#ffb850',.7,rain=1,trees=['#c8641e','#8f4420','#dd8a28'])
street('o_xmas.jpg',['#0c1440','#18265f','#2f3f86','#4a5aa2'],'#3a4680','#263268','#ffc860',.55,snow=1,stars=70,fairy=1)
street('o_nye.jpg',['#0a0f36','#141c52','#2a2f74','#4a4390'],'#343c78','#222a5e','#ffd070',.85,snow=1,stars=30,fairy=1)
# ---- London, golden haze: skyline cards, back to front
def sky(name):
    H_,W_=1400,2000;ys=np.linspace(0,1,H_);k=[0,.45,.75,1];cs=['#6fb0dc','#b5d3dc','#ffe2ae','#ffce86'];P=np.stack([np.interp(ys,k,[hx(c)[i] for c in cs]) for i in range(3)],1);a=np.repeat(P[:,None],W_,1).astype('f4');rn=np.random.default_rng(8)
    n=sum(cv2.resize(rn.normal(size=(5*2**q,2*2**q)).astype('f4'),(W_,H_),interpolation=cv2.INTER_CUBIC)/1.75**q for q in range(6));n=np.clip((n-.2)/2.1,0,1)[...,None]*np.clip(1.25-ys*1.25,0,1)[:,None,None];a=a*(1-n*.85)+hx('#fff6e6')*n*.85;Image.fromarray(np.clip(a,0,255).astype('u1')).save(name)
sky('lsky.jpg')
def skyline(name,c,seed,dome=False,s=1.0):   # alpha card
    W_,H_=2400,420;im=Image.new('RGBA',(W_*2,H_*2),(0,0,0,0));d=ImageDraw.Draw(im);rr=random.Random(seed);x=0;c=(*[int(v) for v in hx(c)],255)
    while x<W_*2:
        w=rr.randint(60,150);h=rr.randint(120,230)*s;d.rectangle((x,H_*2-h,x+w,H_*2),fill=c)
        q=rr.random()
        if q<.55:d.polygon([(x-4,H_*2-h),(x+w/2,H_*2-h-rr.randint(30,60)),(x+w+4,H_*2-h)],fill=c)
        if q<.35:d.rectangle((x+w*.7,H_*2-h-70,x+w*.7+18,H_*2-h),fill=c)
        if q>.88:d.rectangle((x+w*.3,H_*2-h-120,x+w*.7,H_*2-h),fill=c);d.polygon([(x+w*.25,H_*2-h-120),(x+w*.5,H_*2-h-300),(x+w*.75,H_*2-h-120)],fill=c)
        x+=w+rr.randint(-6,10)
    if dome:
        X=2750;B=H_*2;d.rectangle((X-210,B-330,X+210,B),fill=c);d.rectangle((X-120,B-440,X+120,B-330),fill=c);d.pieslice((X-125,B-600,X+125,B-330),180,360,fill=c);d.rectangle((X-22,B-665,X+22,B-590),fill=c);d.polygon([(X-14,B-665),(X,B-760),(X+14,B-665)],fill=c)
        for k in(-1,1):d.rectangle((X+k*175-34,B-450,X+k*175+34,B-330),fill=c);d.polygon([(X+k*175-30,B-450),(X+k*175,B-520),(X+k*175+30,B-450)],fill=c)
    im.resize((W_,H_),Image.LANCZOS).save(name)
skyline('sl1.png','#d8bd98',1,True);skyline('sl2.png','#b08c74',5,False,.8)
# ---- chronometer face
def dial(name,bg,ink,rom,h,m,red=None,sz=900,title=None):
    im=Image.new('RGB',(sz,sz),bg);d=ImageDraw.Draw(im);c=sz/2;ro=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'];pf=ImageFont.truetype(glob.glob('/usr/share/fonts/**/*Serif*Bold*',recursive=True)[0] if glob.glob('/usr/share/fonts/**/*Serif*Bold*',recursive=True) else glob.glob('/usr/share/fonts/**/Inter*',recursive=True)[0],int(sz*.10)) if rom else F(int(sz*.135),'ExtraBold')
    for i in range(60):
        a=math.radians(i*6);r0,r1=(c*.80,c*.90) if i%5==0 else (c*.855,c*.90);d.line((c+r0*math.sin(a),c-r0*math.cos(a),c+r1*math.sin(a),c-r1*math.cos(a)),fill=ink,width=int(sz*(.012 if i%5==0 else .005)))
    for i in range(12):
        a=math.radians(i*30);t=ro[i] if rom else str(i or 12);d.text((c+c*.64*math.sin(a),c-c*.64*math.cos(a)),t,font=pf,fill=ink,anchor='mm')
    if title:d.text((c,c*1.36),title,font=C(int(sz*.09)),fill=ink,anchor='mm')
    im.save(name)
dial('d_ship.png','#f8f1dc','#1d1a16',True,1,0);dial('d_red.png','#fffaf0','#2a1c3c',False,6,0)
# ---- handwriting: the bowl, the little sign, the trophy plate
def text(name,tx,w,h,sz,ink,bg=(0,0,0,0),font=None,rot=0):
    im=Image.new('RGBA',(w,h),bg);d=ImageDraw.Draw(im);f=font or C(sz);L=tx.split('\n')
    for i,q in enumerate(L):d.text((w/2,h/2+(i-(len(L)-1)/2)*sz*.86),q,font=f,fill=ink,anchor='mm',stroke_width=2 if not font else 0,stroke_fill=ink)
    im.rotate(rot,resample=Image.BICUBIC).save(name)
text('t_nelson.png','NELSON',900,260,230,'#ffffff',font=F(210,'ExtraBold'))
rn=np.random.default_rng(2);n=cv2.GaussianBlur(rn.normal(size=(420,900)).astype('f4'),(0,0),1.2)*14+cv2.GaussianBlur(rn.normal(size=(420,900)).astype('f4'),(0,0),30)*160;a=np.clip(hx('#d3a26a')+n[...,None],0,255).astype('u1');im=Image.fromarray(a).convert('RGBA');d=ImageDraw.Draw(im);d.text((450,130),"Nelson's",font=C(190),fill='#3a1030',anchor='mm',stroke_width=4,stroke_fill='#3a1030');d.text((450,285),'midnight',font=C(190),fill='#b3122a',anchor='mm',stroke_width=4,stroke_fill='#b3122a');im.save('t_sign.png')
text('t_troph.png','DARTS 1998\n3rd PLACE',900,420,150,'#3a2408',bg=(222,176,84,255),font=F(118,'ExtraBold'))
# telly picture: a kiss scene is too much, just a blue test pattern with snow
rn=np.random.default_rng(5);a=np.zeros((480,640,3),'f4');cs=['#f5f5f5','#ffe14a','#41d8e8','#43d05a','#d84ad0','#e8433a','#3a56e0']
for i,c in enumerate(cs):a[:360,int(i*640/7):int((i+1)*640/7)]=hx(c)
a[360:]=hx('#26284a');a+=rn.normal(size=(480,640,1))*18;Image.fromarray(np.clip(a,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(1.5)).save('t_tv.png')
# ---- tartan-free blanket: mustard herringbone
w=512;y,x=np.mgrid[0:w,0:w];z=((x//64)%2)*2-1;q=((y+z*x)%32)<16;a=np.where(q[...,None],hx('#f3b43c'),hx('#d8922a'))+rn.normal(size=(w,w,1))*8;Image.fromarray(np.clip(a,0,255).astype('u1')).save('t_blan.png')
# ---- the two of us, as a shadow (back of the sofa, heads, a bowl of popcorn)
def us(name,look=0,hand=0):
    S=3;W_,H_=1000,760;im=Image.new('L',(W_*S,H_*S),0);d=ImageDraw.Draw(im);e=lambda x,y,rx,ry,f=255:d.ellipse(((x-rx)*S,(y-ry)*S,(x+rx)*S,(y+ry)*S),fill=f);l=lambda p,w:([d.line([(x*S,y*S) for x,y in p],fill=255,width=w*S,joint='curve')]+[e(x,y,w/2,w/2) for x,y in p])
    d.rounded_rectangle((30*S,520*S,970*S,900*S),70*S,fill=255)
    # her: bun ; him: short hair, ears
    e(300,330,86,104);e(300-10,214,50,46);e(248,300,52,70);e(352,300,52,70);l([(300,420),(300,520)],74);d.pieslice((150*S,455*S,450*S,800*S),180,360,fill=255)
    e(690,300,90,112);e(596,312,18,30);e(784,312,18,30);l([(690,400),(690,500)],92);d.pieslice((510*S,430*S,870*S,820*S),180,360,fill=255);l([(668,200),(702,180)],16);l([(702,192),(730,190)],14)
    if hand:l([(560,560),(600,470),(655,392)],40);e(655,385,26,24)
    l([(450,560),(560,560)],70);d.polygon([(430*S,480*S),(590*S,480*S),(565*S,600*S),(455*S,600*S)],fill=255)
    for k in range(9):e(440+k*18,474-10*math.sin(k*1.9)-12*(k in(3,4,5)),15,13)
    im=im.filter(ImageFilter.GaussianBlur(9*S)).point(lambda v:max(0,min(255,(v-105)*5))).resize((W_,H_),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3.2));al=np.asarray(im,'f4');al*=np.clip((H_-np.arange(H_))/60,0,1)[:,None]
    o=np.zeros((H_,W_,4),'u1');o[...,:3]=(38,18,58);o[...,3]=(al*.62).astype('u1');Image.fromarray(o).save(name)
us('s_us0.png');us('s_us1.png',hand=1)
