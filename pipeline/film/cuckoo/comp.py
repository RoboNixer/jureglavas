import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=42.0;CUT=[0,1.32,3.52,4.74,5.86,7.02,8.46,11.62,14.26,16.68,18.10,20.26,24.98,25.76,29.86,32.22,34.02,37.02,38.20]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(1.20,2.62,["My gran's cuckoo"],Y),(2.62,3.95,["has been stuck","outside his own"],Y),(3.95,4.70,["front door","since August."],Y),(4.80,5.80,["And it's my fault!"],Y),
(5.91,6.99,["He was doing","four o'clock,"],Y),(7.02,8.40,["and he only","got to three!"],Y),(8.59,9.90,["It's my job","to wind him up:"],Y),(9.90,11.55,["ten seconds,","every Sunday."],Y),(11.77,12.95,["And I do remember!"],Y),(13.33,14.24,["On Mondays."],Y),
(14.40,16.60,["By October,","Gran had knitted","him a scarf."],Y),(16.80,18.05,["By November,","a hat."],Y),(18.16,20.20,["By December, his own","little stocking."],Y),
(20.36,22.95,["I said:","Gran, you can wind","him up yourself,","you know."],Y),(23.55,24.10,["And she wrote back:"],Y),(24.10,24.90,["I know."],Y),
(25.74,27.60,["So I texted Memopai,","on WhatsApp:"],Y),(27.60,29.60,["every Sunday at three,","Gran's cuckoo!"],Y),
(29.85,31.62,["This is Sunday when","I trust my memory."],Y),(31.90,33.50,["And this is Sunday,","with a ping."],Y),
(34.78,36.00,["There it is,","number four!"],Y),(36.26,37.95,["He's been holding","that in since August."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[7.58,33.32,21.55,22.50,22.62,24.10,26.25,27.95,31.62,34.24,35.36]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):   # rendered frame, or a motion-compensated in-between
    if os.path.exists(f'{FD}/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'{FD}/{a:04d}.jpg'):a-=1
        while b<1200 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1200 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if (20.26<=k/FPS<29.86 and not 21.55<=k/FPS<22.50):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(8,30,58,int(215*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=104 if tx in('I know.','number four!') else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('I know.','number four!','with a ping.') else '#fff',a=ease((t-t0)/.12))
T4=34.24
def big(im,s,x,y,a):   # a white number that jumps out with the call
    k=min(1,a/.07);z=int(300*(1+.25*math.exp(-a*9)*math.cos(a*30))*k)
    if z<20:return
    f=F(z,'ExtraBold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=235,anchor='mm',stroke_width=10,stroke_fill=235);l=l.filter(ImageFilter.GaussianBlur(16));im.paste((40,16,8),(0,0),l)
    d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill='#ffd45e',anchor='mm')
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={11:.03,13:.03,14:.04,10:.12}.get(s,.07);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    if 21.55<=t<22.50:s=10
    gm,sat,ex={8:(1.14,1.10,1.18),11:(1.03,1.06,1.16),13:(1.03,1.06,1.18),14:(1.05,1.10,1.12),12:(1.02,.84,1.34),7:(1.18,1.22,1.18),10:(1.12,1.12,1.24),9:(1.14,1.20,1.16)}.get(s,(1.22,1.30,1.16))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<38.2:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((-.3,.92,"4 O'CLOCK"),(1.02,2.20,'STUCK SINCE AUGUST'),(3.56,4.72,'STUCK SINCE AUGUST'),(8.62,11.58,'MY JOB: 10 SECONDS A WEEK'),(14.32,16.64,'OCTOBER'),(16.98,18.06,'NOVEMBER'),(18.16,20.22,'DECEMBER')):chip(m_,pp(a_,b_),300,yl)
    # one number for every cuckoo he gets out
    for k_,h_ in enumerate((0,.40,.78)):
        if h_<=t<(h_+.36 if k_<2 else 1.32):big(im,str(k_+1),(250,250,250)[k_],560,t-h_)
    if 7.62<=t<8.46:   # four calls, three done
        l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);f=F(64,'ExtraBold')
        for k_ in range(4):
            x=W/2+(k_-1.5)*140;on=k_<3;d.ellipse((x-54,296,x+54,404),fill=(255,212,94,255) if on else (30,12,6,120),outline=(255,212,94,255),width=7);d.text((x,350),str(k_+1) if on else '?',font=f,fill=(58,26,10,255) if on else (255,212,94,255),anchor='mm')
        im.paste(l,(0,0),l)
    if T4<=t<T4+1.15:big(im,'4',250,430,t-T4)
    if 29.92<=t<34.02:
        d=ImageDraw.Draw(im);d.rectangle((537,0,543,H),fill='#fff');al=pp(29.92,34.02);chip('NO PING',al,300,'#c9d2dc',44,345);chip('PING!' if t>=31.62 else 'MEMOPAI',al,300,yl,44,735)
    if t>=38.25:
        p=ease((t-38.25)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1150)/150,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([16,58,40])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((38.29,39.68,"Who's waiting for you|on Sunday?"),(39.9,99,'Just text Memopai.')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):pill(im,z,(1104 if '|' in q else 1160)+n_*92,f,ease((t-a_)/.15));shadowtext(im,z,(1104 if '|' in q else 1160)+n_*92,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#e4f5dc')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#0d3a26');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
