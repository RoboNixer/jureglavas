import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageColor
W,H=1080,1920;FPS=24;LEN=48.7;CUT=[0,2.35,4.60,6.48,8.32,10.55,13.60,15.72,16.86,19.72,23.62,25.52,29.82,30.55,32.02,34.00,36.50,40.45,42.90,45.12]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(.12,1.95,["I've been in a book club","for a whole year."],Y),(2.42,4.40,["And I've forgotten to read","every single book!"],Y),(4.64,6.35,["January's holding","the door open."],Y),(6.52,8.20,["March is under","the wobbly table."],Y),(8.36,9.05,["And June?"],Y),(9.22,10.45,["The cat won't","give it back."],Y),
(10.58,12.50,["So when Ruth asks","if we've finished, I write:"],Y),(12.52,13.55,["Loved the ending!"],Y),(13.64,14.48,["In April, I wrote:"],Y),(14.50,15.55,["Great twist!"],Y),(15.80,16.80,["It was a cookbook."],Y),
(16.90,18.10,["Then, one windy night,"],Y),(18.12,19.55,["January fell open."],330),(19.62,20.80,["Ruth had written in it:"],Y),(20.84,23.15,["Page 112","made me think of you."],Y),(23.60,25.00,["And I'd made it","a doorstop."],Y),
(25.60,27.45,["So I texted Memopai,","on WhatsApp:"],Y),(27.52,28.60,["Every night at nine,"],Y),(28.60,29.08,["remind me:"],Y),(29.08,29.66,["ten pages!"],Y),(29.88,30.45,["Ping!"],Y),(30.56,31.95,["And I wrote back:","snooze."],Y),
(32.08,33.05,["Ten minutes later?"],Y),(33.34,33.95,["Ping!"],Y),(34.03,36.45,["Twelve nights on,","I got to page 112."],Y),(36.60,37.14,["It says:"],Y),(37.16,38.95,["She told everyone","she'd finished the book."],Y),(39.46,40.35,["She hadn't."],Y),
(40.50,41.55,["I texted Ruth:"],Y),(41.55,42.75,["Page 112!"],Y),(42.94,43.75,["And she wrote back:"],Y),(43.75,45.05,["Welcome to","the book club."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[11.10,11.45,11.85,12.15,12.55,14.55,28.50,28.82,29.90,33.36,31.00,31.62,39.48,41.05,42.0,43.0]+[25.75+.27*k for k in range(10)]+[23.62+.165*k for k in range(1,11)]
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
            if any(a_<=k/FPS<b_ for a_,b_ in((10.55,15.72),(25.52,29.82),(30.55,32.02),(40.45,42.90))):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a,o=222):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(5,44,50,int(o*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=112 if tx=="Ping!" else 80
            while F(sz).getlength(tx)>690:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12),255 if 30<t<32 or 40.4<t<42.9 or 25.5<t<29.7 or 10.5<t<15.7 else 225)
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('every single book!','Loved the ending!','Great twist!','It was a cookbook.','a doorstop.','ten pages!','Ping!','snooze.',"She hadn't.",'the book club.') else '#fff',a=ease((t-t0)/.12))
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

PER_=.62
def arcs(im,x,y,ang,t0s,t,col='#ffd45e',n=3,r0=70,gap=58,spread=.62,wd=15,life=.42):   # a beep you can see: bows that leave the beak or the phone
    S2=.5;l=Image.new('L',(int(W/S2),int(H/S2)),0);d=ImageDraw.Draw(l);on=False
    for t0 in t0s:
        a=t-t0
        if a<0 or a>life:continue
        on=True;k=a/life;r=r0+ (r0+gap*n)*ease(k);al=int(255*(1-k)**.8);g=math.degrees(ang);q=math.degrees(spread)
        d.arc(((x-r)/S2,(y-r)/S2,(x+r)/S2,(y+r)/S2),g-q,g+q,fill=al,width=int(wd*(1-.45*k)/S2)+1)
    if on:
        l=l.resize((W,H),Image.LANCZOS);sh=l.filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*.6));im.paste((4,30,24),(0,4),sh);im.paste(col,(0,0),l)
def beeps(t0,t1):
    o=[];k=0
    while t0+k*PER_<t1:o+=[t0+k*PER_+q for q in(.03,.185,.34) if t0+k*PER_+q<t1];k+=1
    return o
def word(im,s,x,y,a,sz=96,rot=0,col='#ffd45e',life=.5):
    if not 0<=a<life:return
    k=min(1,a/.06);z=1+.22*math.exp(-a*14);f=F(int(sz*z*k)+1,'ExtraBold');w=int(f.getlength(s))+60;L=Image.new('RGBA',(w,int(sz*2)),(0,0,0,0));d=ImageDraw.Draw(L);al=int(255*min(1,(life-a)/.12));d.text((w/2,sz),s,font=f,fill=(*ImageColor.getrgb(col),al),anchor='mm',stroke_width=9,stroke_fill=(5,44,50,al));L=L.rotate(rot,resample=Image.BICUBIC,expand=True);im.paste(L,(int(x-L.width/2),int(y-L.height/2)),L)
BUB={k:(lambda b:b.crop(b.getbbox()))(Image.open(f'b_{k}.png').convert('RGBA')) for k in('ruth','me','wel')}
def over(im,t,s):
    if s==0 and t>=.10:bubble(im,'ruth',170,284,t-.10,False)
    if s==18:bubble(im,'wel',150,290,t-43.0,False)
def shadowtext2(im,s,x,y,f,fill,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((x-w/2-24,y,x+w/2+24,y+f.size+18),34,fill=(5,44,50,int(225*a)));d.text((x-w/2,y+4),s,font=f,fill=(*ImageColor.getrgb(fill),int(255*a)));im.paste(l,(0,0),l)
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={5:.02,6:.02,11:.02,13:.02,17:.02,12:.10,14:.12,8:.10}.get(s,.08);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.0;a=a+g
    gm,sat,ex={0:(1.06,1.13,1.25),1:(1.06,1.13,1.19),2:(1.05,1.10,1.24),3:(1.06,1.12,1.23),4:(1.06,1.10,1.28),5:(1.03,1.08,1.14),6:(1.03,1.08,1.14),7:(1.05,1.15,1.20),8:(.96,1.12,1.46),9:(1.02,1.06,1.34),10:(1.05,1.10,1.24),11:(1.03,1.08,1.14),12:(1.0,1.10,1.30),13:(1.03,1.08,1.14),14:(.98,1.12,1.40),15:(1.06,1.08,1.24),16:(1.07,1.06,1.26),17:(1.03,1.08,1.14),18:(1.0,1.12,1.34),19:(1.07,1.10,1.15)}[s]
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    im=air(im,t,s)
    over(im,t,s)
    if t<45.12:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((16.92,18.10,'DECEMBER, 22:05'),(32.06,33.30,'21:09'),(33.36,33.95,'21:10')):chip(m_,pp(a_,b_),300,yl if m_!='DECEMBER, 22:05' else '#ffffff')
    if s==10:chip(['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER'][int(min(10,max(0,(t-23.62)/.165)))],1,300,yl)
    if s==15 or (s==16 and t<37.1):
        nt=int(np.interp(t,[34.05,36.3],[1,12.01]));pg=[10,20,30,40,50,60,70,80,90,100,110,112][nt-1];chip(f'NIGHT {nt}: PAGE {pg}',pp(34.02,37.1),300,yl)
    if t>=45.12:
        p=ease((t-46.50)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1120)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([6,52,58])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((45.22,46.42,"What page are you on?"),(46.56,99,'Just text Memopai.')):
            if a_<=t<b_:pill(im,q,1196 if a_>46 else 1480,f,ease((t-a_)/.15));shadowtext(im,q,1196 if a_>46 else 1480,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1316+(150-ms.height)//2));d.text((x+172,1324),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1464),tx,font=f,fill='#dff3f5')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1534,(W+w)/2+44,1624),46,fill='#ffd45e');d.text(((W-w)/2,1549),tx,font=f,fill='#0c2550');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
