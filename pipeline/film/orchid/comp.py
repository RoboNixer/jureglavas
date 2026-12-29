import json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=36.6;CUT=[0,3.2,4.5,6.58,8.5,12.67,15.65,17.75,18.75,20.88,22.05,25.05,26.55,28.4,30.1,33.12]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
CAP=[(.10,.72,"My neighbour's",880),(.72,1.42,"been watering",880),(1.42,2.12,"a plastic orchid",880),(2.12,2.90,"for a year.",880),(3.30,4.45,"And it's my fault.",1470),
(5.10,6.56,"Vera gave me one job:",470),(6.62,7.45,"water her orchid,",1430),(7.45,8.45,"every Sunday.",1430),(8.62,9.75,"And I said, of course!",880),(9.98,11.05,"How hard can it be?",880),
(12.68,13.60,"I remembered it...",860),(13.82,15.05,"the day she came home.",860),(15.83,16.60,"So I ran out",880),(16.60,17.70,"and bought a plastic one.",880),(17.84,18.72,"And she loved it!",1400),(18.86,19.35,"So much,",1450),(19.35,20.50,"she got it a friend.",1450),(20.94,21.95,"A real one.",1400),
(22.10,22.95,"So this winter,",1420),(22.95,23.75,"I texted Memopai,",1420),(23.75,24.95,"in my WhatsApp.",1420),(25.10,26.05,"I told it once,",1420),(26.05,26.87,"and every Sunday",1450),(26.87,27.25,"at ten,",1450),(27.25,28.35,"it reminds me.",1450),
(28.45,29.05,"And the pink one's",1480),(29.05,29.95,"blooming!",1480),(30.20,31.45,"Vera just can't work out",870),(31.45,32.10,"why the white one",1480),(32.10,32.95,"never grows.",1480)]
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
            if any(p<=k/FPS<q for p,q in((9.95,12.67),(26.55,28.4))):return Image.fromarray(rd(a)[...,::-1])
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
            while F(sz).getlength(tx)>745:sz-=2
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
    def chip(tx,a_,y=318):
        f=F(58,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+96),48,fill=(255,255,255,int(238*a_)));d.text(((W-w)/2,y+13),tx,font=f,fill=(40,20,14,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.25)*min(1,max(0,(b-t)/.15))
    if s==2:chip('LAST WINTER',pp(4.6,6.56))
    if s==10:chip('THIS WINTER',pp(22.2,25.0))
    if s==4 and t>=10.25:
        g=max(0,(t-8.5-1.75)/2.42);k_=min(4,1+int(g*4.2));shadowtext(im,f'{k_} SUNDAY'+('S' if k_>1 else ''),330,F(112,'ExtraBold'),a=1)
    if s==12:
        g=(t-26.55)/1.85;k_=min(4,1+int(g*4));chip('SUNDAY  '+'✓'*k_,1)
    if t>=33.12:
        p=ease((t-33.30)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/380,0,1)[:,None,None]*.90*p;im=Image.fromarray((sh*(1-m)+np.array([6,26,24])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#d9f3ea')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#0b2a26');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    if t>=33.12:shadowtext(im,'Got one job?' if t<34.05 else 'Text it.',330,F(100,'ExtraBold'),a=ease((t-(33.2 if t<34.05 else 34.05))/.15))
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
