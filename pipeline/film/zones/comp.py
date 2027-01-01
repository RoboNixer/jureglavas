import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageColor
W,H=1080,1920;FPS=24;LEN=49.0;CUT=[0,4.55,6.35,8.75,11.60,13.50,16.06,18.36,20.78,23.30,26.66,30.05,33.42,34.70,36.02,37.50,38.42,41.60,43.55]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(.02,1.95,["Our house has got","four time zones!"],Y),(2.18,3.25,["And the dog gets","his dinner"],Y),(3.25,4.50,["in every single one."],Y),(4.72,5.20,["In October,"],Y),(5.20,6.30,["the clocks went back."],Y),
(6.52,7.27,["The oven didn't,"],Y),(7.29,8.70,["because nobody","knows how!"],Y),(8.89,10.50,["And the living room","went back twice."],Y),(10.66,11.55,["We both did it."],Y),(11.72,12.35,["In the bedroom,"],Y),(12.35,13.35,["the battery's dead."],Y),
(13.49,14.85,["It's always six","o'clock in there!"],Y),(15.02,16.02,["He loves that room."],Y),(16.26,17.45,["So it's six","in the kitchen,"],Y),(17.47,18.33,["and I feed him."],Y),(18.50,19.45,["It's six in the hall,"],Y),(19.45,20.70,["and my husband","feeds him."],Y),
(20.91,22.05,["It's six in","the living room,"],Y),(22.05,23.24,["and our son","feeds him!"],Y),(23.57,24.45,["Then the vet asked"],Y),(24.45,25.60,["how many dinners","he has."],Y),(25.74,26.60,["One, we all said!"],Y),(26.81,28.20,["We looked at the dog."],Y),
(28.45,29.95,["The dog looked","at the wall."],Y),(30.38,32.20,["So I texted Memopai,","on WhatsApp:"],Y),(32.26,33.00,["Sunday at ten,"],Y),(33.00,33.42,["remind me:"],Y),(33.45,34.62,["change the clocks!"],Y),(34.84,35.50,["And on Sunday,"],Y),(35.54,36.00,["Ping!"],1508),
(36.19,37.44,["The oven took me","an hour."],Y),(37.64,38.40,["That night,"],592),(38.42,39.45,["we all turned up","with his dinner..."],Y),(39.57,40.60,["at the same time!"],Y),(40.77,41.55,["He got one."],Y),(41.78,43.50,["We did leave him","the bedroom, though."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[31.05,31.85,6.95,7.38,7.82,8.28,23.75,24.15,32.55,32.98,35.56,36.80]+[30.30+.155*k for k in range(1,14)]+[36+k/9 for k in range(1,9)]+[43.55+k*1.0+o for k in range(6) for o in(0,.74)]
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
        while b<1230 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1230 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if any(a_<=k/FPS<b_ for a_,b_ in((30.05,31.0),(31.9,33.4))):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a,o=222):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(5,40,32,int(o*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=92 if tx=="Ping!" else 80
            while F(sz).getlength(tx)>690:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12),245 if 30.05<t<33.4 else 222)
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('four time zones!','in every single one.','knows how!','We both did it.','at the wall.','change the clocks!','Ping!','at the same time!','an hour.','He loves that room.') else '#fff',a=ease((t-t0)/.12))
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
STEAM={};ZZ=[]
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

def talkb(im,tx,cx,cy,a,life,tail=1):   # a speech bubble from somebody we never see (the other side of the bed)
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.12*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(74*k)+1,'ExtraBold');bw,bh=int((f.getlength(tx)+90)),int(150*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.polygon([(cx+tail*60*k,cy+50*k),(cx+tail*150*k,cy+40*k),(cx+tail*205*k,cy+135*k)],fill=(255,255,255,250));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(60*k),fill=(255,255,255,250));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.45));im.paste((8,10,40),(0,8),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#1d2f7a',anchor='mm')
def talkd(im,tx,cx,cy,a,life,tx_=0):   # a speech bubble from somebody who stands on our side of the table
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.14*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(76*k)+1,'ExtraBold');bw,bh=int(f.getlength(tx)+90),int(134*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.polygon([(cx-44*k,cy+50*k),(cx+44*k,cy+50*k),(cx+tx_*k,cy+122*k)],fill=(255,255,255,252));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(66*k),fill=(255,255,255,252));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5));im.paste((4,30,40),(0,10),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#0c3a40',anchor='mm')
def camx(t):   # the same path as in film.py: where the camera stands in the hook
    u=min(1,max(0,(t-.50)/3.62));e=u*u*(3-2*u)*.35+u*.65;return max(.03,min(6.62,-.14+6.60*e+.10))
_ts=[i/240 for i in range(1093)];XC=[next(q for q in _ts if camx(q)>x) for x in(1.1,3.3,5.5)]
def over(im,t,s):
    if s==9:
        for k,(x,y,q,z) in enumerate(((245,1330,25.76,40),(540,1372,25.98,0),(835,1330,26.20,-40))):talkd(im,'One!',x,y,t-q,26.66-q+.02,z)
    if s==15:
        d=ImageDraw.Draw(im);[d.rectangle((0,y-5,W,y+5),fill=(255,255,255)) for y in(int(1920*.335),int(1920*.670))]
def shadowtext2(im,s,x,y,f,fill,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((x-w/2-24,y,x+w/2+24,y+f.size+18),34,fill=(5,40,32,int(225*a)));d.text((x-w/2,y+4),s,font=f,fill=(*ImageColor.getrgb(fill),int(255*a)));im.paste(l,(0,0),l)
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={11:.02,13:.05,17:.18}.get(s,.10);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.0;a=a+g
    gm,sat,ex={9:(1.02,1.10,1.26),10:(1.02,1.10,1.34),11:(1.0,1.06,1.30),12:(1.02,1.10,1.34),13:(1.0,1.08,1.42),15:(1.04,1.08,1.20),17:(1.02,1.12,1.26),18:(1.02,1.10,1.28),5:(1.04,1.12,1.16),4:(1.05,1.12,1.10)}.get(s,(1.05,1.12,1.24))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    im=air(im,t,s)
    over(im,t,s)
    if t<43.6:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    B_0=[0]+XC+[4.55]
    for k,m_ in enumerate(('KITCHEN 7:00','HALL 6:00','LIVING ROOM 5:00','BEDROOM: ALWAYS 6:00')):chip(m_,pp(B_0[k]-(.3 if k==0 else 0),B_0[k+1]),292,yl,52)
    for a_,b_,m_,c_ in((4.60,6.30,'OCTOBER',yl),(16.10,18.33,'DINNER 1',yl),(18.40,20.75,'DINNER 2',yl),(20.82,23.27,'DINNER 3',yl),(36.05,36.84,'SUNDAY MORNING',yl),(36.86,37.46,'AN HOUR LATER',yl),(38.46,41.56,'6:00 EVERYWHERE',yl)):chip(m_,pp(a_,b_),292,c_,52)
    chip('SEVEN WEEKS LATER',pp(23.34,25.62),1290,yl,52)
    if t>=43.62:
        p=ease((t-45.50)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1090)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([6,44,36])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((43.78,45.45,"So, what time is it|on your oven?"),(45.58,99,'Just text Memopai!')):
            if a_<=t<b_:
                yb=(1430) if '|' in q else 1168
                for n_,z in enumerate(q.split('|')):pill(im,z,yb+n_*88,f,ease((t-a_)/.15));shadowtext(im,z,yb+n_*88,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#dbe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#0c2550');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.74:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','8M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
