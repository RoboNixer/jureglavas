import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=37.9;CUT=[0,4.80,6.42,9.30,11.50,14.50,19.10,23.90,24.70,25.36,26.56,28.02,30.60]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
PH=[(0,2.62,["My dad's been","waiting for me","in Dover","since March."],1490),(3.24,4.68,["And he hasn't","left his garage!"],1500),
(4.93,6.38,["We're cycling","to Paris together,"],1470),(6.47,7.72,["on exercise bikes."],1500),(8.04,9.2,["That's mine,","under there."],1500),(9.46,11.36,["I only ever","remember it once","I'm in bed."],1530),
(11.66,13.14,["So Dad sends me","postcards."],310),(13.44,14.4,["From his garage!"],310),(14.76,16.42,["He could've been","in Paris by April."],1490),(16.79,18.5,["But he won't","cross the sea","without me."],1490),
(19.22,21.80,["So in November","I texted Memopai,","on WhatsApp:"],1500),(21.90,24.68,["every evening","at seven,","remind me and Dad","to ride."],1500),
(25.35,26.95,["Two weeks later,","I was in Dover."],1500),(27.24,29.62,["And just before","Christmas,","he painted me","Paris!"],1500),
(30.69,32.50,["On New Year's Day,","we leave for Rome."],1500),(32.82,33.72,["Who's waiting","for you?"],800),(34.12,36.4,["Let Memopai","remind you both,","on WhatsApp."],800)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[2.5,22.35,25.55,25.74,25.93]   # cuts and changes on a phone screen: hold, never blend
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
            sz=80
            while F(sz).getlength(tx)>745:sz-=2
            if (t<2.7 or 6.42<=t<9.3 or 19.1<=t<26.56 or t>=30.6):pill(im,tx,y,F(sz),ease((t-t0)/.12))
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
    if s==11:a=glints(a,k,10)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={0:.10,1:.10,2:.14,3:.40,4:.08,5:.30,6:.06,7:.12,8:.12,9:.14,10:.10,11:.45,12:.06}[s];im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex={0:(1.24,1.15,1.05),1:(1.15,1.10,1.10),2:(1.12,1.08,1.10),3:(.86,1.08,1.05),4:(1.25,1.12,1.16),5:(.92,1.12,1.06),6:(1.15,1.06,1.10),7:(1.15,1.08,1.08),8:(1.15,1.08,1.08),9:(1.12,1.08,1.10),10:(1.15,1.10,1.10),11:(.94,1.14,1.08),12:(1.20,1.15,1.05)}[s]
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<32.7:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    if s==6:chip('NOVEMBER',pp(19.15,23.9),285,'#ffd45e')
    if s==7:chip('MY PHONE, 19:00',pp(23.92,24.70),330,'#ffffff',46)
    if s==8:chip("DAD'S PHONE, 19:00",pp(24.72,25.36),330,'#ffffff',46)
    if s in(9,10):chip('2 WEEKS LATER' if t<27.0 else 'DECEMBER',pp(25.40,27.0) if t<27.0 else pp(27.02,28.02),285,'#ffd45e')
    if s==12 and t<32.7:chip('1 JANUARY',pp(30.65,32.6),300,'#ffd45e')
    if t>=32.7:
        p=ease((t-33.6)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-990)/200,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([8,34,66])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dcebff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#ffd45e');d.text(((W-w)/2,1503),tx,font=f,fill='#08224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
