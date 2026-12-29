import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=38.2;CUT=[0,4.10,5.95,7.35,9.30,12.60,14.45,18.05,21.05,24.50,25.80,27.20,28.75,30.20,34.20]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
PH=[(.10,3.95,["My gran's gold dress","has spent the last three","New Year's Eves","in a shop window."],1505),(4.28,5.80,["And I was supposed","to be wearing it!"],1490),
(5.99,7.25,["She said,","make it dance."],1440),(7.49,9.2,["Fixing the strap","took them one day."],1490),(9.44,10.0,["Picking it up?"],1530),(10.59,11.3,["Three years."],1530),(11.53,14.2,["I only think of it","on New Year's Eve,","and by then","they're shut."],1530),
(14.54,17.85,["Last year the dressmaker","felt so sorry for it,","she got it a date."],1500),(18.26,20.75,["And every year,","Gran asks:","did it dance?"],1400),
(21.2,23.51,["So tonight","I texted Memopai,","on WhatsApp:"],1450),(23.63,25.85,["tomorrow at four,","remind me to","pick up the dress."],1450),
(26.35,28.55,["And this New Year's Eve,","it's finally dancing."],1500),(28.80,29.95,["In Gran's living room!"],1500),
(30.35,31.7,["The tuxedo's","still there."],1530),(32.14,34.1,["Tom, if you're watching:","they close at five."],1530),(34.33,35.5,["Something to pick up","tomorrow?"],1170),(36.0,37.9,["Text Memopai,","on WhatsApp."],1080)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[2.32,10.60,23.65]   # cuts and changes on a phone screen: hold, never blend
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
        while b<900 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=900 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(40,8,26,int(205*a)));im.paste(l,(0,0),l)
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
            if (18.05<=t<25.8 or 5.95<=t<7.35):pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),a=ease((t-t0)/.12))
rr=np.random.default_rng(7)
SNW=[(rr.uniform(0,W),rr.random(),rr.uniform(.5,1),d_) for d_ in(0,)*70+(1,)*30+(2,)*7]
def snow(a,t,amt=1):   # a few flakes in the street, in front of the glass
    l=np.zeros((H,W),'f4')
    for x,p,z,d_ in SNW:
        v,r=((150,2.0),(260,3.4),(430,8))[d_];y=(p*2100+t*v*z)%2100-90;q=(x+22*math.sin(t*1.3+p*20))%W;b=np.zeros_like(l) if 0 else None;cv2.circle(l,(int(q),int(y)),int(math.ceil(r*z)),(.55,.6,.28)[d_],-1,cv2.LINE_AA)
    return a+(cv2.GaussianBlur(l,(0,0),1.6)*150*amt)[...,None]*np.array([1,.98,1.0],'f4')
FW=[(.35,250,360,'#ffcf7a'),(1.9,820,300,'#ff9ad0'),(9.40,820,340,'#ff9ad0'),(10.68,240,380,'#ffcf7a'),(11.6,860,520,'#9ad8ff'),(12.75,800,330,'#ffcf7a'),(13.7,260,420,'#ff9ad0'),(15.3,240,300,'#9ad8ff'),(17.0,560,330,'#ffcf7a'),(30.4,250,330,'#d0b0ff'),(32.2,850,360,'#ffcf7a')]
def fireworks(a,t):   # reflections in the shop window
    l=np.zeros((H//2,W//2,3),'f4');on=0
    for t0,x,y,c in FW:
        u=t-t0
        if not 0<=u<1.5:continue
        on=1;rn=np.random.default_rng(int(t0*100));col=[int(c[i:i+2],16)/255 for i in(1,3,5)];f=(1-u/1.5)**1.4
        for k in range(46):
            an=rn.uniform(0,2*math.pi);R=rn.uniform(.55,1)*190*(1-math.exp(-3.2*u));R0=R*(.80 if u<.5 else .90);g=60*u*u
            cv2.line(l,(int(x/2+R0*math.cos(an)),int(y/2+R0*math.sin(an)+g*.8)),(int(x/2+R*math.cos(an)),int(y/2+R*math.sin(an)+g)),tuple(q*f*rn.uniform(.5,1) for q in col),2,cv2.LINE_AA)
    if not on:return a
    l=cv2.GaussianBlur(l,(0,0),1.6)+.8*cv2.GaussianBlur(l,(0,0),9);return a+cv2.resize(l,(W,H))*215
STAR=np.zeros((121,121),'f4');_y,_x=np.mgrid[-100:101,-100:101];STAR=1.1*np.exp(-abs(_x)/20.)*np.exp(-_y**2/7.)+1.1*np.exp(-abs(_y)/20.)*np.exp(-_x**2/7.)+.8*np.exp(-(_x**2+_y**2)/90.);STAR=STAR.astype('f4')
def glints(a,k,n):   # the brightest sequins flash like little stars
    r,g,b=a[...,0],a[...,1],a[...,2];lu=a.mean(2);m=np.where((r>228)&(g>180)&(r-b>18)&(lu-cv2.blur(lu,(61,61))>75),r+g+b,0).astype('f4');mx=cv2.dilate(m,np.ones((25,25)));ys,xs=np.nonzero((m>0)&(m==mx));ok=(ys>270)&(ys<1700)&(xs>60)&(xs<1020);ys,xs=ys[ok],xs[ok]
    if not len(ys):return a
    rn=np.random.default_rng(k//2);out=np.zeros((H,W),'f4')
    for i in rn.permutation(len(ys))[:n]:
        s=rn.uniform(.45,1.0);w_=int(201*s)|1;K=cv2.resize(STAR,(w_,w_));h=K.shape[0]//2;y,x=ys[i],xs[i];y0,y1,x0,x1=max(0,y-h),min(H,y+h+1),max(0,x-h),min(W,x+h+1);out[y0:y1,x0:x1]=np.maximum(out[y0:y1,x0:x1],K[y0-y+h:y1-y+h,x0-x+h:x1-x+h]*s)
    return a+out[...,None]*np.array([235,205,140],'f4')
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    if s in(0,1,3,4,5,6,11):a=glints(a,k,{1:15,0:11,11:12,3:6}.get(s,6))
    if s in(0,4,5,6,13):a=fireworks(a,t)
    if s in(0,4,5,6,13):a=snow(a,t)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.10 if s in(7,8,9) else .16 if s==2 else .26 if s in(10,14) else .42;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm={7:1.35,8:1.35,9:1.22,2:1.25,3:1.12,10:1.18,14:1.12,0:1.10,1:1.10,4:1.10,5:1.12,6:1.12,13:1.12}.get(s,1.0)
    if gm!=1:a=255*(np.clip(a,0,255)/255)**gm
    l=a.mean(2,keepdims=True);a=l+(a-l)*1.10
    if s==14:a=a*(1-.22*np.clip(1-(np.arange(H)-440)/240,0,1))[:,None,None]
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<34.2:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(58,10,34,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    if s==4:chip("31 DEC 2023" if t<10.60 else "31 DEC 2024",pp(9.32,10.60) if t<10.6 else pp(10.62,12.6),620,'#ffd45e',48,342)
    if s==6:chip('31 DEC 2025',pp(14.5,18.05),285,'#ffd45e')
    if s==8:chip('TONIGHT',pp(21.1,24.5),285)
    if s==9:chip('TOMORROW, 16:00',pp(24.53,25.8),300)
    if s==10:chip('16:20',pp(25.85,27.2),300)
    if s in(11,12):chip("NEW YEAR'S EVE · MIDNIGHT",pp(27.25,30.2),280,'#ffd45e',46)
    if t>=34.2:
        p=ease((t-35.5)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-990)/200,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([58,8,36])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#ffe3d0')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#ffd45e');d.text(((W-w)/2,1503),tx,font=f,fill='#3a0a22');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
