import json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
T=json.load(open('vt.json'));W,H=1080,1920;FPS=24;END=25.2;CUT=[0,3.0,6.0,7.6,12.6,13.7,16.25,18.75,20.1]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
CAP=[('1',[("This phone hasn't rung",0,.50),('in 61 Sundays.',.50,1.10)]),('2',[('But every week,',0,.36),('she still sets',.36,.66),('a place for him.',.66,1.12)]),('3',[("He's not a bad son.",0,1.10)]),('4',[('He just keeps thinking...',0,.56),('“I\'ll call her later.”',.56,1.2)]),('5',[('“Hi, Mum.',0,.5),('It\'s me.”',.5,1.05)])]
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(210*a),stroke_width=5,stroke_fill=int(210*a));l=l.filter(ImageFilter.GaussianBlur(12));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1-.42*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def frame(k):
    t=k/FPS;src=Image.open(f'fr/{min(k,len(FR)-1):04d}.jpg');im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(11)).resize((W,H));im=ImageChops.screen(im,hi.point(lambda v:int(v*.38)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.2;a=a+g;s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s==0:a*=1.22*min(1,.7+t*1.2)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    for kk,parts in CAP:
        A,B=T[kk]
        for tx,u,v in parts:
            t0=A+(B-A)*u;t1=A+(B-A)*v
            if t0<=t+1e-6<t1:
                sz=76
                while F(sz).getlength(tx)>850:sz-=2
                shadowtext(im,tx,1350,F(sz),a=ease((t-t0)/.12))
    if s==3:
        v=(t-7.6)/5;q=v*.75+.25*v*v;n_=max(1,min(61,int(1+60*q+.5)));shadowtext(im,f'Sunday {n_}',330,F(92,'ExtraBold'),a=ease((t-7.6)/.2))
    if t>=20.72:
        shown=t-20.72
        if shown<1.45:shadowtext(im,"Don't leave it for later.",1350,F(76),a=ease(shown/.15))
        else:
            p=ease((shown-1.45)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/420,0,1)[:,None,None]*.86*p;im=Image.fromarray((sh*(1-m)+np.array([14,8,6])*m).astype('u1'))
            lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(100,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1236),'Memopai',font=f,fill='#fff');f=F(44);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1402),tx,font=f,fill='#ffe9cf')
            f=F(46,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-42,1488,(W+w)/2+42,1580),46,fill='#fff');d.text(((W-w)/2,1505),tx,font=f,fill='#1a0d08');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
