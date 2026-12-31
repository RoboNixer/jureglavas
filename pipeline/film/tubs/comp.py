import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;LEN=46.5;CUT=[0,1.80,3.46,5.04,6.06,6.92,8.10,9.95,12.93,14.55,15.95,17.90,19.35,21.38,23.46,25.25,28.10,30.45,35.75,37.20,39.60,42.20]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1520
PH=[(-.2,1.62,["My gran's run out","of food tubs."],Y),(1.87,3.50,["So now, she sends","me home with soup..."],Y),(3.87,5.02,["in a hot-water bottle!"],Y),
(5.27,7.20,["And I know exactly","where all her tubs are."],Y),
(8.17,9.36,["It started in January."],Y),(9.66,11.40,["Every Sunday I go","home with leftovers,"],Y),(11.40,12.90,["and every Sunday","she says:"],Y),(12.97,14.42,["bring me my tub back,","love!"],Y),(15.04,15.80,["And I forget."],Y),
(16.08,17.76,["So in March,","it was a jam jar."],Y),(18.08,19.20,["In June,","the teapot."],Y),(19.51,21.24,["In September,","trifle, in a vase!"],Y),(21.56,23.30,["And by November,","the goldfish bowl."],Y),(23.63,25.05,["Apparently,","the fish is fine."],Y),
(25.43,27.30,["Then I opened","her cupboard."],Y),(28.08,28.38,["One egg cup."],Y),(28.71,29.95,["Everything else","was at mine."],Y),
(30.70,33.50,["So I texted Memopai,","my reminder friend","in WhatsApp:"],Y),(33.55,35.60,["every Sunday at eleven,","Gran's tubs!"],Y),
(35.90,36.98,["And on Sunday, ping!"],Y),(37.29,38.10,["I took them all back."],Y),(38.46,39.40,["All forty-six."],Y),
(39.70,40.72,["And do you know","what she did?"],Y),(41.32,42.18,["She filled them."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
CAP=[(a,28.70 if q=='One egg cup.' else b,q,y) for a,b,q,y in CAP]
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[10.10,10.62,11.02,11.40,11.78,12.14,12.46,13.62,14.0,30.80,33.90,36.55,42.24]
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
            if 30.45<=k/FPS<37.20:return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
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
            sz=104 if tx in('One egg cup.','She filled them.') else 80
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('One egg cup.','She filled them.','All forty-six.','the fish is fine.','And I forget.') else '#fff',a=ease((t-t0)/.12))
T4=34.24
def big(im,s,x,y,a):   # a white number that jumps out with the call
    k=min(1,a/.07);z=int(300*(1+.25*math.exp(-a*9)*math.cos(a*30))*k)
    if z<20:return
    f=F(z,'ExtraBold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=235,anchor='mm',stroke_width=10,stroke_fill=235);l=l.filter(ImageFilter.GaussianBlur(16));im.paste((40,16,8),(0,0),l)
    d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill='#ffd45e',anchor='mm')
_rs=np.random.default_rng(4);_nt=np.tile(cv2.GaussianBlur(cv2.resize(_rs.normal(size=(24,10)).astype('f4'),(540,960),interpolation=cv2.INTER_CUBIC),(0,0),6),(2,1));_nt2=np.tile(cv2.GaussianBlur(cv2.resize(_rs.normal(size=(30,16)).astype('f4'),(540,960),interpolation=cv2.INTER_CUBIC),(0,0),4),(2,1))
def steam(a,t,cx,y0,w,h,amt):   # soft curls that rise from the soup (screen pixels)
    yy_,xx_=np.mgrid[0:960,0:540].astype('f4');yy_*=2;xx_*=2;u=(y0-yy_)/h;o1=int(t*150)%960;o2=int(t*230)%960;q=np.roll(np.r_[_nt[:960]],-o1,0)+.7*np.roll(_nt2[:960],-o2,0);c_=cx+60*np.sin(yy_/170+t*1.4)*np.clip(u,0,1);m=np.clip(q*.55+.15,0,1)*np.exp(-((xx_-c_)/(w*(.45+.75*np.clip(u,0,1))))**2)*np.clip(u*5,0,1)*np.clip(1-u,0,1)**1.3;m=cv2.resize(m.astype('f4'),(W,H))[...,None]*amt
    return a*(1-m)+np.array([255,246,236],'f4')*m
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);s={0:0,1:1,2:'put',3:'cup',4:'band'}.get(s,s-3)
    a=np.asarray(im,'f4')
    if s==0:a=steam(a,t,385,1290,120,560,.62)
    if s=='put':a=steam(a,t,300,1130,150,760,.55)
    if s==1:a=steam(a,t,330,1250,240,800,.60)
    if s==8:a=steam(a,t,130,700,60,420,.55)
    if s==10:a=steam(a,t,540,720,170,480,.35)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={14:.03,15:.04,17:.06,18:.05,16:.05}.get(s,.06);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.6;a=a+g
    gm,sat,ex={14:(1.03,1.06,1.18),15:(1.06,1.10,1.14),11:(1.16,1.22,1.16),12:(1.12,1.10,1.12),13:(1.12,1.10,1.10),16:(1.42,1.30,1.02),17:(1.30,1.24,1.12),18:(1.36,1.22,1.08),10:(1.18,1.18,1.22),3:(1.34,1.16,1.08),4:(1.34,1.16,1.08),5:(1.34,1.16,1.06)}.get(s,(1.34,1.16,1.12))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<42.2:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_ in((8.14,9.93,'JANUARY'),(10.0,12.90,'EVERY SUNDAY'),(16.12,17.88,'MARCH'),(18.07,19.33,'JUNE'),(19.52,21.36,'SEPTEMBER'),(21.56,23.44,'NOVEMBER'),(26.3,28.08,"GRAN'S CUPBOARD"),(39.62,42.18,"NEW YEAR'S EVE")):chip(m_,pp(a_,b_),300,yl)
    if t>=42.5:
        p=ease((t-43.75)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([16,58,40])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((42.55,43.98,'Whose tubs are|in your cupboard?'),(44.38,99,'Just text Memopai.')):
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
