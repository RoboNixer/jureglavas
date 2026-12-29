import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=39.6;CUT=[0,3.72,5.60,7.62,8.86,12.55,13.55,14.50,15.45,16.50,19.42,22.05,23.95,27.0,28.95,31.05,32.62,34.15]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
PH=[(.10,1.90,["My best friend","texted me in March."],1480),(2.24,3.62,["If she'd texted","a spacecraft,"],1480),(3.70,5.02,["sixteen billion","miles away,"],1480),(5.06,7.10,["she'd have had an","answer in two days."],1480),(7.72,8.62,["But she texted me."],1535),
(8.96,10.95,["I thought, I'll answer","that properly tonight."],1500),(11.04,11.86,["And I forgot."],1500),(12.12,13.20,["And the longer","you leave it,"],1500),(13.48,14.85,["the further away","it gets."],1500),
(16.55,19.05,["By December,","my answer was","out there with Voyager."],1480),(19.68,21.45,["And even Voyager","writes home."],1480),
(22.15,24.12,["So, no more trusting","myself with 'tonight'."],1500),(24.38,26.30,["I texted Memopai,","on WhatsApp:"],1500),(26.45,28.45,["at eight, remind me","to reply to Nina."],1500),
(29.05,31.02,["I wrote: sorry, I've","been really far away."],1500),(32.72,34.12,["She answered","in nine seconds."],1525),
(34.45,36.20,["Someone still waiting","for your reply?"],318),(36.53,38.60,["Let Memopai remind you,","on WhatsApp."],318)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2
SW=CUT[1:]+[25.95,29.50]   # cuts and changes on a phone screen: hold, never blend
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'fr/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'fr/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'fr/{a:04d}.jpg'):a-=1
        while b<960 and not os.path.exists(f'fr/{b:04d}.jpg'):b+=1
        if b>=960 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W].astype('f4');VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=78
            while F(sz).getlength(tx)>745:sz-=2
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
def zoomblur(a,k):   # streaks towards the middle of the frame, the centre stays sharp
    o=a.copy();n=9
    for i in range(1,n):o+=cv2.warpAffine(a,cv2.getRotationMatrix2D((540,930),0,1+k*i/n),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT)
    o/=n;R=np.clip((np.hypot(xx-540,yy-930)-330)/420,0,1)[...,None].astype('f4');return a*(1-R)+o*R
SPACE=(0,1,2,5,6,7,8,9,10,15)
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s==15:
        u=(t-CUT[15])/(CUT[16]-CUT[15]);im=Image.fromarray(np.clip(zoomblur(np.asarray(im,'f4'),.55*min(1,u*5)*max(.0,1-u)**.6),0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-165)*2.4).filter(ImageFilter.GaussianBlur(11)).resize((W,H));bl=.50 if s in(1,2,10) else .30 if s in SPACE else .30 if s in(13,14,16) else .16;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*(2.2 if s in SPACE else 2.8);a=a+g
    a=255*(np.clip(a,0,255)/255)**(1.30 if s in(3,4,11,12,17) else 1.18 if s in(13,14,16) else 1.12)
    if s not in SPACE:
        l=a.mean(2,keepdims=True);a=l+(a-l)*(np.array([.80,.95,1.0],'f4') if s in(13,14,16) else 1.10)
    if s==17:a=a*(1-.30*np.clip(1-(np.arange(H)-470)/170,0,1))[:,None,None]
    if s==9:a*=min(1,.15+(t-16.5)/.5)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<34.15:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff'):
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5))
        f=F(50,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text(((W-w)/2,y+11),tx,font=f,fill=((255,255,255) if bgc=='#e8364a' else (24,28,44))+(int(255*a_),));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.18)*min(1,max(0,(b-t)/.12));Y='#ffc83d'
    if s==0:chip('VOYAGER 1',pp(2.30,3.72),300,Y)
    if s==1:chip('DAY 1: ON ITS WAY',pp(3.85,5.60),300,Y)
    if s==2 and t>6.72:chip('DAY 2: ANSWERED',pp(6.72,7.62),300,Y)
    if s==3:chip('MARCH',pp(7.70,8.86))
    for q,(a_,b_,n) in {5:(12.55,13.55,'APRIL'),6:(13.55,14.5,'JUNE'),7:(14.5,15.45,'AUGUST'),8:(15.45,16.5,'OCTOBER')}.items():
        if s==q:chip(n,1 if t<b_ else 0,300)
    if s==9:chip('DECEMBER · STILL NO REPLY',pp(16.75,19.42),300,'#e8364a')
    if s==11:chip('19 DECEMBER, LUNCH',pp(22.15,23.95))
    if s==13:chip('20:00',pp(27.05,28.95))
    if s==16:chip('9 SECONDS LATER',pp(32.70,34.15),300,Y)
    if t>=34.15:
        p=ease((t-36.05)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1130)/190,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([10,16,44])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1252+(170-masc.height)//2));d.text((x+190,1270),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1426),tx,font=f,fill='#dfe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1506,(W+w)/2+44,1602),48,fill='#fff');d.text(((W-w)/2,1523),tx,font=f,fill='#14224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
