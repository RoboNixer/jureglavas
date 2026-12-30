import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=31.5;LEN=32.0;CUT=[0,1.75,3.15,4.62,5.92,7.52,9.22,10.75,13.30,14.62,15.60,17.35,21.05,22.75,23.60,25.35,27.10]

# the chat with Dad gets half a second more: film time -> story time (every time in this file is story time)
def wt(t):return t if t<9.22 else 9.22+(t-9.22)*1.53/2.03 if t<11.25 else t-.5
def iw(t):return t if t<9.22 else 9.22+(t-9.22)*2.03/1.53 if t<10.75 else t+.5
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(.15,.95,["My dad's jigsaw"],Y),(.95,2.32,["has been missing","one piece"],Y),(2.32,3.02,["since January."],Y),(3.30,4.45,["It's in my coat."],Y),
(4.67,5.80,["He's emptied","the hoover."],Y),(5.97,7.42,["He's taken","the sofa apart."],Y),(7.61,9.20,["He's even had","the dog X-rayed!"],Y),(9.30,10.42,["So I can't","tell him now."],Y),(10.86,12.85,["In October,","he made one himself."],Y),
(13.37,15.55,["I only ever find it","when I'm looking","for my keys,"],Y),(15.60,17.30,["back home,","forty miles away."],Y),(17.43,20.65,["So I texted Memopai","on WhatsApp,","right there on","the doormat."],Y),(21.12,22.70,["Thursday at eleven:","ping!"],Y),
(24.35,26.85,["And now it's finally","midnight","in Dad's village."],Y),(27.23,28.45,["Something","in your pocket","that isn't yours?"],1430),(28.80,30.6,["Text Memopai."],1140)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[9.90,17.62,18.95,21.95,24.12]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def t_static(t):return t>28.3
def srcf(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'{FD}/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'{FD}/{a:04d}.jpg'):a-=1
        while b<1200 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1200 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if 9.22<=wt(k/FPS)<10.75 or 17.35<=wt(k/FPS)<22.75 or t_static(wt(k/FPS)):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(8,30,58,int(215*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=120 if tx in('ping!','midnight') else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('ping!','midnight') else '#fff',a=ease((t-t0)/.12))
rr=np.random.default_rng(7);PF=[(rr.uniform(0,1.3),rr.normal()*.6,rr.uniform(.6,1.3),rr.uniform(0,6.28)) for _ in range(46)]
NZ=cv2.GaussianBlur(cv2.resize(rr.normal(size=(24,40)).astype('f4'),(1600,960),interpolation=2),(0,0),12)
def cold(im,t,s):
    m=np.zeros((480,270),'f4')
    if s==15:
        k0=min(1,max(0,(t-37.27)/.5));z=k0*k0*(3-2*k0);yn=(.52+.115*z)*480 if 0 else (.41+.14*z)*480
        for t0,dx,sz,ph in PF:
            a=t-37.27-t0*.7
            if a>0:
                y=yn-150*a**.75*sz;x=135+dx*(12+75*a)+6*math.sin(a*4+ph);r=9+44*a;yy_,xx_=np.ogrid[:480,:270];m+=.16*math.exp(-a*1.3)*np.exp(-((xx_-x)**2+(yy_-y)**2)/(2*r*r))
    elif s==14:
        g=np.roll(NZ,int(t*70),1)[:480,:270]+np.roll(NZ,-int(t*50),1)[300:780,400:670];yy_=np.linspace(0,1,480)[:,None];m=np.clip((g*.55+.75),0,2)*np.clip((yy_-.50)/.45,0,1)**1.3*.55
    m=cv2.resize(np.clip(m,0,.75),(W,H))[...,None];a=np.asarray(im,'f4');return Image.fromarray((a*(1-m)+np.array([232,244,255])*m).astype('u1'))
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={6:.04,11:.05,12:.05,14:.10,15:.12}.get(s,.09);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={6:(1.05,1.06,1.10),12:(1.05,1.06,1.10),11:(1.02,1.10,1.18),14:(1.12,1.14,1.10),15:(1.08,1.14,1.14),7:(1.02,1.12,1.14),5:(1.12,1.12,1.12),4:(1.06,1.16,1.22)}.get(s,(1.14,1.18,1.18))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<28.55:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((4.70,5.88,'FEBRUARY'),(6.0,7.48,'APRIL'),(7.58,9.18,'JUNE'),(10.85,13.25,'OCTOBER'),(13.36,14.60,'MARCH'),(14.66,15.58,'JULY'),(15.66,17.32,'HOME, 40 MILES AWAY'),(22.78,23.58,"ON THE WAY TO DAD'S")):chip(m_,pp(a_,b_),300,yl)
    if t>=28.55:
        p=ease((t-28.55)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1120)/140,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([8,34,66])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1262+(170-masc.height)//2));d.text((x+190,1280),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1444),tx,font=f,fill='#dcebff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1526,(W+w)/2+44,1622),48,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#08224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
