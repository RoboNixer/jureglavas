import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=38.5;CUT=[0,2.80,5.62,8.30,10.85,13.45,16.25,18.15,19.75,22.45,24.35,27.35,28.50,30.15,31.75]
BA=(0,1,2,3,9,14);PK=(4,5,6,7,8,12,13);LOGO=35.62
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
# from, to, lines, y, pill
PH=[(.10,1.42,["Every New Year's Eve,"],700,0),(1.46,2.75,["our dog moves","into the bath."],700,0),(3.02,3.98,["With his blanket,"],1470,0),(4.02,4.55,["his duck,"],1470,0),(4.62,5.60,["and one of my","slippers."],1470,0),
(5.81,6.90,["Postmen,","thunder,"],1440,0),(6.92,7.80,["next door's cat?"],1440,0),(7.99,9.05,["He's scared of nothing."],1490,1),(9.21,10.60,["Except fireworks."],330,1),
(10.98,12.22,["They start","when it's dark,"],1500,1),(12.26,13.40,["so he's walked","before that."],1500,1),(13.58,14.85,["And last year,","I forgot."],1532,1),(15.11,16.15,["One rocket went up..."],1532,1),
(16.57,17.72,["and I was","holding a lead,"],1525,1),(17.80,19.30,["with no dog on it."],1525,1),
(19.82,21.15,["Two hours,","we looked for him."],330,1),(21.62,22.42,["Then Ben texted:"],330,1),(22.79,23.28,["he's home."],1470,0),(23.30,24.30,["He's in the bath."],1470,0),
(24.45,25.25,["So this year,"],1490,1),(25.28,26.90,["I've asked Memopai,","on WhatsApp,"],1490,1),(26.93,27.90,["to remind","me and Ben."],1490,1),(28.05,28.95,["Tomorrow at three,"],1500,1),(29.0,30.10,["while it's still light."],1500,1),
(30.24,31.20,["And at midnight?"],1500,1),(31.62,32.62,["He'll be in the","bath again."],1420,1),(32.80,33.36,["But this time,"],1420,1),(33.38,34.45,["so will I."],1420,1),
(34.67,35.40,["Got a dog?"],335,1),(35.72,36.42,["Text Memopai,"],335,1),(36.46,38.1,["and walk him","while it's light."],335,1)]
CAP=[]
for a,b,c,y,pl in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y,pl));p=e
SW=CUT[1:]+[15.55,21.28,25.75]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'fr/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):
    if os.path.exists(f'fr/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'fr/{a:04d}.jpg'):a-=1
        while b<900 and not os.path.exists(f'fr/{b:04d}.jpg'):b+=1
        if b>=900 or any(a/FPS<c<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);w_=cv2.GaussianBlur(cv2.dilate((cv2.absdiff(cv2.blur(ga,(5,5)),cv2.blur(gb,(5,5)))>5).astype('f4'),np.ones((9,9))),(0,0),5)[...,None];f=np.clip(f*w_,-26,26);g=np.clip(g*w_,-26,26);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def shadowtext(im,s,y,f,a=1.0,pill=0):
    w=f.getlength(s);x=(W-w)/2
    if pill:
        l=Image.new('L',im.size,0);ImageDraw.Draw(l).rounded_rectangle((x-34,y-8,x+w+34,y+104),34,fill=int(205*a));im.paste((14,20,38),(0,0),l)
    else:l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=9,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(12));im.paste((6,14,34),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste('#fff',(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.08-.30*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y,pl in CAP:
        if t0<=t+1e-6<t1:
            sz=80
            while F(sz).getlength(tx)>(690 if pl else 745):sz-=2
            shadowtext(im,tx,y,F(sz),ease((t-t0)/.12),pl)
rr=np.random.default_rng(7);RN=[(rr.uniform(-60,1140),rr.random(),d_) for d_ in(0,)*150+(1,)*70+(2,)*16]
def rain(a,t,amt):
    l=np.zeros((H,W),'f4')
    for x,p,d_ in RN:
        v,L,th,g=((1500,46,1,.55),(2300,90,2,.65),(3400,190,4,.30))[d_];y=((p*2600+t*v*(1+.12*math.sin(x)))%2600)-300;q=x+.07*y;cv2.line(l,(int(q),int(y)),(int(q+.07*L),int(y+L)),g,th,cv2.LINE_AA)
    return a+(cv2.GaussianBlur(l,(0,0),1.1)*150*amt)[...,None]
FK=[(rr.uniform(-80,1160),rr.random(),rr.uniform(0,6.28),d_) for d_ in(0,)*90+(1,)*46+(2,)*12]
def flakes(a,t,amt,c=(255,255,255)):   # soft flakes in three depths
    l=np.zeros((H,W),'f4')
    for x,p,ph,d_ in FK:
        v,r,g=((130,2.6,.75),(230,5,.8),(430,15,.35))[d_];y=((p*2100+t*v)%2100)-90;q=x+26*math.sin(t*1.1+ph)*(1+d_*.4)+10*t;q=(q+80)%1240-80;cv2.circle(l,(int(q*8),int(y*8)),int(r*8),g,-1,cv2.LINE_AA,3)
    l=(cv2.GaussianBlur(l,(0,0),1.3)*amt)[...,None];return a*(1-l)+np.array(c,'f4')*l
ng=np.random.default_rng(4);N1=cv2.GaussianBlur(np.tile(cv2.resize(ng.random((10,12)).astype('f4'),(540,480),interpolation=cv2.INTER_CUBIC),(1,2)),(0,0),14);N2=cv2.GaussianBlur(np.tile(cv2.resize(ng.random((18,20)).astype('f4'),(540,480),interpolation=cv2.INTER_CUBIC),(1,2)),(0,0),6)
def mist(a,t,amt,top=.45):   # cold air rolling out along the shelf
    s1,s2=int(t*34)%540,int(t*71)%540;n=.6*N1[:,s1:s1+540]+.4*N2[:,s2:s2+540];n=np.clip((n-.42)*2.6,0,1);n=cv2.resize(n,(W,H));y=np.arange(H)/H;m=np.clip((y-top)/.18,0,1)*np.clip((.86-y)/.16,0,1);l=(n*m[:,None]*amt)[...,None];return a*(1-l)+np.array([226,240,255],'f4')*l
def sat(a,k):g=a@np.array([.3,.59,.11],'f4');return g[...,None]+(a-g[...,None])*k
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,55,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4');g_=lambda g:255*(np.clip(a,0,255)/255)**g
    if s in BA:a=sat(g_(1.02),1.14)
    elif s in(5,6):a=sat(g_(.94),1.06);a=flakes(a,t,.45)
    elif s in(4,12,13):a=sat(g_(.96),1.10);a=flakes(a,t,.40 if s!=12 else .55)
    elif s==7:a=sat(g_(1.15),1.15);a=flakes(a,t,.40)
    elif s==8:a=sat(g_(1.0),1.10);a=flakes(a,t,.6)
    else:a=sat(g_(1.30),1.10)
    if 15.55<=t<16.2:a=a+np.array([255,215,235],'f4')*.5*math.exp(-(t-15.55)*11)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    q=im.resize((270,480));hi=q.point(lambda v:max(0,v-170)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.24 if s in BA else .14 if s in(10,11,12) else .5;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.4;im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<LOGO:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff'):
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(50,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text(((W-w)/2,y+11),tx,font=f,fill=((255,255,255) if bgc!='#ffffff' and bgc!='#ffc83d' else (24,28,44))+(int(255*a_),));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.18)*min(1,max(0,(b-t)/.12))
    for i,a_,b_,tx,y,c in((5,13.52,15.45,'LAST YEAR · 18:00',300,'#ffffff'),(12,28.54,30.15,'TOMORROW · 15:00',300,'#ffffff'),(13,30.2,31.75,'MIDNIGHT',300,'#ffffff')):
        if s==i:chip(tx,pp(a_,b_),y,c)
    if t>=LOGO:
        p=ease((t-LOGO)/.45);z=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/230,0,1)[:,None,None]*.92*p;im=Image.fromarray((z*(1-m)+np.array([6,38,30])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dfe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#0b3a2c');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay);caps(im,t)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
