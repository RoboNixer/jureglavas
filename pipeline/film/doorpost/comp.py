import json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=37.4;CUT=[0,4.25,6.35,8.15,12.10,15.75,18.95,21.45,23.25,25.05,27.75,30.55,32.4]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1400
PH=[(.10,1.35,["According to our door,"],1480),(1.35,3.25,["my daughter went","straight from three..."],1480),(3.59,4.30,["to twelve."],Y),(4.45,6.05,["I forgot to measure her","for nine years."],1330),
(6.42,8.30,["I always said,","we'll do it this weekend!"],1525),(8.63,10.65,["And every weekend,","she just ran past it."],1330),(10.95,11.8,["A little bit taller."],1330),
(12.32,13.30,["And you can't go back..."],1435),(13.67,15.05,["and measure","a seven-year-old."],1435),
(15.85,16.90,["So on New Year's Eve,"],1480),(16.90,19.0,["I texted Memopai,","in my WhatsApp."],1480),(19.33,21.3,["And on the first of","every month,","it reminds me."],1480),
(21.56,23.4,["Back straight,","heels down,","no cheating!"],Y),(24.97,26.2,["And on the first","of December..."],1525),(26.48,27.25,["she passed me."],1525),(27.81,29.1,["And I was the one","who cheated."],1330),(29.38,30.65,["My line's on tiptoe!"],1330),
(31.17,32.6,["Someone growing up","at your house?"],318),(32.94,34.4,["Text Memopai","on WhatsApp,"],1080),(34.5,36.05,["and it'll remind you","to measure them."],1080)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'fr/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcg(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'fr/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'fr/{a:04d}.jpg'):a-=1
        while b<900 and not os.path.exists(f'fr/{b:04d}.jpg'):b+=1
        if b>=900 or 15.75<=k/FPS<18.95:im=rd(a)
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
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=80
            while F(sz).getlength(tx)>745:sz-=2
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
def frame(k):
    t=k/FPS;src=srcg(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(11)).resize((W,H));im=ImageChops.screen(im,hi.point(lambda v:int(v*.38)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.2;a=a+g;s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<32.4:caps(im,t)
    def chip(tx,a_,y=318,bgc='#ffffff'):
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5))
        f=F(50,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text(((W-w)/2,y+11),tx,font=f,fill=((255,255,255) if bgc=='#e8364a' else (24,28,44))+(int(255*a_),));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.25)*min(1,max(0,(b-t)/.15))
    if s==1:   # bracket beside the post, from mark 3 to mark 12
        a_=pp(4.75,6.45);e=(t-4.25)/2.1;e=e*e*(3-2*e);h=2.04-.10*e;X=lambda x:540+(x+.13)/h*1920;ZY=lambda z:960-(z-.90)/h*1920
        l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);x=X(.107);y0,y1=ZY(1.485),ZY(.955);g=min(1,(t-4.75)/.35);y1=y0+(y1-y0)*max(.02,g);c=(255,255,255,int(255*a_))
        r_=(232,54,74,int(255*a_));d.line((x,y0,x,y1),fill=r_,width=7);d.line((x-20,y0,x+3,y0),fill=r_,width=7);d.line((x-20,y1,x+3,y1),fill=r_,width=7);f=F(58,'ExtraBold');d.rounded_rectangle((x+16,(y0+y1)/2-78,x+16+150,(y0+y1)/2+78),30,fill=(232,54,74,int(245*a_)))
        for q,(tx,fo) in enumerate((('9',F(84,'ExtraBold')),('years',F(42,'ExtraBold')))):d.text((x+91-fo.getlength(tx)/2,(y0+y1)/2-(76 if q==0 else -14)),tx,font=fo,fill=c)
        im.paste(l,(0,0),l)
    if s==3:chip(f'AGE {4+min(7,int((t-8.15)/3.95*8))}',1,300)
    if s==7:chip('JANUARY',pp(21.5,23.4),1150)
    if s==8:chip(('FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER')[min(9,int((t-23.25)/1.8*10))],1,300)
    if s==9:chip('1 DECEMBER',pp(25.1,27.9),300,'#e8364a')
    if t>=32.4:
        p=ease((t-32.95)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-950)/270,0,1)[:,None,None]*.94*p;im=Image.fromarray((sh*(1-m)+np.array([8,16,44])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dfe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#14224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    if t>=32.4:caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-2:LRA=14,volume=-0.6dB,aresample=192000,alimiter=limit=0.78:level=disabled:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
