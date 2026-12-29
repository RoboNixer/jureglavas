import json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=36.0;CUT=[0,3.30,5.30,7.0,8.85,11.75,15.05,17.65,20.55,21.75,23.0,27.0,29.4,31.15]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
PH=[(.10,2.71,["My grandad waited","four months","for me to make","one move."],1480),(3.36,4.97,["I just kept forgetting","to ring him."],1490),
(5.37,6.36,["We play over the phone."],1500),(6.68,7.62,["I ring on Sunday,"],1500),(7.62,8.72,["he moves my piece."],1450),
(8.95,10.45,["And last year,","I always remembered..."],1450),(10.74,11.45,["on Monday."],1450),
(11.84,12.80,["He never complained."],1440),(13.12,14.45,["He just left","the board out."],1440),(15.08,15.95,["Through the leaves..."],1480),(16.22,17.0,["and the snow."],1480),
(17.68,18.55,["So this year,"],1470),(18.55,20.30,["I texted Memopai,","in my WhatsApp."],1470),(20.60,21.75,["And every Sunday at five,"],1430),(21.75,22.80,["it reminds us both."],1500),
(23.04,24.52,["Same garden,","same board."],735),(24.82,26.0,["But look at it go!"],735),(27.05,28.12,["Seventeen Sundays later,"],1450),(28.12,28.95,["he beat me."],1450),(29.45,30.95,["Best Sundays","of my year."],1500),
(31.20,32.60,["Someone waiting","for your call?"],1080),(32.90,34.95,["Let Memopai remind you,","on WhatsApp."],1080)]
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
def srcf(k):
    if 23.0<=k/FPS<27.0-1e-6:
        a=k
        while not os.path.exists(f'fr/{a:04d}a.jpg'):a-=1
        A=Image.open(f'fr/{a:04d}a.jpg').resize((1080,840),Image.LANCZOS);B=Image.open(f'fr/{k:04d}b.jpg').resize((1080,1080),Image.LANCZOS);im=Image.new('RGB',(W,H),'#fff');im.paste(A,(0,0));im.paste(B,(0,840));ImageDraw.Draw(im).rectangle((0,835,W,844),fill='#fff');return im
    return srcg(k)
def srcg(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'fr/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'fr/{a:04d}.jpg'):a-=1
        while b<900 and not os.path.exists(f'fr/{b:04d}.jpg'):b+=1
        if b>=900 or 17.65<=k/FPS<20.55:im=rd(a)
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
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(11)).resize((W,H));im=ImageChops.screen(im,hi.point(lambda v:int(v*.38)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.2;a=a+g;s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s in(0,1,6,12):a=255*(1-(1-np.clip(a,0,255)/255)**1.22)   # lift the blue-hour shots, whites stay
    if s==10:a=a*(1-.60*np.clip(1-abs(np.arange(H)-775)/110,0,1)*(np.arange(H)<835))[:,None,None]
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<31.15:caps(im,t)
    def chip(tx,a_,y=318,bgc='#ffffff'):
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5))
        f=F(50,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text(((W-w)/2,y+11),tx,font=f,fill=((255,255,255) if bgc=='#e8364a' else (24,28,44))+(int(255*a_),));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.25)*min(1,max(0,(b-t)/.15))
    if s==4:chip('LAST YEAR' if t<10.72 else 'MONDAY',pp(8.85,10.72) if t<10.72 else 1,300,'#ffffff' if t<10.72 else '#e8364a')
    if s in(5,6):
        u=.05+.68*(((t-11.75)/3.3)**.9) if s==5 else .74+.26*min(1,max(0,(t-15.8)/.95));m=[n for q,n in((.15,'AUGUST'),(.34,'SEPTEMBER'),(.52,'OCTOBER'),(.80,'NOVEMBER'),(2,'DECEMBER')) if u<q][0]
        chip(m,1 if t<17.45 else max(0,(17.62-t)/.17),300 if s==5 else 258)
    if s==7:chip('THIS YEAR',pp(17.75,20.5),262)
    if s==10:chip('LAST YEAR',pp(23.05,27.2),285);chip(f'THIS YEAR · SUNDAY {min(17,1+int((t-23)/3.88*32/2+.02))}',pp(23.05,27.2),862,'#7fdc4e')
    if t>=31.15:
        p=ease((t-32.75)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-950)/270,0,1)[:,None,None]*.94*p;im=Image.fromarray((sh*(1-m)+np.array([8,16,44])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dfe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#14224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    if t>=31.15:caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
