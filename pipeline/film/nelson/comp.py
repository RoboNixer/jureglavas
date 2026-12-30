import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=44.2;CUT=[0,1.10,2.15,3.35,4.75,8.95,10.65,12.65,14.15,16.35,18.05,19.05,21.30,22.95,25.15,27.40,31.75,33.15,34.75,36.60,39.30]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(-.2,1.0,["Every evening at six,"],Y),(1.0,3.40,["our cat pushes one thing","off the windowsill."],Y),(3.54,4.72,["It's how he says:","\"Dinner!\""],Y),
(4.80,6.35,["London used to do","the same!"],Y),(6.48,7.68,["In 1833,"],Y),(7.68,9.22,["they put a big ball","on a roof."],Y),(9.38,10.66,["At one o'clock,","it dropped,"],Y),(10.68,12.60,["and every ship on the river","knew the time."],Y),
(12.72,14.12,["The sailors looked up."],Y),(14.34,16.34,["We said: \"After this","episode, Nelson!\""],1395),(16.56,18.04,["In January,","it was a pen."],Y),(18.19,19.04,["In April, my tea."],Y),(19.21,21.28,["In August,","my husband's trophy."],Y),(21.50,22.14,["And in November..."],Y),(22.14,22.92,["the telly!"],Y),
(23.05,24.95,["By Christmas,","he'd run out of things."],Y),(25.39,27.30,["So he just sat there,","and waited."],Y),
(27.55,29.0,["So I texted Memopai:"],Y),(29.02,31.70,["every day at five to six,","remind me to feed Nelson."],Y),(31.85,32.48,["Five to six:"],Y),(32.48,33.14,["ping!"],Y),(33.33,34.72,["Six o'clock:","biscuits!"],1518),
(34.85,36.35,["And nothing's","dropped since!"],Y),(36.78,37.80,["Well... one thing."],Y),(37.88,39.25,["We let him","have midnight."],Y),
(39.48,41.05,["Someone at your house","waiting for dinner?"],Y),(41.39,43.6,["Just text Memopai."],1090)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[6.46,28.45,31.0,32.5]   # cuts and changes on a phone screen: hold, never blend
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):return srcg(k)
def srcg(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'{FD}/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'{FD}/{a:04d}.jpg'):a-=1
        while b<1060 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1060 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(44,18,74,int(215*a)));im.paste(l,(0,0),l)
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
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
rr=np.random.default_rng(7)
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={15:.03,16:.03,6:.05,7:.05,4:.07,5:.07}.get(s,.12);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={15:(1.06,1.12,1.14),16:(1.06,1.12,1.14),4:(1.16,1.24,1.06),5:(1.16,1.24,1.04),6:(1.18,1.22,1.05),7:(1.18,1.24,1.05),10:(1.10,1.10,1.10),11:(1.08,1.10,1.10),13:(.96,1.06,1.22),14:(1.0,1.06,1.22)}.get(s,(1.12,1.02,1.15))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<41.1:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(44,18,74,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a,b,x,k in((-.3,3.30,'18:00',yl),(5.0,8.95,'LONDON, 1833',yl),(9.0,10.62,'13:00',yl),(16.40,18.05,'JANUARY',yl),(18.08,19.05,'APRIL',yl),(19.08,21.30,'AUGUST',yl),(21.33,22.95,'NOVEMBER',yl),(23.05,25.15,'CHRISTMAS',yl),(35.55,36.58,'18:05',yl),(36.7,38.98,'23:59',yl),(38.98,40.85,'00:00','#ff5a6e')):
        if a<=t<b:chip(x,pp(a,b),bgc=k,sz=58 if ':' in x else 50,cx=540-110*ease((t-37.6)/.8)*(37.6<t<39.3))
    if t>=40.9:
        p=ease((t-41.0)/.40);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1050)/170,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([44,18,74])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(54);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1392),tx,font=f,fill='#ffeccd')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#ffd45e');d.text(((W-w)/2,1503),tx,font=f,fill='#34142a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
