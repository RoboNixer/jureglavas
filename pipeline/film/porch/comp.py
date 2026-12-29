import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=38.0;OFF=28.70;CUT=[0,3.95,6.72,10.95,12.40,14.85,16.15,19.10,21.30,23.62,25.30,26.95,29.40,31.10,33.45]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
PH=[(.10,1.72,["There's a light bulb","in California"],1440),(1.79,3.66,["that's been on","since 1901."],1440),(4.27,6.50,["My dad's porch light","is after that record."],1440),
(6.81,8.88,["Every Sunday,","after dinner at his,"],1480),(9.0,10.95,["he says: text me","when you're home."],1520),(11.24,11.60,["And every Sunday..."],1480),(11.82,12.36,["I forget."],1480),
(12.49,13.30,["He won't ring."],1500),(13.49,14.72,["He doesn't want","to fuss."],1500),(14.91,16.15,["He just leaves","the light on..."],1400),(16.19,17.02,["and sits up."],1500),(17.19,17.62,["Till three,"],1500),(17.75,18.55,["once."],1500),
(19.19,21.20,["So I messaged Memopai,","on WhatsApp."],1450),(21.37,23.45,["Now every Sunday at ten,","it nudges me."],1450),(23.69,25.22,["Right there,","one tap from Dad."],1470),
(25.40,26.10,["Home safe."],1330),(26.36,27.35,["And across town..."],1400),(27.78,28.95,["the light goes out."],1400),
(29.43,30.95,["He's asleep","by five past."],1500),(31.17,32.40,["The one in California?"],1440),(32.66,33.42,["Still on."],1440),
(33.59,34.92,["Somebody waiting up","for you?"],335),(35.23,37.35,["Let Memopai remind you,","on WhatsApp."],335)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2
SW=CUT[1:]+[20.55,26.25]   # cuts and changes on a phone screen: hold, never blend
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
        while b<900 and not os.path.exists(f'fr/{b:04d}.jpg'):b+=1
        if b>=900 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=80
            while F(sz).getlength(tx)>745:sz-=2
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
rr=np.random.default_rng(7);RN=[(rr.uniform(-60,1140),rr.random(),d_) for d_ in(0,)*170+(1,)*85+(2,)*20]
def rain(a,t,amt):   # streaks in three depths, only visible where the lamp lights them
    l=np.zeros((H,W),'f4')
    for x,p,d_ in RN:
        v,L,th,g=((1500,46,1,.55),(2300,90,2,.75),(3400,190,5,.40))[d_];y=((p*2600+t*v*(1+.12*math.sin(x)))%2600)-300;q=x+.07*y
        cv2.line(l,(int(q),int(y)),(int(q+.07*L),int(y+L)),g,th,cv2.LINE_AA)
    l=cv2.GaussianBlur(l,(0,0),1.1);lum=cv2.resize(cv2.GaussianBlur(cv2.resize(a.mean(2),(135,240)),(0,0),16),(W,H))/255
    return a+(l*(26+215*np.clip(lum,0,.55)/.55)*amt)[...,None]*np.array([.92,.97,1.0],'f4')
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s in(1,5):im=Image.fromarray(np.clip(rain(np.asarray(im,'f4'),t,min(1,.45+.3*(t-3.95)) if s==1 else 1),0,255).astype('u1'))
    if s in(4,6):   # the lamp outside is amber, not the moon
        z=np.asarray(im,'f4').copy();r_=z[200:470,780:1080];w_=np.clip((r_.max(2,keepdims=True)-70)/70,0,1);w_=cv2.GaussianBlur(w_,(0,0),2)[...,None];z[200:470,780:1080]=r_*(1-w_)+w_*r_.max(2,keepdims=True)*np.array([1.06,.66,.22],'f4');im=Image.fromarray(np.clip(z,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.32 if s in(5,11) else .55 if s in(0,1,13) else .16 if s in(7,8,9,10,14) else .4;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    if s in(3,4,6,12) or (s==11 and t>OFF):a=255*(1-(1-np.clip(a,0,255)/255)**1.25)
    if s in(7,8,9,10,14):a=255*(np.clip(a,0,255)/255)**(1.12 if s==8 else 1.32)   # screens and the white worktop: deeper, more contrast
    if s==14:a=a*(1-.34*np.clip(1-(np.arange(H)-420)/200,0,1))[:,None,None]
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<33.45:caps(im,t)
    def chip(tx,a_,y=318,bgc='#ffffff'):
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5))
        f=F(50,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text(((W-w)/2,y+11),tx,font=f,fill=((255,255,255) if bgc=='#e8364a' else (24,28,44))+(int(255*a_),));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.25)*min(1,max(0,(b-t)/.15))
    if s==0:chip('ON SINCE 1901',min(1,max(0,(2.55-t)/.2)),300,'#ffc83d')
    if s==1:chip("DAD'S PORCH",pp(4.35,6.72),1310)
    if s==3:chip('MY KITCHEN',pp(11.0,12.40),300)
    if s==4:chip('22:10',pp(12.45,14.85),300)
    if s==6:
        q=11+4*(lambda u:u*u*(3-2*u))(min(1,(t-16.15)/1.05));q=q%12 if q>=12 else q+12;m=int(q*60)//10*10;chip(f'{m//60%24:02d}:{m%60:02d}',1 if t<18.9 else max(0,(19.1-t)/.2),300,'#ffffff' if t<17.2 else '#e8364a')
    if s==11:chip('SUNDAY · 22:02',pp(27.0,29.40),300)
    if s==12:chip('22:05',pp(29.45,31.10),300)
    if s==13:chip('125 YEARS LATER',pp(31.15,33.45),300,'#ffc83d')
    if t>=33.45:
        p=ease((t-34.85)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/230,0,1)[:,None,None]*.94*p;im=Image.fromarray((sh*(1-m)+np.array([10,18,48])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dfe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#14224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    if t>=33.45:caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
