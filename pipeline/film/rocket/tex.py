# snail shell, kid's signs and weather chart, navy cloud wallpaper, desert, seal
import numpy as np,cv2,math
src=open('/home/claude/mm/pipeline/film/kevin/texlib.py').read();exec(src)
G['Q']=[arc(.48,.5,.46,.5,-90,270,20),[(.55,.7),(.95,1.05)]];WD['.']=.2;G['.']=[[(.1,.94),(.12,.97)]]
for c,s in {'1':[[(.1,.2),(.35,0),(.35,1)]],'6':[[(.62,.04),(.2,.35),(.06,.7)]+arc(.38,.72,.32,.28,180,-180,18)],'?':[arc(.35,.28,.34,.28,-170,70)+[(.36,.68)],[(.36,.94),(.37,.97)]]}.items():G[c]=s
WD.update({'1':.45,'6':.75,'?':.72})
def paper(w,h,c,seed=1,g=4):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+(noise(h,w,40)-.5)*12+(noise(h,w,7)-.5)*7;return Image.fromarray(np.clip(np.array(C(c),'f4')+n[...,None],0,255).astype('u1'))
def cray(im,fn,c,rough=.35):l,d=L_(*im.size);fn(l,d);return crayon(im,l,c,rough)
def sm_(im,k=1):return im
# ---------- shell: u along the spiral (0 = tip, 1 = mouth), v round the tube
W,H=4096,1024;u=np.linspace(0,1,W)[None].repeat(H,0).astype('f4');v=np.linspace(0,1,H)[:,None].repeat(W,1).astype('f4')
r=np.random.default_rng(4);nz=lambda cx,cy,s:cv2.resize(np.random.default_rng(s).normal(size=(cy,cx)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
base=np.array(C('#d99a45'),'f4')/255;dk=np.array(C('#5a2a10'),'f4')/255;lt=np.array(C('#ffe0a0'),'f4')/255
wv=v+.012*nz(160,3,1)
band=np.zeros_like(u)
for c,w in((.06,.035),(.19,.045),(.33,.05),(.47,.035),(.60,.03),(.92,.03)):band=np.maximum(band,np.clip(1.35-abs(wv-c)/w,0,1))
flame=np.clip(.55+.55*nz(420,5,2)+.25*nz(900,9,3),0,1);a=band*(.45+.55*flame)
im=base[None,None]*(1+.10*nz(300,6,5))[...,None];im=im*(1-a[...,None])+dk*a[...,None]
fleck=np.clip(nz(1100,60,6)*.9-.75,0,1)+.6*np.clip(nz(700,10,8)*.8-.7,0,1);im=im+(lt-im)*(fleck*.75)[...,None]
gl=(.5+.5*np.sin(u*2*np.pi*230+2.2*nz(200,4,9)))*.5+.5*(.5+.5*nz(1500,3,10));im*=(.80+.28*gl)[...,None]
im=im*(.62+.38*np.clip(u*3.2,0,1))[...,None]+np.array(C('#8a5a3a'),'f4')/255*(.30*(1-np.clip(u*3.2,0,1)))[...,None]
Image.fromarray((np.clip(im,0,1)[...,::1]*255).astype('u1')).save('shell.png')
h=(.5+.5*np.sin(u*2*np.pi*230+2.2*nz(200,4,9)))*.6+.25*nz(1500,3,10)+.15*nz(900,70,11);Image.fromarray((np.clip(h*.5+.25,0,1)*255).astype('u1')).save('shell_h.png')
# ---------- seal (epiphragm): dried papery slime
W=H=768;yy,xx=np.mgrid[0:H,0:W].astype('f4');rr=np.hypot(xx-W/2,yy-H/2)/(W/2)
n=lambda k,s:cv2.resize(np.random.default_rng(s).normal(size=(k,k)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
e=.90+.05*n(7,1)+.04*n(30,2)+.05*np.sin(rr*60+3*n(6,3))*.25;c=np.array(C('#efe6d6'),'f4');Image.fromarray(np.clip(c*e[...,None],0,255).astype('u1')).save('seal.png');Image.fromarray((np.clip(.5+.22*np.sin(rr*60+3*n(6,3))+.12*n(30,2)+.1*n(9,5),0,1)*255).astype('u1')).save('seal_h.png')
# ---------- wallpaper: navy with hand-painted clouds and stars, tile .64 x .64 m
W=1024;P=Image.new('RGB',(W,W),'#1b2a63');big=Image.new('L',(W,W),0)
def cloud(cx,cy,s,d):
    for ox in(-W,0,W):
        for oy in(-W,0,W):
            for x,y,q in((-.62,.10,.30),(-.25,-.08,.42),(.22,-.14,.46),(.62,.08,.32),(.0,.16,.40),(-.35,.18,.3),(.38,.18,.32)):d.ellipse((cx+ox+(x-q)*s,cy+oy+(y-q*.82)*s,cx+ox+(x+q)*s,cy+oy+(y+q*.82)*s),fill=255)
d=ImageDraw.Draw(big)
for x,y,s in((230,210,120),(760,420,150),(330,760,140),(840,880,95)):cloud(x,y,s,d)
P=crayon(P,big.filter(ImageFilter.GaussianBlur(3)),'#dfe8fb',.20);st=Image.new('L',(W,W),0);d=ImageDraw.Draw(st);R=np.random.default_rng(3)
for x,y in((530,150),(90,470),(560,640),(960,160),(660,800),(90,930),(480,380),(960,650),(200,560),(700,160)):
    s=R.uniform(13,22);d.polygon([(x+(s if k%2==0 else s*.42)*math.sin(k*math.pi/5+.2),y-(s if k%2==0 else s*.42)*math.cos(k*math.pi/5+.2)) for k in range(10)],fill=255)
P=crayon(P,st,'#ffc93d',.15);a=np.asarray(P,'f4');a=a*(.96+.05*(noise(W,W,60)-.5)[...,None]*2)+rng.normal(size=(W,W,1))*3;Image.fromarray(np.clip(a,0,255).astype('u1')).save('wall.png')
# ---------- tags and signs
def tag(fn,tx,c,seed):
    im=paper(900,420,'#e6c585',seed);l,d=L_(900,420);kid(im,tx,480,110,210,c,36,1,seed,720);m=Image.new('L',(900,420),0);dm=ImageDraw.Draw(m);dm.polygon([(90,0),(900,0),(900,420),(90,420),(0,300),(0,120)],fill=255);dm.ellipse((45,185,95,235),fill=0);im.putalpha(m);im.save(fn)
tag('tag_m.png','MUMMY','#0836a8',5);tag('tag_d.png','DADDY','#b80c04',6)
def heart(d,x,y,s):t=np.linspace(0,2*np.pi,50);d.polygon([(x+s*math.sin(a)**3,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in t],fill=255)
im=paper(900,420,'#fffaf0',7);kid(im,'ROCKET',450,110,200,'#d8152c',36,1,8,780);im.save('rocket.png')
im=paper(900,420,'#fffaf0',9);kid(im,'SHUT',450,90,240,'#1c1a22',42,1,12,700);im.save('shut.png')
W,H=1200,300;im=paper(W,H,'#ffffff',3);d=ImageDraw.Draw(im)
for i in range(16):
    for j in range(2):
        if (i+j)%2:d.rectangle((i*75,j*38,i*75+75,j*38+38),fill='#16161c');d.rectangle((i*75,H-76+j*38,i*75+75,H-38+j*38),fill='#16161c')
kid(im,'FINISH',600,95,115,'#d8152c',24,1,4,900);im.save('finish.png')
# ---------- rain chart: 3 rows of 7
W,H=1400,1500;im=paper(W,H,'#fff6e0',11,3);kid(im,'RAIN:',380,90,165,'#1c1a22',32,1,3,440);kid(im,'MUMMY',975,90,165,'#1c62d8',30,1,2,600)
bx=[];l,d=L_(W,H)
for r_ in range(3):
    for c_ in range(7):
        x=100+c_*172;y=480+r_*320;bx.append(((x+80)/W,1-(y+110)/H));jj=rng.normal(size=8)*6;pts=[(x+jj[0],y+jj[1]),(x+160+jj[2],y+jj[3]),(x+160+jj[4],y+225+jj[5]),(x+jj[6],y+225+jj[7])];wob(d,pts+[pts[0]],11)
im=crayon(im,l,'#3a3a46',.25)
for c_,q in enumerate(('M','T','W','T','F','S','S')):kid(im,q,180+c_*172,345,95,'#d8152c' if c_>4 else '#1c1a22',18,1,20+c_)
im.save('chart.png');json=__import__('json');json.dump(bx,open('chart.json','w'))
S=256
def sticker(fn,draw,c):
    l=Image.new('L',(S*2,S*2),0);draw(ImageDraw.Draw(l));l=l.resize((S,S),Image.LANCZOS);im=Image.new('RGBA',(S,S),C(c)+(0,));im.putalpha(l);im.save(fn)
def dropd(d):t=np.linspace(0,2*np.pi,80);d.polygon([(256+150*math.sin(a)*math.sin(a/2)**1.6,70+185*(1-math.cos(a))) for a in t],fill=255)
sticker('s_drop.png',dropd,'#1f7cf0')
im=Image.new('RGBA',(S,S),(0,0,0,0));q=Image.new('RGB',(S,S),'#fff6e0');kid(q,'?',128,40,170,'#d8152c',26,1,3);a=255-np.asarray(q.convert('L'),'f4');al=np.clip((a-25)*4,0,255).astype('u1');im=Image.new('RGBA',(S,S),C('#d8152c')+(0,));im.putalpha(Image.fromarray(al));im.save('s_q.png')
# ---------- Friday: snow
W,H=1100,1100;im=paper(W,H,'#fff6e0',13,3);kid(im,'FRIDAY',550,90,200,'#1c1a22',40,1,6,920);kid(im,'SNOW!',550,760,240,'#1c62d8',46,1,9,900);l,d=L_(W,H)
def flake(d,x,y,s,w):
    for k in range(6):
        a=k*math.pi/3+.1;ex,ey=x+s*math.cos(a),y+s*math.sin(a);wob(d,[(x,y),(ex,ey)],w)
        for b in(-.6,.6):wob(d,[(x+.62*s*math.cos(a),y+.62*s*math.sin(a)),(x+.62*s*math.cos(a)+.32*s*math.cos(a+b),y+.62*s*math.sin(a)+.32*s*math.sin(a+b))],w)
for x,y,s in((250,520,115),(560,500,150),(860,540,110)):flake(d,x,y,s,20)
im=crayon(im,l,'#3fa0f4',.25);im.save('friday.png')
# snowflake cut out of paper
l=Image.new('L',(512,512),0);d=ImageDraw.Draw(l);flake(d,256,256,215,34);d.ellipse((196,196,316,316),fill=255);d.ellipse((232,232,280,280),fill=0);im=Image.new('RGBA',(512,512),(255,255,255,0));im.putalpha(l);im.save('s_flake.png')
# ---------- sand (tiles)
W=1024;yy,xx=np.mgrid[0:W,0:W].astype('f4')*2*np.pi/W;h=.5+.5*np.sin(yy*16+2.2*np.sin(xx*2+.6*np.sin(yy*3))+1.1*np.sin(xx*5+yy*2+1)+.6*np.sin(xx*9-yy*4));h=h*.85+.15*rng.random((W,W));Image.fromarray((h*255).astype('u1')).save('sand_h.png')
print('tex ok')
