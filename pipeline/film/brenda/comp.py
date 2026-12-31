import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=46.4;CUT=[0,3.55,5.35,6.72,8.55,12.12,13.20,14.75,22.62,28.35,29.72,31.36,34.22,35.62,38.15,41.75]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(-.1,1.05,["Every New Year's Day,"],Y),(1.05,3.62,["my husband and I get up","for the first sunrise","of the year."],Y),(3.98,5.25,["And we've never","once seen it!"],Y),(5.77,6.66,["Brenda has."],Y),
(6.83,8.50,["The first year,","we got there for lunch."],Y),(8.75,10.36,["The year after,","I set an alarm."],Y),(10.66,12.06,["He turned it off,","and I let him."],Y),(12.32,13.15,["Then he set one."],Y),(13.40,14.70,["For six in the evening!"],Y),
(14.94,17.32,["But every New Year's Eve,","he still packs the flask."],Y),(17.40,18.20,["And two cups."],Y),(18.87,20.93,["And then he puts it","by the door, and says:"],Y),(20.99,22.10,["Tomorrow, love."],Y),
(22.82,25.62,["So last New Year's Eve,","I texted Memopai,","on WhatsApp:"],1505),(25.72,28.25,["Tomorrow at six,","remind us both: sunrise!"],1505),(28.49,29.66,["Six o'clock: ping!"],Y),(29.97,31.28,["On both sides","of the bed."],Y),
(32.41,33.40,["And there it was."],Y),(33.74,35.50,["He didn't say a thing,","he just poured."],Y),(35.71,36.34,["And Brenda?"],Y),(36.79,38.05,["Slept right through it."],Y),
(38.31,40.12,["So tonight, he's packed","the flask again."],Y),(40.68,41.70,["With three cups."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[23.05+.17*k for k in range(1,13)]+[25.60,27.42,29.18]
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
        while b<1130 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1130 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if any(a_<=k/FPS<b_ for a_,b_ in((22.62,31.36),)):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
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
            sz=104 if tx=="Brenda has." else 80
            while F(sz).getlength(tx)>690:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('Brenda has.','once seen it!','For six in the evening!','Tomorrow, love.','With three cups.','remind us both: sunrise!') else '#fff',a=ease((t-t0)/.12))
_rs=np.random.default_rng(6);FLK=[(_rs.uniform(-60,1140,n),_rs.uniform(0,2000,n),_rs.uniform(.6,1.4,n),_rs.uniform(0,6,n),r_,v_,bl_,o_) for n,r_,v_,bl_,o_ in((90,3.0,130,1,.75),(45,5.5,230,2.2,.70),(12,15,420,8,.42))]
_wr=np.random.default_rng(3);WSP=[cv2.GaussianBlur(cv2.resize(_wr.random((9,5)).astype('f4'),(220,420),interpolation=cv2.INTER_CUBIC),(0,0),5) for _ in range(5)]
def wisp(a,t,x,y,w,h,g,sd=0,col=(255,240,222)):   # a curl of steam that rises from (x,y)
    x,y,w,h=map(int,(x,y,w,h));yy_,xx_=np.mgrid[0:h,0:w].astype('f4');v=1-yy_/h;cx=w/2+w*.16*np.sin(v*5.2-t*2.4+sd)*v;r=w*(.07+.20*v);k=np.exp(-((xx_-cx)/r)**2)*np.clip(np.sin(np.pi*np.clip(v*.96+.04,0,1)),0,1)**.8
    n=cv2.remap(np.vstack([WSP[sd%5],WSP[sd%5][::-1]]),xx_/w*219,((yy_/h*380+t*150)%820).astype('f4'),1);k=np.clip(k*(.25+1.2*n),0,1)*g;x0,y0=x-w//2,y-h;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return a
    q=k[Y0-y0:Y1-y0,X0-x0:X1-x0,None];a[Y0:Y1,X0:X1]=a[Y0:Y1,X0:X1]*(1-q)+np.array(col,'f4')*q;return a
def zzz(im,t,x,y,s=1.0):
    d=ImageDraw.Draw(im)
    for k in range(3):
        a=((t*.55+k/3)%1);z=int((46+70*a)*s);px=x+90*a*s+14*math.sin(a*8+k);py=y-230*a*s;al=math.sin(math.pi*a)**.6;l=Image.new('L',im.size,0) if 0 else None
        f=F(z,'ExtraBold');lay=Image.new('RGBA',(z*2,z*2));ImageDraw.Draw(lay).text((z,z),'z',font=f,fill=(255,255,255,int(255*al)),anchor='mm',stroke_width=max(2,z//18),stroke_fill=(30,40,80,int(150*al)));lay=lay.rotate(12*math.sin(a*6+k),resample=3);im.paste(lay,(int(px-z),int(py-z)),lay)
def air(im,t,s):
    a=np.asarray(im,'f4').copy();h=False
    for S_,L in STEAM.items():
        if s!=S_:continue
        for (x,y,w,hh,g,sd,t0) in L:
            if t>=t0:a=wisp(a,t,x,y,w,hh,g*min(1,(t-t0)/.4),sd);h=True
    if h:im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    for S_,x,y,sc,t0,t1 in ZZ:
        if s==S_ and t0<=t<t1:zzz(im,t,x,y,sc)
    return im
STEAM={12:[(250,1000,200,420,.55,1,0),(520,1000,220,460,.75,2,34.7)],11:[(300,1010,90,200,.45,1,0),(450,1010,90,200,.45,3,0)]}
ZZ=[(4,420,900,.8,11.3,12.1),(13,760,800,1.2,36.2,99),(5,300,800,.9,12.2,12.7),(11,950,900,.6,32.0,34.2)]
def snowfall(a,t,amt=1.0,zoom=0):
    for x,y,k,ph,r_,v_,bl_,o_ in FLK:
        l=np.zeros((H//2,W//2),'f4');Yp=(y+v_*k*t)%2000-40;Xp=x+26*np.sin(t*1.3+ph)+14*t
        for i in range(int(len(x)*amt)):cv2.circle(l,(int((Xp[i]%1200-60)*8),int(Yp[i]*8)),int(r_*k[i]*8),1.0,-1,cv2.LINE_AA,4)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl_*.6),(W,H))[...,None]*o_;a=a*(1-l)+np.array([248,246,255],'f4')*l
    return a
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
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={8:.02,9:.05,0:.12,1:.10,2:.10,11:.14,12:.13,13:.12,15:.16,7:.12,14:.12,6:.12}.get(s,.08);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.0;a=a+g
    gm,sat,ex={0:(1.10,1.10,1.20),1:(1.10,1.10,1.20),2:(1.08,1.12,1.22),3:(1.08,1.14,1.16),4:(1.0,1.14,1.32),5:(1.0,1.14,1.32),6:(1.0,1.16,1.42),7:(1.0,1.12,1.34),8:(1.04,1.05,1.16),9:(1.02,1.12,1.28),10:(1.0,1.14,1.36),11:(1.06,1.10,1.20),12:(1.10,1.10,1.18),13:(1.08,1.10,1.20),14:(1.0,1.12,1.32),15:(1.0,1.14,1.36)}[s]
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    im=air(im,t,s)
    if t<41.75:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((-.5,3.50,'1 JANUARY, 8:06'),(6.74,8.50,'1 JAN 2022, 12:40'),(8.57,11.28,'1 JAN 2023, 6:00'),(11.32,12.10,'1 JAN 2023, 12:15'),(13.22,14.72,'1 JAN 2024, 18:00'),(14.85,21.40,"NEW YEAR'S EVE"),(21.50,22.60,'1 JAN 2025, 11:30'),(28.37,31.30,'1 JAN 2026, 6:00'),(31.5,35.6,'1 JAN 2026, 8:06'),(38.20,41.70,'TONIGHT')):chip(m_,pp(a_,b_),300,'#ffffff' if s in(0,11,12) else yl)
    def board(us_,br_,a_,hop=9,zz=False):   # the score: US 0 | BRENDA 3
        if a_<=0:return
        f=F(52,'ExtraBold');A_,B_=f'US {us_}',f'BRENDA {br_}';wa,wb=f.getlength(A_)+64,f.getlength(B_)+64;x=(W-wa-wb-12)/2;h_=int(16*math.exp(-hop*6)*abs(math.sin(hop*16))) if hop>=0 else 0;y=452;f3=F(38,'ExtraBold');shadowtext(im,'SUNRISES SEEN',398,f3,'#fff',a_);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l)
        d.rounded_rectangle((x,y,x+wa,y+88),24,fill=(255,255,255,int(238*a_)));d.text((x+32,y+12),A_,font=f,fill=(8,30,58,int(255*a_)));d.rounded_rectangle((x+wa+12,y-h_,x+wa+12+wb,y+88-h_),24,fill=(226,58,58,int(245*a_)));d.text((x+wa+44,y+12-h_),B_,font=f,fill=(255,255,255,int(255*a_)));im.paste(l,(0,0),l)
    if 5.77<=t<6.68:board(0,4,ease((t-5.77)/.12),t-5.85)
    for a_,b_,u_,n_,h0 in((6.80,8.50,0,1,7.5),(11.30,12.10,0,2,11.45),(13.30,14.72,0,3,13.55),(21.60,22.60,0,4,21.85)):board(u_,(n_-1 if t<h0 else n_),pp(a_,b_),t-h0)
    if 32.35<=t<34.20:board(0 if t<33.2 else 1,4,pp(32.35,34.2),-1)
    if 36.75<=t<38.12:board(1,4,pp(36.75,38.12),-1)
    if t>=41.75:
        p=ease((t-43.95)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1090)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([12,34,78])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((41.98,43.75,"Got a 'tomorrow, love'|in your house?"),(43.90,99,'Text Memopai, tonight.')):
            if a_<=t<b_:
                yb=(1430) if '|' in q else 1168
                for n_,z in enumerate(q.split('|')):pill(im,z,yb+n_*88,f,ease((t-a_)/.15));shadowtext(im,z,yb+n_*88,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#dbe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#0c2550');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
