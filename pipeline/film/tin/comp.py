import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=45.4;CUT=[0,4.45,6.85,9.15,11.10,14.00,15.02,16.45,17.35,19.52,21.12,23.30,25.45,27.98,30.45,34.18,35.98,37.22,40.05]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(.05,1.30,["Everybody blamed","the mole."],Y),(1.65,2.62,["But it was","my husband!"],Y),(2.96,4.35,["He was looking for","a biscuit tin."],Y),
(4.65,6.75,["We'd buried it on","New Year's Day, 2016,"],Y),(6.88,8.90,["with letters","to ourselves inside."],Y),(9.19,10.42,["Open in ten years!"],Y),(10.44,11.20,["And Tom said:"],Y),(11.50,13.45,["don't write it down,","we'll remember","where it is."],Y),(14.07,14.98,["We did not."],Y),
(15.04,16.30,["By March,","he'd found a fork,"],Y),(16.32,17.64,["a water pipe,","and Gerald."],Y),(18.27,19.35,["Sorry, Gerald!"],Y),(19.62,20.85,["And the mole","had moved out."],Y),
(21.28,23.12,["In October,","he finally hit the tin."],Y),(23.49,25.00,["And right on top,","there was a map!"],Y),(25.80,27.55,["Of where we'd","buried the tin."],Y),
(28.04,29.05,["So we buried a new one."],Y),(29.35,30.85,["Just till New Year,","this time!"],Y),(31.17,34.00,["And I told Memopai,","on WhatsApp,","exactly where it is."],Y),
(34.33,35.28,["And this morning,"],Y),(35.34,35.92,["ping!"],Y),(36.13,36.50,["One hole."],Y),(36.76,37.15,["One!"],Y),(37.40,38.60,["And in the tin,","a letter from Tom."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[30.88,32.90,35.30]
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
            if any(a_<=k/FPS<b_ for a_,b_ in((30.45,35.98),)):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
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
            sz=104 if tx in('One!',) else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('my husband!','We did not.','and Gerald.','there was a map!','One!','ping!') else '#fff',a=ease((t-t0)/.12))
_rs=np.random.default_rng(6);FLK=[(_rs.uniform(-60,1140,n),_rs.uniform(0,2000,n),_rs.uniform(.6,1.4,n),_rs.uniform(0,6,n),r_,v_,bl_,o_) for n,r_,v_,bl_,o_ in((90,3.0,130,1,.75),(45,5.5,230,2.2,.70),(12,15,420,8,.42))]
def snowfall(a,t,amt=1.0,zoom=0):
    for x,y,k,ph,r_,v_,bl_,o_ in FLK:
        l=np.zeros((H//2,W//2),'f4');Yp=(y+v_*k*t)%2000-40;Xp=x+26*np.sin(t*1.3+ph)+14*t
        for i in range(int(len(x)*amt)):cv2.circle(l,(int((Xp[i]%1200-60)*8),int(Yp[i]*8)),int(r_*k[i]*8),1.0,-1,cv2.LINE_AA,4)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl_*.6),(W,H))[...,None]*o_;a=a*(1-l)+np.array([248,246,255],'f4')*l
    return a
def big(im,s,x,y,a):   # a white number that jumps out with the call
    k=min(1,a/.07);z=int(300*(1+.25*math.exp(-a*9)*math.cos(a*30))*k)
    if z<20:return
    f=F(z,'ExtraBold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=235,anchor='mm',stroke_width=10,stroke_fill=235);l=l.filter(ImageFilter.GaussianBlur(16));im.paste((40,16,8),(0,0),l)
    d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill='#ffd45e',anchor='mm')
PJ=json.load(open('proj.json')) if os.path.exists('proj.json') else {}
_pm=ImageFont.truetype('permanent-marker.ttf',74)
def label(im,p,a,t):   # felt-tip arrow: the viewer knows where the tin is, he doesn't
    if a<=0:return
    x,y=p;y+=0;l=Image.new('L',im.size,0);d=ImageDraw.Draw(l);x0,y0=x-165,y+186;q=[]
    for i in range(24):u=i/23*a;q.append((x0+(x-40-x0)*u**1.35,y0-6+(y+104-y0+6)*u**.75))
    d.line(q,fill=255,width=12,joint='curve')
    if a>.9:X_,Y_=q[-1];d.line([(X_-40,Y_+6),(X_,Y_),(X_-6,Y_+40)],fill=255,width=12,joint='curve')
    d.text((x0-20,y0+34),'the tin',font=_pm,fill=255,anchor='mm');sh=l.filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,int(v*1.6)));im.paste((20,8,4),(0,0),sh);im.paste('#fff6de',(0,0),l)
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s==17:im=im.resize((1112,1977),Image.LANCZOS).crop((32,28,1112,1948))
    if s==0 or s==5:a=snowfall(np.asarray(im,'f4'),t,.45);im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={14:.02,15:.03,12:.03,17:.03}.get(s,.08);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={14:(1.04,1.10,1.16),15:(1.04,1.14,1.14),12:(1.05,1.20,1.16),11:(1.06,1.20,1.20),17:(1.04,1.16,1.18),0:(1.13,1.12,1.26),5:(1.13,1.12,1.24),16:(1.10,1.14,1.22),18:(1.12,1.02,1.18),10:(1.10,1.06,1.18),9:(1.10,1.0,1.18)}.get(s,(1.12,1.12,1.20))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    if s in(0,5,6,7,8,9,10,16,18):a=a*np.array([.965,1.0,1.045],'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<40.0:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((4.50,6.85,"NEW YEAR'S DAY 2016"),(14.02,15.0,'10 YEARS LATER'),(15.06,16.42,'MARCH'),(21.16,22.34,'OCTOBER'),(34.25,35.95,'THIS MORNING')):chip(m_,pp(a_,b_),300,yl)
    k0=str(k)
    if k0 in PJ and t<10:label(im,PJ[k0],ease((t-(3.0 if t<10 else 14.35))/.25),t)
    if t>=40.05:
        p=ease((t-41.6)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/130,0,1)[:,None,None]*.80*p;im=Image.fromarray((sh*(1-m)+np.array([38,20,11])*m).astype('u1'));f=F(64,'ExtraBold')
        for a_,b_,q in((40.18,42.10,"Is there something|you mustn't forget this year?"),(42.12,43.10,"Don't bury it."),(43.45,99,'Just text Memopai!')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):
                    f=F(64,'ExtraBold');g_=64
                    while f.getlength(z)>740:g_-=2;f=F(g_,'ExtraBold')
                    y_=(1120 if '|' in q else 1160)+n_*88;pill(im,z,y_,f,ease((t-a_)/.15));shadowtext(im,z,y_,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#f6e6cf')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#3a1f10');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
