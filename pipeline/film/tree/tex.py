exec(open('texlib.py').read());import random
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));Cf=lambda c:np.array(hx(c),'f4')
def save(a,n):Image.fromarray(np.clip(a,0,255).astype('u1')).save(n)
def nz_(w,h,cx,cy,s):return cv2.resize(np.random.default_rng(s).normal(size=(cy,cx)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
# --- herringbone oak, 2.4 m x 2.4 m tile
S=2400;R_=np.random.default_rng(3);g=cv2.imread('grain.png',0).astype('f4');g=(g-g.mean())/g.std();im=np.zeros((S,S,3),'f4')+Cf('#5a3a20');H=np.zeros((S,S),'f4');L,W=400,100
cols=['#d9a060','#cf9250','#e2ae70','#c58846','#dca566']
def plank(cx,cy,a,k):
    c=Cf(cols[k%5])*R_.uniform(.92,1.06);x0,y0=R_.integers(0,max(1,g.shape[1]-L)),R_.integers(0,max(1,g.shape[0]-W));t=g[y0:y0+W,x0:x0+L]
    if t.shape!=(W,L):t=cv2.resize(t,(L,W))
    p=c[None,None]*(1+.09*t[...,None]);p[:4]*=.45;p[-4:]*=.45;p[:,:4]*=.45;p[:,-4:]*=.45;h=np.ones((W,L),'f4');h[:5]=0;h[-5:]=0;h[:,:5]=0;h[:,-5:]=0
    if a:p=np.rot90(p);h=np.rot90(h)
    hh,ww=p.shape[:2]
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            X,Y=int(cx+ox),int(cy+oy);x1,y1=max(0,X),max(0,Y);x2,y2=min(S,X+ww),min(S,Y+hh)
            if x2>x1 and y2>y1:im[y1:y2,x1:x2]=p[y1-Y:y2-Y,x1-X:x2-X];H[y1:y2,x1:x2]=h[y1-Y:y2-Y,x1-X:x2-X]
k=0
for i in range(-8,40):
    for j in range(-8,12):
        x=i*W+j*0;y=i*W+j*2*L//1
        plank((i*W)%S if False else i*W+j*L*2-0,i*W,0,k);plank(i*W+j*L*2-0+L,i*W-L+W,1,k+2);k+=1
save(im,'floor.png');save(H*255,'floor_h.png')
# --- wallpaper: sky blue with tiny white stars and sprigs, 1.2 m tile
s=1500;a=np.zeros((s,s,3),'f4')+Cf('#5fb7ee');im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im)
for i in range(6):
    for j in range(6):
        x=(i+.5*(j%2))*250+60;y=j*250+80
        for ox in(0,-1500):
            X=x+ox;c='#d9f0ff'
            for t in range(6):an=t*math.pi/3;d.line((X,y,X+22*math.cos(an),y+22*math.sin(an)),fill=c,width=6);d.ellipse((X+22*math.cos(an)-5,y+22*math.sin(an)-5,X+22*math.cos(an)+5,y+22*math.sin(an)+5),fill=c)
            d.ellipse((X+121,y+121,X+129,y+129),fill='#a9dcfa')
a=np.asarray(im,'f4')*(1+.012*nz_(s,s,300,300,4))[...,None];save(a,'wallp.png')
# --- the street outside: four houses, any season. trees = how many of the neighbours' trees are lit
HC=['#f2c9b0','#e8776a','#f3dd9a','#9ec7b8'];RC=['#7b4a44','#5a4a5e','#80533c','#4c5668']
def street(fn,sky,ground,snow=0,night=0,trees=0,blossom=None,leaf='#5fa043',seed=1,sun=None):
    w,h=1500,2000;y=np.linspace(0,1,h)[:,None];P=[p for p,_ in sky];a=np.stack([np.interp(y,P,[hx(c)[i] for _,c in sky]) for i in range(3)],-1).repeat(w,1).astype('f4')[:, :, :].reshape(h,w,3)
    r=np.random.default_rng(seed)
    if not night:
        q=sum(nz_(w,h,5*2**k,9*2**k,seed+k)*.55**k for k in range(5));k_=np.clip((q-.55)*1.1,0,.9)[...,None];a=a*(1-k_)+255*k_
    im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im)
    if night:
        for _ in range(130):x,y_=r.integers(w),r.integers(int(h*.5));z=int(r.choice([1,2,2,3]));d.ellipse((x,y_,x+z,y_+z),fill='#dfe6ff')
    if sun:d.ellipse((1030,170,1230,370),fill=sun)
    dim=(lambda c,k=.30:tuple(int(v*k+q*(1-k)*.42) for v,q in zip(hx(c),(40,55,120)))) if night else (lambda c,k=1:hx(c))
    HW=500;base=1560;lit=[]
    for i,(x0,top) in enumerate(((-120,760),(330,640),(800,800),(1220,690))):
        x1=x0+(450 if i<3 else 420);d.rectangle((x0,top,x1,base),fill=dim(HC[i]));d.polygon([(x0-28,top+6),(x1+28,top+6),((x0+x1)//2,top-250)],fill=dim(RC[i]))
        if snow:d.polygon([(x0-34,top+4),((x0+x1)//2,top-262),(x1+34,top+4),(x1+4,top-6),((x0+x1)//2,top-200),(x0-4,top-6)],fill=(190,205,245) if night else (250,252,255))
        cx=(x0+x1)//2
        for wx in(cx-140,cx+40):   # upstairs
            c=(255,196,104) if night and (i+wx//90)%3 else ((34,42,86) if night else (150,190,215));d.rectangle((wx-8,top+70,wx+108,top+230),fill=(235,235,240) if not night else (120,130,175));d.rectangle((wx,top+78,wx+100,top+222),fill=c);d.line((wx+50,top+78,wx+50,top+222),fill=(235,235,240) if not night else (120,130,175),width=7);d.line((wx,top+150,wx+100,top+150),fill=(235,235,240) if not night else (120,130,175),width=7)
        X0,X1,Y0,Y1=cx-175,cx+75,base-400,base-110;d.rectangle((X0-14,Y0-14,X1+14,Y1+14),fill=(240,240,244) if not night else (150,158,200))   # the front room window
        on=i in trees if isinstance(trees,(set,tuple,list)) else False
        d.rectangle((X0,Y0,X1,Y1),fill=(255,206,120) if on else ((58,54,92) if night else (165,200,220)))
        if on:
            tx=(X0+X1)//2;d.polygon([(tx,Y0+14),(tx-92,Y1),(tx+92,Y1)],fill=(24,96,52));
            for _ in range(46):
                v=r.random();yy=Y0+36+v*(Y1-Y0-44);xx=tx+r.uniform(-1,1)*(86*v+6);c=[(255,90,80),(255,214,70),(120,220,255),(255,150,230),(255,255,220)][r.integers(5)];z=r.integers(5,9);d.ellipse((xx-z,yy-z,xx+z,yy+z),fill=c)
            d.regular_polygon((tx,Y0+16,24),5,fill=(255,235,120));lit.append((tx,(Y0+Y1)//2))
        d.line((tx if False else (X0+X1)//2+60,Y0,(X0+X1)//2+60,Y1),fill=(240,240,244) if not night else (150,158,200),width=6);d.line(((X0+X1)//2-66,Y0,(X0+X1)//2-66,Y1),fill=(240,240,244) if not night else (150,158,200),width=6)
        d.rectangle((cx+110,base-330,cx+200,base),fill=dim(['#2f6f9f','#f0c33c','#c8402f','#28705c'][i]))
        if snow:d.rectangle((X0-20,Y1+8,X1+20,Y1+30),fill=(200,212,250) if night else (252,253,255))
    d.rectangle((0,base,w,h),fill=dim(ground,.55 if snow else .35) if night else hx(ground))
    if not snow:d.rectangle((0,base+150,w,h),fill=dim('#8a8d96'))
    if snow:
        for _ in range(40):x,y_=r.integers(w),r.integers(base+10,h);d.ellipse((x-120,y_-12,x+120,y_+12),fill=(150,165,225) if night else (238,244,253))
    for tx in(270,1160):   # street trees
        d.line((tx,base+60,tx,base-330),fill=dim('#5a4336'),width=26)
        for a_ in(-.9,-.5,-.15,.2,.55,.95):d.line((tx,base-250,tx+int(230*math.sin(a_)),base-250-int(250*math.cos(a_))),fill=dim('#5a4336'),width=12)
        if blossom or leaf:
            for _ in range(420):q=r.normal(size=2);c=dim((blossom or leaf));f_=r.uniform(.85,1.15);d.ellipse((tx+q[0]*95-22,base-420+q[1]*85-22,tx+q[0]*95+22,base-420+q[1]*85+22),fill=tuple(min(255,int(v*f_)) for v in c))
        elif snow:
            for a_ in(-.9,-.5,-.15,.2,.55,.95):d.line((tx,base-258,tx+int(226*math.sin(a_)),base-258-int(250*math.cos(a_))),fill=(170,185,235) if night else (255,255,255),width=6)
    im=im.filter(ImageFilter.GaussianBlur(1.6));a=np.asarray(im,'f4')
    if lit or night:
        g_=np.zeros((h,w),'f4')
        for x,y_ in lit:cv2.circle(g_,(x,y_),190,1.,-1)
        g_=cv2.GaussianBlur(cv2.resize(g_,(w//4,h//4)),(0,0),42);g_=cv2.resize(g_,(w,h))[...,None];a=a+g_*np.array([150,95,40],'f4')
    if snow:
        for _ in range(420):cv2.circle(a,(int(r.integers(w)),int(r.integers(h))),int(r.choice([2,3,4,5])),(235,240,255),-1,cv2.LINE_AA)
    save(a,fn)
DS=[(0,'#3b8fe0'),(.5,'#9fd2f7'),(1,'#e6f5ff')];WS=[(0,'#8fb6de'),(.6,'#d5e6f5'),(1,'#f5f9fd')];NS=[(0,'#0a1238'),(.5,'#1c2c6e'),(1,'#45549c')]
street('w_jan.png',WS,'#f4f8fd',1,leaf=None);street('w_feb.png',[(0,'#b58fd8'),(.5,'#ffb3c4'),(1,'#ffe0d0')],'#9bb07c',leaf=None,seed=2)
street('w_apr.png',DS,'#7cc25a',blossom='#ffb7d5',seed=3);street('w_jul.png',[(0,'#1583ee'),(.6,'#6cc3ff'),(1,'#d8f2ff')],'#6fc048',leaf='#3f9a35',sun='#fff3b0',seed=4)
street('w_oct.png',[(0,'#23265e'),(.45,'#a34d86'),(.7,'#ff8a4a'),(1,'#ffc276')],'#8a8a4a',leaf='#e8741e',seed=5)
for i,t in enumerate(((),(1,),(1,0),(1,0,2),(1,0,2,3))):street(f'w_dec{i}.png',NS,'#aab8e8',1,1,t,leaf=None,seed=6)
# --- the child's signs
def sg(fn,w,h,f,seed=1,paint=None):
    im=card(w,h,seed)
    if paint:l,d=L_(w,h);[d.line((0,y,w,y+int(8*math.sin(y))),fill=255,width=26) for y in range(0,h,20)];im=crayon(im,l,paint,.35)
    f(im);im.save(fn)
sg('no.png',900,700,lambda im:kid(im,'NO!',450,130,440,'#e01826',84,1,3,760),2,'#fff6e0')
def sty(im):kid(im,'IT IS',600,60,190,'#17325e',46,1,5,700);kid(im,'STAYING',600,300,270,'#e01826',58,1,7,1080);kid(im,'UP!',600,610,250,'#e01826',58,1,9,600)
sg('stay.png',1200,920,sty,4,'#fff6e0')
def am(im):kid(im,'AUNTIE',500,70,220,'#7a2ab8',50,1,4,840);kid(im,'MAY',500,350,260,'#7a2ab8',56,1,6,700)
sg('may.png',1000,700,am,5,'#fff3b8')
def bx(im):kid(im,'XMAS',700,120,330,'#1c1a22',60,.4,4,1000);kid(im,'ATTIC',700,520,190,'#1c1a22',40,.4,8,760)
sg('xmas.png',1400,820,bx,6)
im=card(700,700,9);im.save('cardb.png')
# --- eggs and paper hearts
for i,(b,c1,c2) in enumerate((('#ff7db0','#fff4d8','#ffd23f'),('#49bff0','#ffffff','#ff8a3c'),('#ffd23f','#ff5d8f','#ffffff'),('#8fd05a','#ffffff','#8a4fd0'))):
    im=Image.new('RGB',(600,600),hx(b));d=ImageDraw.Draw(im);P=[(x,300+34*math.sin(x/600*2*math.pi*7)) for x in range(0,601,4)];d.line(P,fill=hx(c1),width=44)
    for x in range(0,600,75):d.ellipse((x+10,150,x+50,190),fill=hx(c2));d.ellipse((x+10,420,x+50,460),fill=hx(c2))
    im.save(f'egg{i}.png')
