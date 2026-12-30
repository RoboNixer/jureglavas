import numpy as np,cv2,glob,math,random,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
AB=lambda s:ImageFont.truetype([p for p in fl if 'ExtraBold' in p and 'Italic' not in p and 'Display' not in p][0],s)
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
SE=lambda s:ImageFont.truetype(next(p for p in glob.glob('/usr/share/fonts/**/*erif*old*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*erif*.ttf',recursive=True) if 'ans' not in os.path.basename(p) and 'talic' not in p),s)
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.ones((h,w,3),'f4')*np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4');a+=r.normal(size=(h,w,1))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)[...,None]*g;return Image.fromarray(a.clip(0,255).astype('u1'))
def rich(im,p,k=1.25,g=1.2):
    x=np.asarray(im.convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*k,0,1)**g;o=Image.fromarray((x*255).astype('u1'))
    if im.mode=='RGBA':o.putalpha(im.getchannel('A'))
    o.save(p)
def hand(d,x,y,s,f,c,sw=3):d.text((x,y),s,font=f,fill=c,anchor='mm',stroke_width=sw,stroke_fill=c)
def fit(s,F,w,sz):
    while F(sz).getlength(s)>w:sz-=4
    return F(sz)
# ---- the dog's X-ray (1500 x 1100), Dad's dog Biscuit, side view, looking left
W,H=1500,1120;L=np.zeros((H,W),'f4')
def lay(fn,k,bl=0):
    global L
    im=Image.new('L',(W*2,H*2),0);fn(ImageDraw.Draw(im));a=np.asarray(im.resize((W,H),1),'f4')/255
    if bl:a=cv2.GaussianBlur(a,(0,0),bl)
    L=1-(1-L)*(1-a*k)
P=lambda pts:[(x*2,y*2) for x,y in pts]
def bez(p,n=60):
    p=np.array(p,'f4');out=[]
    for i in range(len(p)-1):
        a,b,c,d_=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
        for u in np.linspace(0,1,n//(len(p)-1)+2)[:-1]:out.append(tuple(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d_)*u*u+(3*b-a-3*c+d_)*u**3)))
    return out+[tuple(p[-1])]
body=bez([(150,330),(215,265),(330,235),(395,250),(470,330),(620,360),(860,345),(1080,350),(1180,400),(1200,520),(1130,640),(980,690),(800,730),(620,735),(500,690),(430,560),(395,450),(320,430),(215,420),(150,380),(150,330)],240)
lay(lambda d:d.polygon(P(body),fill=255),.30,9)
def limb(pts,w0,w1):
    q=bez(pts,60)
    def f(d):
        for i,(x,y) in enumerate(q):r=w0+(w1-w0)*i/len(q);d.ellipse((2*(x-r),2*(y-r),2*(x+r),2*(y+r)),fill=255)
    return f
for p in([(520,620),(520,780),(500,900),(495,1010)],[(600,640),(620,790),(600,910),(596,1010)],[(1090,520),(1120,700),(1060,830),(1090,1010)],[(1010,560),(1010,720),(960,840),(985,1010)]):lay(limb(p,62,26),.20,7)
lay(limb([(1180,400),(1290,340),(1370,230),(1390,130)],34,12),.20,6);lay(limb([(345,250),(400,330),(405,430)],40,26),.16,6)   # tail, ear
lay(lambda d:d.polygon(P(bez([(352,240),(420,262),(452,340),(440,430),(400,440),(378,370),(345,300),(352,240)],80)),fill=255),.30,4)   # floppy ear
def bone(a,b,r,k=.72,kn=1.7):
    a,b=np.array(a,'f4'),np.array(b,'f4');n=(b-a)/np.linalg.norm(b-a);m=np.array([-n[1],n[0]])
    def f(d):
        for i in range(41):u=i/40;c=a+(b-a)*u;q=r*(1+(kn-1)*(abs(2*u-1)**5));d.ellipse((2*(c[0]-q),2*(c[1]-q),2*(c[0]+q),2*(c[1]+q)),fill=255)
    lay(f,k,1.6)
sp=bez([(385,350),(450,385),(540,400),(700,395),(900,385),(1080,395),(1150,430)],200)
for i in range(6,len(sp)-1,7):   # spine
    x,y=sp[i];s=1-.25*abs(i/len(sp)-.5)
    lay(lambda d:(d.rounded_rectangle((2*(x-13*s),2*(y-17*s),2*(x+13*s),2*(y+17*s)),14,fill=255),d.polygon(P([(x-5,y-15),(x+9,y-15),(x+16,y-48*s)]),fill=255)),.55,1.6)
tl=bez([(1160,425),(1285,342),(1365,232),(1388,135)],90)
for i in range(3,len(tl),6):x,y=tl[i];r=13-9*i/len(tl);lay(lambda d:d.ellipse((2*(x-r),2*(y-r),2*(x+r),2*(y+r)),fill=255),.55,1.4)
for i in range(10):   # ribs
    x=520+i*36;q=bez([(x,405),(x+34,480),(x+26,590),(x-26,655+8*math.sin(i))],50);lay(lambda d:d.line(P(q),fill=255,width=17,joint='curve'),.42,1.8)
lay(lambda d:d.line(P(bez([(480,640),(620,690),(800,672)],40)),fill=255,width=20),.35,3)
# skull, jaw, teeth, eye socket
lay(lambda d:d.polygon(P(bez([(168,345),(230,300),(300,262),(372,268),(402,320),(385,372),(300,382),(220,372),(168,362),(168,345)],120)),fill=255),.58,2.5);lay(lambda d:d.line(P(bez([(185,398),(260,412),(340,404),(376,370)],40)),fill=255,width=30),.5,2.2)
for i in range(7):x=184+i*21;lay(lambda d:d.polygon(P([(x,368),(x+13,368),(x+6,388)]),fill=255),.6,1);lay(lambda d:d.polygon(P([(x+8,402),(x+20,402),(x+14,384)]),fill=255),.6,1)
eye=np.zeros((H,W),'f4');cv2.ellipse(eye,(300,318),(27,23),0,0,360,1,-1);L*=1-.6*cv2.GaussianBlur(eye,(0,0),3)
bone((500,420),(555,560),17);bone((540,430),(600,600),15);bone((555,575),(515,760),16);bone((600,615),(618,780),15);bone((515,775),(500,930),13);bone((618,795),(602,935),12)
bone((1105,440),(1030,600),20);bone((1130,450),(1120,640),20);bone((1030,615),(1000,790),15);bone((1120,655),(1070,820),15);bone((1000,800),(985,940),12);bone((1070,830),(1090,945),12);lay(lambda d:d.ellipse(P([(1060,395),(1170,480)]),fill=255),.4,5)
for x,y in((497,975),(600,980),(982,985),(1092,990)):
    for k in range(3):bone((x-6,y-20),(x-34+16*k,y+22),6,.6,1.3)
# what he has eaten: a rubber duck, a key, one sock. No jigsaw piece.
lay(lambda d:d.ellipse(P([(745,470),(1010,690)]),fill=255),.20,16)
def duck(d):
    d.ellipse(P([(790,560),(900,650)]),fill=255);d.ellipse(P([(788,500),(850,572)]),fill=255);d.polygon(P([(796,528),(764,542),(796,554)]),fill=255);d.polygon(P([(880,585),(922,560),(898,630)]),fill=255)
lay(duck,.93,1.5);m=np.zeros((H,W),'f4');cv2.circle(m,(812,528),6,1,-1);cv2.ellipse(m,(852,604),(26,15),0,0,360,1,3);L*=1-.6*cv2.GaussianBlur(m,(0,0),1)
lay(lambda d:(d.ellipse(P([(925,520),(968,563)]),outline=255,width=20),d.line(P([(960,556),(1000,612)]),fill=255,width=18),d.line(P([(986,592),(1004,580)]),fill=255,width=14),d.line(P([(996,606),(1014,594)]),fill=255,width=14)),.97,1.2)
r=np.random.default_rng(2);L=np.clip(L*.95+.05,0,1);L=cv2.GaussianBlur(L,(0,0),1.2)+r.normal(size=(H,W))*.012+cv2.resize(r.normal(size=(20,26)).astype('f4'),(W,H),interpolation=2)*.012
c0,c1,c2=np.array([4,16,44.]),np.array([70,170,230.]),np.array([235,250,255.]);u=np.clip(L,0,1)[...,None];A=np.where(u<.55,c0+(c1-c0)*u/.55,c1+(c2-c1)*(u-.55)/.45)
im=Image.fromarray(A.clip(0,255).astype('u1'));d=ImageDraw.Draw(im);d.text((60,54),"BISCUIT",font=AB(92),fill='#ffffff');d.text((60,160),"14 JUNE",font=AB(52),fill='#a8e0ff');d.text((1440,54),"L",font=AB(92),fill='#fff',anchor='ra');im.save('xray.png')
def label(n,w,h,c,lines,ink='#1c2c5a',lc=None,rim=None,sz=300):
    im=paper(w,h,c,3,len(n));d=ImageDraw.Draw(im)
    if rim:d.rectangle((12,12,w-12,h-12),outline=rim,width=12)
    for i,s in enumerate(lines):hand(d,w/2,h*(i+.5)/len(lines)*.92+h*.04,s,fit(s,CV,w-90,min(sz,int(h/len(lines)*1.0))),(lc if lc and i==len(lines)-1 else ink),4)
    rich(im,n+'.png',1.2,1.15)
label('n_hoov',760,520,'#ffe24a',["Hoover:","NO."],lc='#c8101e');label('n_sofa',760,520,'#ffe24a',["Sofa:","NO."],lc='#c8101e');label('n_dog',760,520,'#ffe24a',["Dog:","NO."],lc='#c8101e')
label('n_box',1000,640,'#fff8e6',["I'm checking","your pockets!","x Dad"],lc='#c8101e',sz=250)
label('tag_b',360,360,'#e0b040',["Biscuit"],ink='#4a2a08')
# newspaper
im=paper(1500,2000,'#efe9dc',4,8);d=ImageDraw.Draw(im);R=random.Random(3)
def col_(x,y0,y1,w=300):
    y=y0
    while y<y1:
        e=x+w*(1 if R.random()<.86 else R.uniform(.3,.8));xx=x
        while xx<e-14:q=R.randrange(14,58);d.rectangle((xx,y,min(e,xx+q),y+9),fill='#6b675f');xx+=q+9
        y+=23
d.text((750,110),"The Weekly News",font=SE(150),fill='#20201e',anchor='mm');d.line((60,205,1440,205),fill='#20201e',width=6)
d.text((60,240),"PENSIONER SEEKS",font=SE(142),fill='#20201e');d.text((60,390),"SMALL BLUE PIECE",font=SE(142),fill='#20201e')
for i in range(4):col_(60+i*352,580,1010);col_(60+i*352,1180,1950)
d.text((60,1050),"\"It was right here,\" he says",font=SE(90),fill='#20201e');im.save('news.png')
# doormat: HOME
im=Image.new('L',(1400,900),0);d=ImageDraw.Draw(im);d.text((700,235),"HOME",font=AB(170),fill=255,anchor='mm');d.rounded_rectangle((44,44,1356,856),50,outline=255,width=20);n=cv2.resize(np.random.default_rng(1).random((300,466)).astype('f4'),(1400,900),interpolation=1);a=np.asarray(im,'f4')/255;a=np.clip(cv2.GaussianBlur(a,(0,0),3)*1.6-.50*n,0,1)
co=np.array([190,128,62.])*(.62+.55*n[...,None]);ink=np.array([24,20,22.]);Image.fromarray((co*(1-a[...,None])+ink*a[...,None]).clip(0,255).astype('u1')).save('mat.png')
# the box of the next jigsaw: nothing but sky
im=Image.new('RGB',(1500,1060));d=ImageDraw.Draw(im)
for y in range(1060):u=y/1060;d.line((0,y,1500,y),fill=tuple(int(a+(b-a)*u) for a,b in zip((0,108,232),(92,196,255))))
a=np.asarray(im,'f4');r=np.random.default_rng(5);c=cv2.resize(r.normal(size=(5,7)).astype('f4'),(1500,1060),interpolation=2);im=Image.fromarray((a+c[...,None]*3).clip(0,255).astype('u1'));d=ImageDraw.Draw(im)
d.text((750,260),"5,000",font=AB(330),fill='#ffffff',anchor='mm');d.text((750,510),"PIECES",font=AB(170),fill='#ffc000',anchor='mm');d.text((750,672),"Clear Blue Sky",font=SE(130),fill='#ffffff',anchor='mm');rich(im,'boxtop.png',1.1,1.1)
im=Image.new('RGB',(1500,200),'#0a62c4');d=ImageDraw.Draw(im);d.text((750,96),"CLEAR BLUE SKY   5,000 PIECES",font=AB(78),fill='#ffffff',anchor='mm');rich(im,'boxside.png')
# Dad's own piece, felt-tip on cardboard (square picture, the piece is cut out of it by its mesh)
im=paper(800,800,'#c9985c',9,7);d=ImageDraw.Draw(im);R=random.Random(9)
def wob(cx,cy,r,w,c,k=2):
    for q in range(k):
        o=R.uniform(0,6);pts=[(cx+(r+R.uniform(-3,3)+7*math.sin(2*a+o))*math.cos(a),cy+(r+7*math.sin(3*a+o))*math.sin(a)) for a in np.linspace(0,6.6,60)];d.line(pts,fill=c,width=w,joint='curve')
d.ellipse((205,205,595,595),fill='#f3ead6');wob(400,400,196,16,'#1b2f8a')
for h in range(1,13):a=h*math.pi/6;hand(d,400+150*math.sin(a)+R.uniform(-6,6),400-150*math.cos(a)+R.uniform(-6,6),str(h),CV(78),'#1b2f8a',3)
d.line((400,410,412,318),fill='#1b2f8a',width=20);d.line((400,410,386,286),fill='#c8202c',width=13);d.ellipse((384,394,416,426),fill='#1b2f8a');im.save('own.png')
im=Image.new('RGBA',(900,460),(0,0,0,0));d=ImageDraw.Draw(im);d.text((450,215),"DAD",font=AB(330),fill='#ffffff',anchor='mm');im.save('dadm.png')
im=paper(700,300,'#f4f1e6',3,3);d=ImageDraw.Draw(im);d.text((350,90),"BUS",font=AB(110),fill='#1f4fae',anchor='mm');d.text((350,215),"DAD'S -> HOME",font=AB(64),fill='#20202a',anchor='mm');im.save('ticket.png')
