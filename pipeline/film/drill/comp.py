import json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=33.7;CUT=[0,2.78,5.12,8.25,9.70,11.68,14.00,15.98,17.72,18.92,21.36,23.72,25.80,28.10]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
CAP=[(.08,.95,"My gran's been asking",1505),(.95,1.80,"for her drill back",1505),(1.80,2.76,"for two years.",1505),(3.36,3.98,"And she's been",1440),(3.98,5.08,"counting the Sundays.",1440),
(5.18,6.05,"Every time she texts,",1490),(6.05,6.86,"I say:",1490),(8.56,9.60,"And then it's Monday.",1440),(9.72,10.80,"And I've forgotten.",1470),(10.90,11.62,"Again.",1470),
(11.78,12.85,"So I told Memopai,",1420),(12.85,13.88,"in my WhatsApp.",1420),(14.02,14.98,"And on Sunday at ten,",1470),(14.98,15.95,"it reminded me.",1470),
(16.24,16.86,"I drove over,",1440),(16.86,17.70,"I hung it up...",1440),(17.96,18.32,"and then",1500),(18.32,19.10,"I saw the drawer.",1500),(19.68,21.20,"She's got three more.",1470),
(21.50,22.12,"It was never",1440),(22.12,23.50,"about the drill.",1440),(23.80,24.72,"And now, somehow,",1560),(24.72,25.75,"I've got her hammer.",1560),(25.86,26.85,"So Memopai reminds me",1420),(26.85,28.02,"every Sunday.",1420)]
import cv2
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
        if b>=900:im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(210*a),stroke_width=5,stroke_fill=int(210*a));l=l.filter(ImageFilter.GaussianBlur(12));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(11)).resize((W,H));im=ImageChops.screen(im,hi.point(lambda v:int(v*.38)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.2;a=a+g;s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s==0:a*=min(1,.92+t)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=80
            while F(sz).getlength(tx)>(650 if s in(2,5,11,12) else 720):sz-=2
            if s in(2,5,11,12):   # a bright phone screen needs a dark pill behind the words
                w=F(sz).getlength(tx);l=Image.new('L',im.size,0);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-10,(W+w)/2+34,y+sz*1.32),34,fill=int(178*ease((t-t0)/.12)));im.paste((12,14,24),(0,0),l)
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
    def chip(tx,a_,y=318):
        f=F(58,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+96),48,fill=(255,255,255,int(238*a_)));d.text(((W-w)/2,y+13),tx,font=f,fill=(40,20,14,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.25)*min(1,max(0,(b-t)/.15))
    if s==3:chip('MONDAY',pp(8.38,9.68))
    if t>=28.10:
        p=ease((t-29.55)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/330,0,1)[:,None,None]*.90*p;im=Image.fromarray((sh*(1-m)+np.array([8,20,60])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dfe9ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#10295f');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    for t0,t1,tx in((28.28,29.02,'Owe somebody'),(29.02,29.86,'a Sunday?'),(29.86,99,'Text it.')):
        if t0<=t<t1:shadowtext(im,tx,330,F(96,'ExtraBold'),a=ease((t-t0)/.12))
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
