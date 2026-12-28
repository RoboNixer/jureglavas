import json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
T=json.load(open('vt.json'));W,H=1080,1920;FPS=24;END=35.0;CUT=[0,2.7,5.2,6.7,10.9,14.6,16.9,19.7,23.6,25.9,28.1,31.6]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
CAP=[('1',[('My mum baked',0,.42),('her own birthday cake.',.42,1.12)]),('2',[('And she set a place...',0,.52),('for each of us.',.52,1.10)]),('3',[('This one was mine.',0,1.18)]),('4',[('She waited all day.',0,1.6)]),('5',[('We all forgot.',0,.27),('Each of us thought...',.27,.56),('someone else had called.',.56,1.03)]),('6',[('At midnight,',0,.40),('she turned off the light.',.40,1.15)]),('7',[('She never said a word.',0,1.30)]),('8',[('So this year,',0,.42),('I texted Memopai.',.42,.895)]),('9',[('And it reminded',0,.50),('all of us.',.50,1.22)]),('10',[('Never forget the people...',0,.50),('who never forget you.',.50,1.07)])]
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
yy,xx=np.mgrid[0:H,0:W];VG=(1-.42*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(11)).resize((W,H));im=ImageChops.screen(im,hi.point(lambda v:int(v*.38)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.2;a=a+g;s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s==0:a*=min(1,.75+t*1.2)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    for kk,parts in CAP:
        A,B=T[kk]
        for tx,u,v in parts:
            t0=A+(B-A)*u;t1=A+(B-A)*v
            if t0<=t+1e-6<t1:
                sz=76
                while F(sz).getlength(tx)>730:sz-=2
                shadowtext(im,tx,1350,F(sz),a=ease((t-t0)/.12))
    def chip(tx,a_,y=318):
        f=F(58,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+96),48,fill=(255,255,255,int(238*a_)));d.text(((W-w)/2,y+13),tx,font=f,fill=(40,20,14,int(255*a_)));im.paste(l,(0,0),l)
    if s==0:chip('LAST YEAR',ease((t-.25)/.25)*min(1,max(0,(2.7-t)/.15)))
    if s==7:chip('THIS YEAR',ease((t-19.8)/.25)*min(1,max(0,(22.6-t)/.2)))
    if s==3:
        h=12+11.98*(t-6.7)/4.2;shadowtext(im,f'{int(h):02d}:{int(h%1*60):02d}',330,F(132,'ExtraBold'),a=ease((t-6.7)/.2))
    if s==8:
        k_=min(2,int((t-23.6)/.767));chip(('TOM','ME','LILY')[k_],1)
    if t>=31.6:
        p=ease((t-31.75)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/380,0,1)[:,None,None]*.90*p;im=Image.fromarray((sh*(1-m)+np.array([14,8,6])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#ffe9cf')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#1a0d08');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14','-c:v','libx264','-preset','medium','-crf','21','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
