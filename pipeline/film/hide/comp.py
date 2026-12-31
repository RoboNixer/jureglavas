import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=45.0;CUT=[0,2.25,5.55,7.25,9.30,10.85,12.60,14.10,15.28,16.65,19.30,21.90,24.50,25.45,30.40,31.36,32.45,33.80,35.65,38.65]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(.04,1.30,["Can you see","my daughter?"],Y),(1.36,2.10,["She's hiding!"],Y),(2.36,4.10,["And she's been in there","since ten past two,"],Y),(4.10,5.55,["because I forgot","we were playing."],Y),
(5.62,6.96,["I always count","to a hundred."],Y),(7.28,9.10,["But at about forty,","the phone rings."],Y),
(9.36,10.60,["So she comes","prepared now."],Y),(10.90,12.40,["In October, she","brought a cushion."],Y),(12.72,13.95,["Then, sandwiches."],430),(14.18,16.42,["And by December,","she was having","her post delivered!"],Y),
(16.75,19.18,["Even the Greeks","played this, eighteen","hundred years ago."],Y),(19.46,20.32,["The difference is,"],Y),(20.36,21.70,["somebody","came looking."],Y),
(22.06,23.85,["Last Sunday,","she left me a clue."],Y),(24.61,25.20,["That got me."],Y),
(25.51,27.05,["So now, when it rings,"],Y),(27.05,28.20,["I text Memopai,","on WhatsApp:"],Y),(28.38,30.25,["in ten minutes,","remind me,","find Elsie!"],Y),
(30.58,31.10,["Ping!"],Y),(31.49,32.40,["Found you!"],1330),(32.36,33.55,["You should have","heard her scream."],Y),
(33.86,35.40,["And tonight, it's","our turn to hide!"],Y),(35.69,36.68,["She got to forty,"],Y),(36.70,38.25,["and then, her","cartoon came on."],Y),(38.79,40.70,["We've been in here","since ten past four."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[26.95,27.05,29.45,30.62]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'{FD}/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'{FD}/{a:04d}.jpg'):a-=1
        while b<1200 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1200 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if any(a_<=k/FPS<b_ for a_,b_ in((26.95,31.36),(41.9,45))):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(58,8,32,int(215*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=96 if tx in('Found you!','Ping!') else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('we were playing.','the phone rings.','her post delivered!','came looking.','find Elsie!','Found you!','cartoon came on.') else '#fff',a=ease((t-t0)/.12))
_rs=np.random.default_rng(6);FLK=[(_rs.uniform(-60,1140,n),_rs.uniform(0,2000,n),_rs.uniform(.6,1.4,n),_rs.uniform(0,6,n),r_,v_,bl_,o_) for n,r_,v_,bl_,o_ in((90,3.0,130,1,.75),(45,5.5,230,2.2,.70),(12,15,420,8,.42))]
def snowfall(a,t,amt=1.0,zoom=0):
    for x,y,k,ph,r_,v_,bl_,o_ in FLK:
        l=np.zeros((H//2,W//2),'f4');Yp=(y+v_*k*t)%2000-40;Xp=x+26*np.sin(t*1.3+ph)+14*t
        for i in range(int(len(x)*amt)):cv2.circle(l,(int((Xp[i]%1200-60)*8),int(Yp[i]*8)),int(r_*k[i]*8),1.0,-1,cv2.LINE_AA,4)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl_*.6),(W,H))[...,None]*o_;a=a*(1-l)+np.array([248,246,255],'f4')*l
    return a
def bubble(im,k,x,y,a,right=True):
    p=1-(1-min(1,a/.20))**3;z=p*(1+.10*math.sin(min(1,a/.26)*math.pi));b=BUB[k]
    if z<.05:return
    q=b.resize((int(b.width*z),int(b.height*z)),Image.LANCZOS);im.paste(q,(int(x-q.width) if right else int(x),int(y+b.height-q.height)),q)
def big(im,s,x,y,a):   # a white number that jumps out with the call
    k=min(1,a/.07);z=int(270*(1+.25*math.exp(-a*9)*math.cos(a*30))*k)
    if z<20:return
    f=F(z,'ExtraBold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=235,anchor='mm',stroke_width=10,stroke_fill=235);l=l.filter(ImageFilter.GaussianBlur(16));im.paste((20,40,16),(0,0),l)
    d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill='#ffd45e',anchor='mm')
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    if 25.45<=t<26.95:s=3
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={13:.03,14:.03,4:.10,7:.10,11:.10,15:.10,9:.03,10:.03}.get(s,.07);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={13:(1.04,1.06,1.14),14:(1.04,1.08,1.14),2:(1.12,1.16,1.20),3:(1.12,1.16,1.20),16:(1.14,1.18,1.20),9:(1.16,1.18,1.18),10:(1.16,1.18,1.18),4:(1.08,1.10,1.18),8:(1.08,1.10,1.14),11:(1.10,1.14,1.32),12:(1.08,1.12,1.24),15:(1.12,1.10,1.10),17:(1.06,1.12,1.36),18:(1.08,1.14,1.38),19:(1.06,1.12,1.36)}.get(s,(1.14,1.14,1.22))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<41.0:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((10.90,12.58,'OCTOBER'),(12.62,14.08,'NOVEMBER'),(14.14,16.62,'DECEMBER'),(16.72,19.28,'GREECE, 1,800 YEARS AGO'),(33.86,35.62,"NEW YEAR'S EVE")):chip(m_,pp(a_,b_),300,yl)
    if 5.70<=t<7.9:
        k_=int((t-5.70)/.42);big(im,str(36+k_),W/2+190,560,(t-5.70)-k_*.42)
    if 25.45<=t<26.12:k_=int((t-25.45)/.335);big(im,str(38+k_),W/2+190,560,(t-25.45)-k_*.335)
    if 26.12<=t<26.9:big(im,'40',W/2+190,560,t-26.12)
    if 7.95<=t<8.9:big(im,'40',W/2+190,560,1)
    if t>=40.75:
        p=ease((t-42.95)/.30);p0_=ease((t-40.95)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([70,6,34])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((41.14,42.95,"So, who's still|behind your curtain?"),(43.30,99,'Just text Memopai.')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):pill(im,z,(1160 if '|' in q else 1150)+n_*92,f,ease((t-a_)/.15));shadowtext(im,z,(1160 if '|' in q else 1150)+n_*92,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#ffe3ec')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#5a0a2c');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
