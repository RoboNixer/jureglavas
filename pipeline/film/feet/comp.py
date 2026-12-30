import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=40.6;CUT=[0,2.40,3.98,5.58,7.46,8.70,9.16,9.62,10.08,10.54,11.00,11.46,12.98,17.02,22.95,24.62,26.25,29.12,32.80,35.14]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
CAP=[(0,1.05,"In our house,",Y),(1.05,1.62,"midnight is",Y),(1.62,2.55,"at eight o'clock.",Y),
(2.64,3.20,"My husband",Y),(3.20,3.98,"moves the clock,",Y),(3.98,4.56,"the kids yell",Y),(4.56,5.55,"Happy New Year!",Y),(5.60,6.30,"And by nine,",Y),(6.30,7.42,"they're fast asleep.",Y),(7.52,8.66,"So are we.",Y),
(8.74,9.78,"Every year,",Y),(9.78,10.32,"he buys sparklers",Y),(10.32,11.40,"for our own midnight.",Y),(11.46,12.92,"We've got six packets.",Y),
(13.05,13.72,"And every year,",Y),(13.72,14.60,"at one in the morning:",Y),(14.65,15.95,"Did we miss it?",Y),(16.06,16.92,"Yep.",Y),
(17.13,18.0,"So last New Year's Eve,",Y),(18.0,18.92,"over breakfast,",Y),(18.95,19.95,"I texted Memopai,",Y),(19.95,20.85,"on WhatsApp:",Y),(20.90,21.88,"remind us both,",Y),(21.88,22.90,"at quarter to twelve!",Y),
(23.08,23.62,"Two phones,",Y),(23.62,24.55,"same second.",Y),(24.74,25.40,"Try sleeping",Y),(25.40,26.15,"through that!",Y),
(26.33,27.40,"Seven packets.",Y),(27.50,28.60,"All at once!",Y),
(29.24,30.20,"Our own midnight.",Y),(30.38,31.10,"Just us.",Y),(31.58,32.70,"For almost a minute.",Y),
(32.92,33.55,"Mummy?",Y),(33.72,34.32,"Is it midnight",Y),(34.32,35.08,"again?",Y),
(35.21,36.25,"Midnight's tonight!",1090),(36.38,37.30,"Text Memopai,",1090),(37.30,37.92,"on WhatsApp,",1090),(37.92,38.55,"and don't sleep",1090),(38.55,39.55,"through yours.",1090)]
CAP=[(a,min(b,CAP[i+1][0]) if i+1<len(CAP) else b,c,y) for i,(a,b,c,y) in enumerate(CAP)]
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[21.05]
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
        while b<1100 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1100 or b-a>4 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y_=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y_-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y_-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
TIPS=json.load(open('tips.json')) if os.path.exists('tips.json') else {}
FOC={16:2.0,17:1.80,18:2.10}
def sparks(a,k,s):   # real sparkler stars, drawn at 1080p on top of the render, near ones out of focus
    T=TIPS.get(str(k))
    if not T:return a
    w2,h2=W//2,H//2;near=np.zeros((h2,w2),'f4');mid=np.zeros((h2,w2),'f4');halo=np.zeros((h2,w2),'f4')
    for x,y,z,age,i,ppm in T:
        if z<.12 or not(-.3<x<1.3 and -.2<y<1.2):continue
        r=np.random.default_rng(i*7919+k);cx,cy=x*w2,y*h2;pop=1+.7*math.exp(-age*5);R=.088*ppm/2*min(1,.25+age/.10)*pop*(1+.12*r.normal());L=near if z<FOC[s]*.62 else mid;n=40
        for q in range(n):
            an=r.uniform(0,6.283);l=R*r.uniform(.25,1.0)**.8;s0=l*r.uniform(.05,.55);dr=lambda l_:.18*l_*l_/max(R,1);p0=(cx+s0*math.cos(an),cy+s0*math.sin(an)+dr(s0));p1=(cx+l*math.cos(an),cy+l*math.sin(an)+dr(l));b=r.uniform(.5,1.1);cv2.line(L,(int(p0[0]*8),int(p0[1]*8)),(int(p1[0]*8),int(p1[1]*8)),b,1,cv2.LINE_AA,3)
            if q%3==0:
                for z_ in range(5):a2=r.uniform(0,6.283);l2=R*r.uniform(.08,.17);cv2.line(L,(int(p1[0]*8),int(p1[1]*8)),(int((p1[0]+l2*math.cos(a2))*8),int((p1[1]+l2*math.sin(a2))*8)),b*.9,1,cv2.LINE_AA,3)
        cv2.circle(L,(int(cx*8),int(cy*8)),int(max(1.5,R*.07)*8),3.2,-1,cv2.LINE_AA,3);cv2.circle(halo,(int(cx*8),int(cy*8)),int(R*.5*8),.55,-1,cv2.LINE_AA,3)
    for x,y,z,age,i,ppm in T:
        if z<FOC[s]*.62 or z<.12:continue
        for q in range(5):
            r=np.random.default_rng(i*31+q);per=r.uniform(.45,.9);u=((k/24)/per+r.random())%1
            if u*per>age:continue
            r2=np.random.default_rng(i*31+q+1000*int((k/24)/per+r.random()));dx=r2.normal()*.055*ppm/2;yy_=y*h2+(-.045*u*1.6+.30*u*u)*ppm/2;cv2.circle(mid,(int((x*w2+dx*u*1.6)*8),int(yy_*8)),int(1.1*8),(1-u)**1.2*1.6,-1,cv2.LINE_AA,3)
    near=cv2.GaussianBlur(near,(0,0),6)*2.6;m=mid*1.05+cv2.GaussianBlur(mid,(0,0),2.4)*.9+near;hl=cv2.GaussianBlur(halo,(0,0),26)*.62+cv2.GaussianBlur(halo,(0,0),70)*.40
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC).clip(0);hl=cv2.resize(hl,(W,H));L=m[...,None]*np.array([275,186,82],'f4')+(m[...,None]**2)*np.array([30,70,90],'f4')+hl[...,None]*np.array([215,138,62],'f4');return 255-(255-np.clip(a,0,255))*np.exp(-L/255)
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(38,10,14,int(205*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def zzz(im,t,t0,t1,x,y,sc=1.0,ph=0):   # a sleeper: three hand-drawn z's drift up
    if not t0<=t<t1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l)
    for j in range(3):
        u=((t-t0)*.62+ph-j*.30)
        if u<0:continue
        u=u%1.0;s_=int((104+90*u)*sc);f=ImageFont.truetype('caveat.ttf',s_);f.set_variation_by_axes([700]);a=int(255*min(1,u*6)*min(1,(1-u)*3));px,py=x+34*math.sin(u*5+j)+u*36,y-u*250*sc;d.text((px,py),'z' if u<.55 else 'Z',font=f,fill=(255,244,214,a),stroke_width=3,stroke_fill=(70,8,8,int(a*.55)))
    im.paste(l,(0,0),l)
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=80
            while F(sz).getlength(tx)>735:sz-=2
            k=1 if t0<.1 else ease((t-t0)/.12)
            if t<35.1:pill(im,tx,y,F(sz),k)
            shadowtext(im,tx,y,F(sz),a=k)
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if 24.72<=t<25.2:
        z_=1.05;q_=math.exp(-(t-24.72)*9);dx,dy=26*q_*math.sin(t*70),30*q_*math.cos(t*83);w_,h_=W/z_,H/z_;im=im.transform((W,H),Image.AFFINE,(1/(1+.05*q_),0,(W-W/(1+.05*q_))/2+dx*.7*q_,0,1/(1+.05*q_),(H-H/(1+.05*q_))/2+dy*.7*q_),Image.BICUBIC)
    sm_=im.resize((270,480));hi=sm_.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.06 if s<13 else .05 if s==13 else .14 if s==14 else .10 if s<19 else .05;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*(1-(1-VG)*(.9 if s!=19 and s!=13 else .45))
    g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.8;a=a+g
    gm,sat,ex=GRD[s]
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    if s in FOC:
        g_=ease((t-27.5)/.9);a=a*(1+g_*(np.array([1.04,.93,.76],'f4')-1));a=sparks(a,k,s)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if s==4:zzz(im,t,8.0,8.70,250,1030,1,.12);zzz(im,t,8.06,8.70,770,1010,1.1,.2)
    if 5<=s<=10:zzz(im,t,8.70,11.46,250,1010,1,.6);zzz(im,t,8.70,11.46,790,980,1.1,.85)
    if s==12:zzz(im,t,12.98,14.40,250,990,1,.5);zzz(im,t,12.98,14.40,800,960,1.1,.8)
    if t<35.1:caps(im,t)
    def chip(tx,a_,y=285,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(244*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(42,14,18,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.18)*min(1,max(0,(b-t)/.12))
    if s<3:chip('REAL TIME: 20:00',1 if t<5.4 else 0)
    if s in(3,4):chip('REAL TIME: 21:00',1,285 if s==3 else 690)
    if 5<=s<=10:chip('REAL MIDNIGHT, %d'%(2014+s),1,690,'#ffd45e')
    if s==11:chip('2019 – 2024',pp(11.5,12.95),285,'#ffd45e',54)
    if s==12:chip('REAL TIME: 01:00',pp(13.0,17.0),690,'#cfdcff')
    if s==13:chip('LAST NEW YEAR\'S EVE',pp(17.1,22.9),285,'#ffd45e',46)
    if s in(14,15):chip('REAL TIME: 23:45',1,690,'#ffd45e')
    if s in(16,17,18):chip('REAL TIME: 00:0%d'%(0 if t<31.6 else 1),1 if t>27.4 else 0,285,'#ffd45e')
    if t>=35.1:
        p=ease((t-36.3)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/190,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([120,18,20])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#ffe9d8')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#ffd45e');d.text(((W-w)/2,1503),tx,font=f,fill='#3a0c10');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
GRD=[(1.22,.98,1.12)]*3+[(1.12,1.12,1.30),(1.12,1.0,1.22)]+[(1.12,1.0,1.22)]*6+[(1.06,1.06,1.40),(1.05,1.05,1.24),(1.22,1.14,1.16),(1.08,1.12,1.24),(1.12,1.0,1.18),(1.34,1.20,1.06),(1.30,1.14,1.10),(1.16,1.10,1.24),(1.32,1.14,1.14)]
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
