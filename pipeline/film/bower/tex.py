from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');CV=T_('caveat.ttf');PM=T_('permanent-marker.ttf');HA=T_('homemade-apple.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c):d.text((x,y),s,font=f,fill=hx(c),anchor='mm')
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=3
    return f(s)
# ---- backdrop: an Australian valley without any blue in it: sky, far hills, gum trees, dry grass
def valley(name,sky,hills,tree,trunk,grass,seed=3,sun=None):
    W,H=2400,1200;yy=np.linspace(0,1,H);C=np.array([hx(c) for c in sky],'f4');a=np.stack([np.interp(yy,np.linspace(0,.62,len(C)),C[:,k]) for k in range(3)],-1)[:,None].repeat(W,1);r=np.random.default_rng(seed)
    if sun:
        y,x=np.mgrid[0:H,0:W];q=np.exp(-(((x-sun[0])/420)**2+((y-sun[1])/420)**2))[...,None];a=a*(1-q*.8)+np.array(hx(sun[2]),'f4')*q*.8
    im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
    for k,c in enumerate(hills):
        b=560+k*55;ph=r.uniform(0,9,4);pts=[(x,b+46*math.sin(x/310+ph[0])+22*math.sin(x/130+ph[1])+9*math.sin(x/47+ph[2])) for x in range(0,W+20,20)];d.polygon(pts+[(W,H),(0,H)],fill=hx(c))
    im=im.filter(ImageFilter.GaussianBlur(3));d=ImageDraw.Draw(im)
    for k in range(34):   # gum trees: a pale leaning trunk, clouds of leaves with gaps
        x=r.uniform(0,W);s=r.uniform(.5,1.15);b=770+120*s*r.uniform(.5,1);h=330*s;l=r.uniform(-.25,.25)*h
        for q in range(4):
            e=(x+l*r.uniform(.4,1.6)+r.uniform(-90,90)*s,b-h*r.uniform(.75,1.05));d.line([(x,b),(x+l*.3,b-h*.45),e],fill=hx(trunk),width=int(9*s),joint='curve')
            for _ in range(70):
                px,py=e[0]+r.normal()*56*s,e[1]+r.normal()*30*s;c=np.array(hx(tree[r.integers(0,len(tree))]))*r.uniform(.85,1.12);z=r.uniform(6,17)*s;d.ellipse((px-z*1.3,py-z*.8,px+z*1.3,py+z*.8),fill=tuple(int(min(255,v)) for v in c))
    g=np.asarray(im,'f4').copy();m=np.clip((np.arange(H)-800)/130,0,1)[:,None,None];gg=np.array(hx(grass),'f4')*(1+.10*cv2.resize(r.normal(size=(60,120)).astype('f4'),(W,H),interpolation=2)[...,None]);g=g*(1-m)+gg*m
    Image.fromarray(np.clip(g,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(5)).save(name)
valley('bd_day.png',('#ffd27a','#ffe7b4','#fff6e0'),('#d9c48a','#b9b06a','#9aa050'),('#8fa04a','#a8b45a','#748a3a','#c0bc6a'),'#f0dcc0','#c9b654',sun=(1500,180,'#fffbe8'))
valley('bd_dusk.png',('#6a2f6a','#d8567a','#ff9a5a','#ffd08a'),('#a8506a','#7d3c56','#5a3040'),('#4a3a34','#5a4438','#3c302e'),'#8a5a50','#4a3a2c',sun=(1200,640,'#ffe0a0'))
valley('bd_ngt.png',('#1c1230','#3a2048','#6a3a5a'),('#30203c','#281a30','#201626'),('#1c1620','#221a24','#181218'),'#3a2a34','#1c1816')
# ---- envelope, card
im=noise(Image.new('RGB',(900,640),hx('#1f6fe8')),4,2);d=ImageDraw.Draw(im);d.line([(0,0),(450,330),(900,0)],fill=hx('#1550b8'),width=7);im.save('env_b.png')
im=noise(Image.new('RGB',(900,640),hx('#1f6fe8')),4,3);d=ImageDraw.Draw(im);mid(d,450,250,'For my wife',HA(104),'#ffffff')
def heart(d,x,y,s,c):P=[(x+s*16*math.sin(t)**3/16,y-s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16) for t in np.linspace(0,2*math.pi,80)];d.polygon(P,fill=hx(c))
heart(d,450,440,70,'#ffffff');im.save('env_f.png')
def card(name,ring):
    im=noise(Image.new('RGB',(1000,1400),hx('#fff8ea')),3,4);d=ImageDraw.Draw(im);d.rectangle((40,40,960,1360),outline=hx('#1f6fe8'),width=12)
    mid(d,500,200,'2 January 2026',PM(104),'#1f4fc4')
    mid(d,500,440,'Happy',PF(190),'#16307a');mid(d,500,630,'Anniversary!',fit(PF,'Anniversary!',820,190),'#16307a')
    heart(d,500,830,86,'#1f6fe8');mid(d,500,1020,'Dinner in the garden,',HA(66),'#22356a');mid(d,500,1130,'tonight at seven?',HA(66),'#22356a');mid(d,500,1260,'Dave x',HA(84),'#22356a')
    if ring:d.ellipse((72,88,928,312),outline=hx('#f0301c'),width=18)
    im.save(name)
card('card.png',0);card('card2.png',1)
# ---- cloths
def stripes(n,a,b,w=64,k=2):
    im=np.zeros((512,512,3),'f4');im[:]=hx(a)
    for i in range(0,512,w*2):im[:,i:i+w]=hx(b)
    tw=((np.add.outer(np.arange(512),np.arange(512))//3)%2)*8-4;Image.fromarray(np.clip(im+tw[...,None]+np.random.default_rng(1).normal(size=(512,512,1))*4,0,255).astype('u1')).save(n)
stripes('canv_o.png','#fff4dc','#ff6a2a');stripes('rug.png','#ffd23a','#ffefc0',32)
im=noise(Image.new('RGB',(1024,1024),hx('#fffaf0')),3,5);d=ImageDraw.Draw(im)
for i in range(8):
    for j in range(8):
        x,y=64+128*i+(64 if j%2 else 0),64+128*j
        for k in range(5):a=k*2*math.pi/5;d.ellipse((x+17*math.cos(a)-13,y+17*math.sin(a)-13,x+17*math.cos(a)+13,y+17*math.sin(a)+13),fill=hx(('#ff8a5a','#ffb82a')[(i+j)%2]))
        d.ellipse((x-9,y-9,x+9,y+9),fill=hx('#fff2c0'))
im.save('sheet_.jpg');Image.open('sheet_.jpg').save('bedsheet.png')
im=np.zeros((512,512,3),'f4');im[:]=hx('#2a6fe0');im[:,0:16]=hx('#3f86f0');im[0:16]=hx('#3f86f0');im[:,256:272]=hx('#3f86f0');im[256:272]=hx('#3f86f0');Image.fromarray(im.astype('u1')).save('bluecloth.png')
