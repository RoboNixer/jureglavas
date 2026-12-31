import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=40.0;CUT=[0,2.85,4.40,8.45,9.80,11.40,13.02,15.55,17.18,18.85,22.60,23.50,28.35,30.75,32.15,33.80,35.95]
T_N1,T_N2,T_ME,T_REPLY,T_PING=4.56,6.90,24.02,26.62,29.86
wt=iw=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(.12,1.95,["For a whole year,","I thought my husband"],Y),(1.95,2.85,["was putting","our bins out."],Y),(3.2,4.25,["And he thought","it was me!"],Y),(4.42,5.40,["I even left him","a note:"],Y),(5.45,6.45,["thanks for the bins!"],Y),(6.68,7.32,["He wrote back:"],Y),(7.32,8.18,["no, thank YOU."],Y),(8.45,9.40,["I thought,","how sweet."],Y),
(9.82,11.25,["Then last Thursday,","it snowed."],Y),(11.51,12.62,["And there were","footprints."],Y),(13.05,13.42,["Not boots,"],Y),(13.42,14.02,["slippers."],Y),(14.16,15.35,["And a walking stick."],Y),(15.66,17.12,["They went next door,","to Walter."],Y),(17.23,18.25,["He's eighty-four."],Y),(18.92,19.62,["I counted back,"],1610),(19.62,22.0,["and he'd started","the week we brought","our baby home."],1610),
(22.62,23.28,["Our turn now."],Y),(23.62,24.80,["So I texted Memopai,"],1560),(24.80,26.35,["my reminder friend","in WhatsApp."],1560),(26.80,28.30,["Every Wednesday,","remind us both!"],1560),(28.62,29.10,["Wednesday,"],Y),(29.10,29.72,["seven o'clock:"],Y),(29.86,30.45,["ping!"],Y),(30.76,32.15,["And two bins go out,","ours and his."],Y),(32.18,32.95,["And Walter?"],Y),(33.90,34.85,["He thinks","it's the council."],1430),(35.12,36.70,["So, whose turn is it","at your house?"],1430),(37.11,38.35,["Just text Memopai."],1130)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[T_ME,T_REPLY,T_PING]+[.66,1.32,1.98]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def t_static(t):return t>99
def srcf(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'{FD}/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'{FD}/{a:04d}.jpg'):a-=1
        while b<1200 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1200 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if 24.0<=k/FPS<28.3 or 29.1<=k/FPS<30.7 or t_static(k/FPS):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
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
            sz=120 if tx in('ping!',) else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('ping!',) else '#fff',a=ease((t-t0)/.12))
FKR=np.random.default_rng(5);FK=[(FKR.uniform(-80,1160),FKR.uniform(0,1),FKR.uniform(0,6.28),int(FKR.choice([0,0,0,0,1,1,2]))) for _ in range(330)]
def flakes(a,t,amt,c=(255,255,255)):
    l=np.zeros((H,W),'f4')
    for x,p,ph,d_ in FK:
        v,r,g=((130,2.6,.75),(230,5,.8),(430,15,.35))[d_];y=((p*2100+t*v)%2100)-90;q=x+26*math.sin(t*1.1+ph)*(1+d_*.4)+10*t;q=(q+80)%1240-80;cv2.circle(l,(int(q*8),int(y*8)),int(r*8),g,-1,cv2.LINE_AA,3)
    l=(cv2.GaussianBlur(l,(0,0),1.3)*amt)[...,None];return a*(1-l)+np.array(c,'f4')*l
STM=cv2.GaussianBlur(cv2.resize(FKR.normal(size=(60,14)).astype('f4'),(140,1200),interpolation=2),(0,0),9)
def steam(a,t,x,y):   # curl of steam over a mug at (x,y)
    h,w=300,140;o=int(t*70)%800;m=np.clip(STM[o:o+h]*.9+.12,0,1);yy=np.linspace(0,1,h)[:,None];xx=np.linspace(-1,1,w)[None];m=m*np.clip(yy*(1-yy)*4,0,1)*np.exp(-((xx+.35*np.sin(yy*5+t*1.7))/.42)**2)*.5;y0,x0=int(y-h),int(x-w/2);a[y0:y0+h,x0:x0+w]=a[y0:y0+h,x0:x0+w]*(1-m[...,None])+250*m[...,None];return a
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4').copy()
    if s in(4,5,10):a=flakes(a,t,.95)
    elif s in(7,8):a=flakes(a,t,.75)
    elif s==9:a=flakes(a,t,.0)
    elif s==13:a=flakes(a,t,.55)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={11:.04,12:.05,13:.22,9:.16}.get(s,.09);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={11:(1.02,1.10,1.22),12:(1.0,1.10,1.22),9:(1.05,1.14,1.18),13:(.96,1.18,1.34),8:(1.0,1.16,1.40),10:(.98,1.14,1.30),4:(1.06,1.18,1.30),5:(1.30,1.20,1.36),6:(1.30,1.22,1.24),7:(1.20,1.18,1.36),14:(1.06,1.18,1.30),15:(1.04,1.14,1.26),16:(1.08,1.18,1.30)}.get(s,(1.08,1.18,1.26))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<36.98:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    if s==0:chip(('JANUARY','APRIL','JULY','OCTOBER')[min(3,int(t/.66))],1,300,yl)
    for a_,b_,m_ in((9.85,11.38,'LAST THURSDAY, 6:40'),(18.9,22.55,'JANUARY, 5:45 IN THE MORNING'),(30.8,32.1,'EVERY WEDNESDAY'),(32.2,33.75,"NEW YEAR'S EVE")):chip(m_,pp(a_,b_),300,yl,44 if len(m_)>22 else 50)
    if s==10:chip('BEN',pp(22.64,23.5),350,'#8fd0ff',44,368);chip('ME',pp(22.84,23.5),350,'#ffd23f',44,740)
    if s==12:chip("BEN'S PHONE",pp(29.0,30.75),300,'#9ff0cf',38,330);chip('MY PHONE',pp(28.4,30.75),300,'#b9c4ff',38,748)
    if t>=36.98:
        p=ease((t-36.98)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1120)/140,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([8,34,66])*m).astype('u1'))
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
