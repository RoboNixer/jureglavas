F_='/home/claude/jureglavas/pipeline/film/'
exec(open(F_+'feet/tex.py').read().split("HEART=[")[0])
exec(open(F_+'kevin/texlib.py').read().split("def noise(")[0].split('\n',2)[2].replace('rng=','rng_=')) if 0 else None
src=open(F_+'kevin/texlib.py').read();a=src.index("def arc(");b=src.index("d.ellipse((X-s,Y-s,X+s,Y+s),fill=c)")+len("d.ellipse((X-s,Y-s,X+s,Y+s),fill=c)");exec(src[a:b]+"\n        x+=w+gap\n")
for l in src.split('\n'):
    if l.startswith("G['K']"):exec(l)
C=lambda c:np.array(hx(c),'f4');rgb=lambda c:tuple(int(q) for q in hx(c))
def noise(w,h,cx,cy,s):return cv2.resize(np.random.default_rng(s).normal(size=(cy,cx)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def save(a,n):Image.fromarray(np.clip(a,0,255).astype('u1')).save(n)
def mix(a,b,k):k=np.clip(k,0,1)[...,None];return a*(1-k)+b*k
PMK=lambda s:ImageFont.truetype('permanent-marker.ttf',s)
def st(a,b,n=4,toe=None):return lambda r,c:(toe if toe and (r<9 or rib(r)) else (a if (r//n)%2 else b))
def dots(a,b,toe):return lambda r,c:toe if r<9 or rib(r) else (b if (r%7 in(0,1) and (c+(4 if (r//7)%2 else 0))%8 in(0,1)) else a)
# her odd socks, then the family's
sock('sa',st('#ffb300','#fff3d0',5,'#ff7a1a'));sock('sb',dots('#12a6b8','#ffffff','#ffe03a'))
sock('dad',st('#1f3f8f','#cfe0f5',5,'#1f3f8f'));sock('mum',st('#3f9a4a','#ffffff',3,'#e2362f'));sock('bro',dots('#7a3fc0','#ffd23c','#ffd23c'))
src=open(F_+'feet/tex.py').read();exec(src[src.index('def plaid('):src.index("plaid('me'")])
plaid('kid','#ffd9e4','#ff8fb0','#ffffff',8);plaid('dad','#33415f','#23304a','#c9d6ee',5);plaid('mum','#2f5fa8','#264f8f','#3b6fbd',6);plaid('bro','#ffcf4a','#ff9a3c','#ffffff',7)
# ---- herringbone oak
S=2560;pw=128;pl=640;im=np.zeros((S,S,3),'f4');hh=np.zeros((S,S),'f4');gr=np.asarray(Image.open('grain.png').convert('L').resize((2048,2048)),'f4')/255
r=np.random.default_rng(5);Y,X=np.mgrid[0:S,0:S].astype('f4')
U=(X+Y)/np.sqrt(2);V_=(X-Y)/np.sqrt(2)
# straight herringbone in a rotated frame: period 2*pl
n=pl//pw;P=S
gx=(X//pw).astype(int);gy=(Y//pw).astype(int);N2=2*n;k=(gx-gy)%N2;hor=k<n
idh=np.where(hor,(((gx-k)%20)*131+(gy%20)*7919),((gx%20)*104729+((gy-(N2-1-k))%20)*31))   # plank id
ux=np.where(hor,X-(gx-k)*pw,Y-(gy-(N2-1-k))*pw);vx=np.where(hor,Y%pw,X%pw)
idu,inv=np.unique(idh.reshape(-1),return_inverse=True);inv=inv.reshape(S,S);tone=r.uniform(.74,1.12,len(idu))[inv];ox=r.integers(0,1300,len(idu))[inv];oy=r.integers(0,1900,len(idu))[inv]
g=gr[(oy+vx.astype(int))%2048,(ox+ux.astype(int))%2048];base=C('#c98d4e')[None,None]*tone[...,None]*(.80+.26*cv2.GaussianBlur(g,(0,0),1.6))[...,None]
ed=np.minimum(np.minimum(vx,pw-1-vx),np.minimum(ux,n*pw-1-ux));e=np.clip(ed/3.0,0,1);base*=(.35+.65*e)[...,None];save(base,'floor.png');save(255*(.10*g+.90*np.clip(ed/5,0,1)),'floor_h.png')
# ---- clock dial from the feet film
src=open(F_+'feet/tex.py').read();i=src.index("FE=['lnum']");exec("from PIL import features as _f\n"+src[i:src.index("dial()\n",i)+7])
# ---- paper, arrows, signs
def paper(w,h,c,s=1,k=5):return C(c)[None,None]*(1+.03*noise(w,h,w//6,h//6,s)+.02*noise(w,h,9,9,s+1))[...,None]
def arrow(n,tx,c,ink,sd):   # a cut-out paper arrow that points up
    w,h=700,900;q=np.array([(350,20),(690,370),(572,360),(585,885),(112,872),(126,366),(12,380)],'f4');r=np.random.default_rng(sd);q+=r.normal(size=q.shape)*9;m=np.zeros((h,w),'u1');cv2.fillPoly(m,[q.astype(int)],255,cv2.LINE_AA)
    im=Image.fromarray(np.clip(paper(w,h,c,sd),0,255).astype('u1'));ls=tx.split('|');H=170 if len(ls)>1 else 170
    for i,t in enumerate(ls):kid(im,t,350,(330 if len(ls)>1 else 420)+i*205,H,rgb(ink),(20 if len(t)>4 else 26),1,sd+i,400)
    a=np.dstack([np.asarray(im),m]);Image.fromarray(a).save(n)
arrow('ar1.png','THIS|WAY','#ffd23c','#c2182b',3);arrow('ar2.png','KEEP|GOING','#ff8a5c','#1f3f8f',4);arrow('ar3.png','NEARLY|THERE','#7fd6e0','#c2182b',5)
def card(n,ls,w,h,c,ink,H,sw,sd=1,y0=None,tape=True):
    im=Image.fromarray(np.clip(paper(w,h,c,sd),0,255).astype('u1'));H_=H*1.32;y=(h-H_*len(ls)+.32*H)/2 if y0 is None else y0
    for i,t in enumerate(ls):kid(im,t,w/2,y+i*H_,H,rgb(ink) if isinstance(ink,str) else rgb(ink[i%len(ink)]),sw,1,sd+i,w*.84)
    im.save(n);return im
im=card('still.png',['STILL','IN HERE'],1000,640,'#d9a86c','#1a2c5e',200,34,8)
im=card('house.png',["ELSIE'S",'HOUSE'],1000,560,'#ffe9b8',['#d0202e','#12808e'],180,32,11)
card('post.png',['ELSIE'],700,300,'#fff3d8','#c2182b',170,30,14)
# letter: envelope with stamp
w,h=1200,760;a=paper(w,h,'#fff6e2',21);im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im);d.line([(0,0),(600,60),(1200,0)],fill=(226,214,190),width=5)
for t,y,s in(('Miss Elsie',210,170),('Behind the Curtain',395,138),('Living Room',545,138)):d.text((90,y-70),t,font=hw(s),fill=(24,40,110))
d.rectangle((985,60,1135,240),fill=(194,24,43));d.rectangle((1000,75,1120,225),fill=(240,196,60));d.ellipse((1025,100,1095,170),fill=(194,24,43));d.polygon([(1060,215),(1020,150),(1100,150)],fill=(194,24,43))
for i in range(5):d.arc((760+i*4,70+i*14,1040,130+i*14),200,340,fill=(60,60,70),width=4)
d.ellipse((830,70,970,210),outline=(60,60,70),width=5);d.text((852,112),'10 DEC',font=F(30),fill=(60,60,70));im.save('letter.png')
# doormat
w,h=1200,700;q=noise(w,h,600,350,31);a=C('#b98a4e')[None,None]*(1+.22*q)[...,None];im=Image.fromarray(np.clip(a,0,255).astype('u1'));l=Image.new('L',(w,h),0);d=ImageDraw.Draw(l);d.rounded_rectangle((45,45,w-45,h-45),30,outline=255,width=20);f=ImageFont.truetype('pf900.ttf',300);d.text((w/2,h/2-20),'HOME',font=f,fill=255,anchor='mm');m=np.asarray(l,'f4')/255*(.75+.3*noise(w,h,600,350,32));a=mix(a,C('#2c1a10'),m);save(a,'mat.png');save(128+60*q,'mat_h.png')
# ---- glow behind the curtain: warm lamp + the shadow of a little girl (x -.64...64 m, z 0..2.4 m; 520 px/m)
K=520;GW,GH=int(1.28*K),int(2.4*K)
def girl(kind,ph=0):
    im=Image.new('L',(GW*2,GH*2),0);d=ImageDraw.Draw(im);p=lambda x,z:((x+.64)*K*2,(2.4-z)*K*2)
    def el(x,z,rx,rz):a=p(x-rx,z+rz);b=p(x+rx,z-rz);d.ellipse((*a,*b),fill=255)
    def limb(P,R_):
        for i in range(len(P)-1):
            for j in range(21):u=j/20;r_=R_[i]*(1-u)+R_[i+1]*u;el(P[i][0]*(1-u)+P[i+1][0]*u,P[i][1]*(1-u)+P[i+1][1]*u,r_,r_)
    z=.10
    limb([(-.02,z+.02),(-.02,z+.30)],[.13,.085]);limb([(-.02,z+.30),(-.01,z+.40)],[.032,.030]);el(-.01,z+.50,.092,.108)      # sitting
    if kind=='torch':pass
    for s_ in(-1,1):limb([(-.01+s_*.075,z+.55),(-.01+s_*.135,z+.57+.01*s_*ph),(-.01+s_*.165,z+.46),(-.01+s_*.158,z+.37)],[.022,.036,.030,.010])
    limb([(-.10,z+.05),(-.24,z+.11),(-.10,z+.03)],[.062,.052,.050]);limb([(.08,z+.05),(.22,z+.11),(.08,z+.03)],[.062,.052,.050])
    if kind=='torch':
        limb([(.06,z+.27),(.15,z+.17),(.23,z+.27)],[.036,.030,.024]);limb([(.23,z+.27),(.25,z+.37)],[.020,.024]);limb([(.25,z+.36),(.255,z+.40)],[.036,.040]);limb([(-.09,z+.27),(-.17,z+.17),(-.10,z+.12)],[.036,.030,.024])
    if kind=='eat':
        for s_ in(-1,1):limb([(-.02+s_*.085,z+.27),(-.02+s_*.17,z+.20),(-.02+s_*.075,z+.385)],[.036,.030,.024])
        d.polygon([p(-.10,z+.40),p(.08,z+.40),p(-.01,z+.47)],fill=255)
    if kind=='read':
        for s_ in(-1,1):limb([(-.02+s_*.085,z+.27),(-.02+s_*.18,z+.15),(-.02+s_*.12,z+.20)],[.036,.030,.024])
        d.polygon([p(-.15,z+.31),p(.11,z+.31),p(.13,z+.14),p(-.17,z+.14)],fill=255)
    return np.asarray(im.resize((GW,GH),Image.LANCZOS),'f4')/255
zz,xx=np.mgrid[0:GH,0:GW].astype('f4');zz=2.4-zz/K;xx=xx/K-.64
for n,ph in(('torch',0),('eat',0),('read',0),('none',0)):
    cx,cz=(.25,.62) if n=='torch' else (.0,.70);g=np.exp(-(((xx-cx)/.40)**2+((zz-cz)/.50)**2))*1.0+.55*np.exp(-(((xx-cx)/.17)**2+((zz-cz)/.2)**2)*(n=='torch'))*(n=='torch')
    s_=cv2.GaussianBlur(girl(n),(0,0),3.2) if n!='none' else 0*g;g=g*(1-.93*s_);a=C('#ff3b2a')[None,None]*(1-np.clip(g,0,1))[...,None]*np.clip(g*2,0,1)[...,None]*.6+C('#ff9a4a')[None,None]*np.clip(g,0,1.3)[...,None]**1.6;save(a,f'gl_{n}.png')
# ---- her cartoon: a dancing carrot (ours), 4 frames
for k in range(4):
    w,h=640,520;im=Image.new('RGB',(w,h),['#34c6f0','#ff5fa8','#ffd21f','#7ee04a'][k]);d=ImageDraw.Draw(im);cx,cy=w/2,h/2+20
    for i in range(12):
        a0=i*math.pi/6+k*.26;d.polygon([(cx,cy),(cx+700*math.cos(a0),cy+700*math.sin(a0)),(cx+700*math.cos(a0+.26),cy+700*math.sin(a0+.26))],fill=['#1da7da','#e8408c','#ffb400','#5cc22c'][k])
    l=Image.new('RGBA',(w,h));e=ImageDraw.Draw(l)
    for s_ in(-1,0,1):e.polygon([(cx+s_*20-14,150),(cx+s_*62,34+18*abs(s_)),(cx+s_*20+14,150)],fill='#1f9a3a')
    e.polygon([(cx-88,150),(cx+88,150),(cx+30,430),(cx,470),(cx-30,430)],fill='#ff7a10');e.pieslice((cx-88,96,cx+88,220),180,360,fill='#ff7a10')
    for y_ in(330,380,420):e.line((cx-20,y_,cx+34,y_-6),fill='#d85a00',width=8)
    for s_ in(-1,1):e.ellipse((cx+s_*38-30,170,cx+s_*38+30,234),fill='#fff');e.ellipse((cx+s_*38-12+8*(k%2),190,cx+s_*38+14+8*(k%2),218),fill='#1a1a1a');e.line((cx+s_*70,280,cx+s_*170,200+110*((k+(s_>0))%2)),fill='#ff7a10',width=26)
    e.pieslice((cx-46,228,cx+46,310),0,180,fill='#8a1420');l=l.rotate([-10,8,10,-8][k],center=(cx,470));im.paste(l,(0,[0,-26,0,-26][k]),l);im.save(f'tv{k}.png')
# ---- Greece: sky, sea, far headland
w,h=1600,2000;y=np.linspace(0,1,h);xs=[0,.55,.700,.702,.80,1];cs=['#2f86e8','#8fcbf8','#d8eefb','#1f6fc0','#1c8ad0','#35b4dc'];a=np.stack([np.interp(y,xs,[C(c)[i] for c in cs]) for i in range(3)],-1)[:,None].repeat(w,1)
q=noise(w,h,40,420,41)+.7*noise(w,h,160,900,42);sea=(y>.701)[:,None];a=a*(1+.07*q*sea)[...,None];X_=np.arange(w);hl=.700-.030*np.clip(np.sin((X_-150)/330),0,1)**1.3-.014*np.clip(np.sin((X_-60)/90),0,1)*np.clip(np.sin((X_-150)/330),0,1);m=(y[:,None]>hl[None])&(y[:,None]<.7015);a=mix(a,C('#8fa3b8'),m*1.0)
cl=noise(w,h,9,34,43)+.6*noise(w,h,26,90,44);a=mix(a,C('#ffffff'),np.clip(cl-1.0,0,1)*.7*(y<.62)[:,None]);save(a,'sea.png')
v=noise(1024,1024,6,18,51)+.5*noise(1024,1024,18,60,52);a=C('#f4ecdc')[None,None]*(1+.02*noise(1024,1024,500,500,53))[...,None];a=mix(a,C('#b9a78c'),np.clip(.10-np.abs(v),0,1)*3.2);save(a,'marble.png')
# paper table with the score of the game
w,h=1000,1800;a=paper(w,h,'#fff4d6',61);im=Image.fromarray(np.clip(a,0,255).astype('u1'));kid(im,'MUM',245,130,130,rgb('#2f5fa8'),24,1,3,380);kid(im,'ELSIE',735,130,130,rgb('#d0202e'),24,1,5,400);d=ImageDraw.Draw(im);d.line((480,90,486,1700),fill=rgb('#1a2c5e'),width=16)
r=np.random.default_rng(2)
for i in range(3):
    for j in range(4):x=620+j*70+r.normal()*8;y_=420+i*330;d.line((x,y_,x+r.normal()*14,y_+210),fill=rgb('#d0202e'),width=22)
    d.line((580,420+i*330+170,890,420+i*330+30),fill=rgb('#d0202e'),width=22)
kid(im,'O',245,460,190,rgb('#2f5fa8'),28,1,7);im.save('score.png')

# tartan cloth for Walter's slippers
n=640;w=np.array(hx('#a3172c'),'f4')*np.ones((n,n,3),'f4')
def band(x0,wd,c,k):
    global w
    for ax in(0,1):
        m=np.zeros(n,'f4');m[x0:x0+wd]=k;m=m[:,None] if ax==0 else m[None,:];w=w*(1-m[...,None])+np.array(hx(c),'f4')*m[...,None]
for o in range(0,n,160):band(o+20,46,'#1b2f6e',.62);band(o+98,8,'#ffe9b8',.85);band(o+118,8,'#ffe9b8',.6)
tw=((np.add.outer(np.arange(n),np.arange(n))//3)%2)*10-5;Image.fromarray(np.clip(w+tw[...,None]+np.random.default_rng(1).normal(size=(n,n,1))*6,0,255).astype('u1')).save('tartan.png')
