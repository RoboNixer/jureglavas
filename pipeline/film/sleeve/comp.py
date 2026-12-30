import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=42.0;CUT=[0,3.25,4.82,6.84,10.18,13.98,19.90,22.62,25.12,29.00,30.42,31.98,32.78,35.02,35.66,36.30,37.20]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(-.2,1.42,["My grandad's been","knitting me"],Y),(1.42,2.95,["the same sleeve","since February."],Y),(3.23,4.70,["It's eleven metres","long now."],Y),
(4.90,6.75,["All he needed was","the length of my arm."],Y),(7.03,8.62,["I said, \"I'll measure it","tonight!\""],Y),(8.85,10.05,["And of course,","I forgot."],Y),
(10.34,12.50,["But Grandad's an engineer,","he doesn't guess."],Y),(12.74,13.92,["So he just","kept going."],Y),
(14.08,16.02,["And I only ever","remembered on the bus!"],Y),(16.25,16.85,["In May."],Y),(17.03,17.80,["In August."],Y),(17.98,19.84,["And then one morning,","it was at the bus stop."],Y),
(20.17,22.45,["I said, \"Grandad, why","didn't you just stop?\""],Y),(22.86,23.40,["He said:"],Y),(23.40,25.00,["\"Well, you said","tonight, love.\""],Y),
(25.23,26.62,["So I texted Memopai:"],Y),(26.66,28.88,["tonight at seven, remind me","to measure my arm."],Y),(29.12,29.88,["Seven o'clock:"],Y),(29.88,30.40,["ping!"],Y),
(30.58,31.95,["Sixty-one centimetres."],Y),(32.15,32.76,["Sent!"],Y),
(32.82,34.95,["On Christmas morning,","I got my jumper."],Y),(35.13,37.15,["And everybody in his street","got a scarf!"],Y),
(37.37,39.15,["Someone still waiting","for your answer?"],Y),(39.41,41.30,["Just text Memopai."],1090)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[7.39,9.14,22.92,23.36,25.9,28.0,29.90,32.22]   # cuts and changes on a phone screen: hold, never blend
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
        while b<1008 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1008 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(52,20,38,int(215*a)));im.paste(l,(0,0),l)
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
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={3:.03,7:.03,8:.03,9:.05,2:.05,11:.05}.get(s,.12);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={3:(1.06,1.12,1.16),7:(1.06,1.12,1.16),8:(1.06,1.12,1.16),9:(1.06,1.12,1.18),10:(1.10,1.10,1.24)}.get(s,(1.18,1.12,1.17))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<39.22:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(52,20,38,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    if 10.25<=t<13.98:m_=1+int(10.4*min(1,max(0,(t-10.18)/3.8)**1.25));chip(f'{m_} metres' if m_>1 else '1 metre',pp(10.25,13.98),bgc=yl,sz=58)
    if 32.9<=t<35.02:chip('CHRISTMAS',pp(32.9,35.02),bgc=yl)
    if 29.05<=t<30.42:pass
    if t>=39.22:
        p=ease((t-39.24)/.40);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1050)/170,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([52,20,38])*m).astype('u1'))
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
