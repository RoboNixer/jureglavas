import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=42.4;CUT=[0,3.66,6.42,7.90,11.10,12.60,13.85,15.28,18.95,21.30,27.05,28.45,30.35,31.70,32.35,33.62,34.72,35.68,36.60]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(0,3.02,["In January,","I painted one","test square","in our baby's room."],1078),(3.70,6.25,["By November,","my husband had","turned it","into a museum."],Y),
(6.58,7.55,["First, he framed it."],1230),(7.92,9.70,["Then came the label:","Frog Green,"],1230),(9.72,10.98,["by Mum, unfinished!"],1230),(11.26,12.40,["In summer","it got a rope."],Y),(12.66,15.00,["And in October,","he sold","his own mother","a ticket."],Y),
(15.38,17.50,["But one night,","I saw our baby","wave at it."],Y),(17.82,18.48,["Night night."],Y),(19.18,20.75,["It's the only colour","in her room."],Y),
(21.38,23.55,["And I only ever","remember paint","at bedtime!"],Y),(23.84,25.18,["So I texted Memopai,"],Y),(25.18,27.03,["on WhatsApp,","before I could","forget again."],Y),
(27.47,28.24,["Saturday at ten,"],Y),(28.26,28.66,["ping!"],Y),(28.72,29.40,["One wall."],Y),(29.70,30.20,["Next Saturday,"],Y),(30.22,30.62,["ping!"],Y),(30.72,31.50,["Another one."],Y),(31.76,32.22,["And then,"],Y),(32.44,33.30,["the fourth wall."],Y),
(33.72,36.05,["Now she waves","good night","to every single wall."],Y),(36.62,37.85,["It takes","twenty minutes."],Y),
(38.22,39.55,["Got a test square","at your house?"],1090),(39.92,41.70,["Text Memopai,","on WhatsApp."],1090)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[6.84,25.75]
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
        while b<1100 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1100 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(24,62,20,int(222*a)));im.paste(l,(0,0),l)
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
            if not(15.28<=t<21.30 or 33.62<=t<36.6 or t>38.1):pill(im,tx,y,F(sz),1 if t0<.1 else ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),a=1 if t0<.1 else ease((t-t0)/.12))
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=[.05,.07,.05,.04,.05,.06,.05,.22,.22,.20,.06,.05,.05,.05,.04,.18,.18,.18,.06][s];im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    day_=s not in(7,8,9,15,16,17);a=np.asarray(im,'f4')*(1-(1-VG)*(.45 if day_ else 1.15));a=a*(np.array([.985,1.0,1.045],'f4') if s in(0,1,2,3,4,5,11,12,13,18) else np.array([1.0,.98,.90],'f4') if s in(7,8) else 1);g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex=[(1.34,1.16,1.15),(1.36,1.16,1.17),(1.32,1.14,1.09),(1.30,1.12,1.08),(1.36,1.14,1.10),(1.32,1.14,1.11),(1.22,1.12,1.10),(1.22,1.10,1.02),(1.22,1.12,1.02),(1.15,1.12,1.10),(1.22,1.14,1.15),(1.38,1.10,1.10),(1.30,1.08,1.12),(1.30,1.08,1.12),(1.25,1.06,1.10),(1.10,1.06,1.08),(1.10,1.06,1.08),(1.10,1.06,1.08),(1.42,1.10,1.08)][s]
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<38.1:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(24,62,20,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    if s==0:chip("OUR BABY'S ROOM",pp(.45,3.60),285)
    if s==1:chip('NOVEMBER',pp(3.7,6.5),285,'#ffd45e')
    if s==2:chip('JANUARY' if t<6.84 else 'MARCH',1,285,'#ffd45e')
    if s in(3,4,5,6):chip({3:'MAY',4:'JULY',5:'OCTOBER',6:'OCTOBER'}[s],1,285,'#ffd45e')
    if s in(7,8,9):chip('ONE NIGHT IN NOVEMBER' if s<9 else '21:42',pp(15.6,18.8) if s<9 else pp(21.6,27.0),285,'#ffe9c0',44 if s<9 else 50)
    if s in(11,12,13,14):chip({11:'SAT 28 NOV: WALL 1',12:'SAT 5 DEC: WALL 2',13:'SAT 12 DEC: WALL 3',14:'SAT 19 DEC: WALL 4'}[s],1,285,'#ffffff',48)
    if s in(15,16,17):chip('EVERY NIGHT SINCE',pp(33.8,36.5),285,'#ffe9c0',46)
    if t>=38.1:
        p=ease((t-39.35)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-990)/200,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([22,60,18])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#eaf7dc')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#ffd45e');d.text(((W-w)/2,1503),tx,font=f,fill='#17330a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
