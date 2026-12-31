import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=45.0;CUT=[0,2.36,3.96,5.92,9.14,12.10,15.08,17.62,23.52,25.14,28.24,32.98,33.90,34.96,37.44,39.80]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(.05,2.25,["My grandad's got","a pumpkin with","a front door."],Y),(2.50,3.90,["And I think that's","my fault!"],Y),
(4.10,5.92,["In July, it was","the size of a marble."],Y),(6.20,7.40,["Come and see it, love!"],Y),(7.55,8.22,["And I wrote:"],Y),(8.22,9.12,["next weekend!"],Y),
(9.30,11.28,["By August,","it had flattened","his wheelbarrow."],Y),(11.32,12.08,["Next weekend!"],Y),(12.36,15.04,["By October,","it was wearing","his greenhouse","as a hat."],Y),(15.14,17.55,["Next weekend, Grandad,","I promise!"],Y),
(17.88,19.20,["And then the photos","stopped."],Y),(19.46,21.15,["So I asked him what","he'd done with it."],Y),(21.86,22.30,["He wrote:"],Y),(22.30,23.45,["I've put a kettle in it."],Y),(23.66,24.70,["For when you come."],Y),
(25.28,26.30,["And I do want to go!"],Y),(26.54,28.15,["I just remember","on Sunday nights."],Y),(28.44,30.42,["So I texted Memopai,","on WhatsApp:"],Y),(30.52,32.85,["New Year's Eve at three,","Grandad's pumpkin!"],Y),
(33.12,34.10,["Ping! So I went."],Y),(34.36,35.80,["And guess what","he'd called it?"],Y),(36.32,37.30,["Next Weekend."],Y),(37.60,39.62,["He'd had two chairs","in there since October."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[7.60,16.45,19.42,26.16,27.16,19.45,21.0,22.16,29.02,31.75,33.04]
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
            if any(a_<=k/FPS<b_ for a_,b_ in((5.92,9.14),(15.08,17.62),(19.42,23.52),(25.14,33.9))):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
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
            sz=104 if tx in('Next Weekend.',) else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('Next Weekend.','next weekend!','Next weekend!','as a hat.') else '#fff',a=ease((t-t0)/.12))
_rs=np.random.default_rng(6);FLK=[(_rs.uniform(-60,1140,n),_rs.uniform(0,2000,n),_rs.uniform(.6,1.4,n),_rs.uniform(0,6,n),r_,v_,bl_,o_) for n,r_,v_,bl_,o_ in((90,3.0,130,1,.75),(45,5.5,230,2.2,.70),(12,15,420,8,.42))]
def snowfall(a,t,amt=1.0,zoom=0):
    for x,y,k,ph,r_,v_,bl_,o_ in FLK:
        l=np.zeros((H//2,W//2),'f4');Yp=(y+v_*k*t)%2000-40;Xp=x+26*np.sin(t*1.3+ph)+14*t
        for i in range(int(len(x)*amt)):cv2.circle(l,(int((Xp[i]%1200-60)*8),int(Yp[i]*8)),int(r_*k[i]*8),1.0,-1,cv2.LINE_AA,4)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl_*.6),(W,H))[...,None]*o_;a=a*(1-l)+np.array([248,246,255],'f4')*l
    return a
BUB={k:Image.open(k+'.png').convert('RGBA') for k in('b_nw','b_hat')}
BUB={k:v.crop(v.getbbox()) for k,v in BUB.items()}
def bubble(im,k,x,y,a,right=True):
    p=1-(1-min(1,a/.20))**3;z=p*(1+.10*math.sin(min(1,a/.26)*math.pi));b=BUB[k]
    if z<.05:return
    q=b.resize((int(b.width*z),int(b.height*z)),Image.LANCZOS);im.paste(q,(int(x-q.width) if right else int(x),int(y+b.height-q.height)),q)
def big(im,s,x,y,a):   # a white number that jumps out with the call
    k=min(1,a/.07);z=int(300*(1+.25*math.exp(-a*9)*math.cos(a*30))*k)
    if z<20:return
    f=F(z,'ExtraBold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=235,anchor='mm',stroke_width=10,stroke_fill=235);l=l.filter(ImageFilter.GaussianBlur(16));im.paste((40,16,8),(0,0),l)
    d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill='#ffd45e',anchor='mm')
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    if 17.62<=t<19.42:s=8
    if s in(0,1,12,13):a=snowfall(a,t,.8 if s!=13 else .5)
    if s in(8,15) or 17.62<=t<19.42:a=snowfall(a,t,1 if s==8 else .45)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={3:.03,6:.03,7:.03,10:.03,11:.03,9:.04,2:.05,15:.12}.get(s,.08);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={3:(1.04,1.05,1.12),6:(1.04,1.05,1.12),7:(1.03,1.04,1.16),9:(1.04,1.10,1.14),10:(1.03,1.05,1.16),11:(1.04,1.08,1.14),2:(1.20,1.24,1.18),4:(1.24,1.30,1.16),5:(1.26,1.24,1.16),8:(1.14,1.22,1.22),13:(1.18,1.18,1.20),14:(1.24,1.06,1.10),15:(1.12,1.24,1.22)}.get(s,(1.20,1.26,1.18))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<39.8:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((3.98,5.92,'JULY'),(9.16,12.08,'AUGUST'),(12.12,15.08,'OCTOBER'),(17.70,19.40,'NOVEMBER'),(19.55,21.0,'DECEMBER'),(25.2,26.14,'SUNDAY NIGHT'),(26.2,27.14,'SUNDAY NIGHT'),(27.2,28.22,'SUNDAY NIGHT. AGAIN.'),(33.92,34.96,"NEW YEAR'S EVE"),(39.9,41.6,'MIDNIGHT')):chip(m_,pp(a_,b_),300,yl)
    if 11.24<=t<12.10:bubble(im,'b_nw',890,402,t-11.24)
    if 13.95<=t<15.08:bubble(im,'b_hat',170,402,t-13.95,False)
    if t>=39.90:
        p=ease((t-40.95)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([16,58,40])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((39.95,41.95,'Is somebody waiting for|your next weekend?'),(42.2,99,'Just text Memopai.')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):pill(im,z,(1122 if '|' in q else 1168)+n_*88,f,ease((t-a_)/.15));shadowtext(im,z,(1122 if '|' in q else 1168)+n_*88,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#e4f5dc')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#0d3a26');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
