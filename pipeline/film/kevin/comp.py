import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=40.4;CUT=[0,4.52,6.38,9.30,11.98,13.62,16.62,19.75,23.15,25.10,26.42,28.55,31.95,35.25]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(0,2.10,["My son had","a pet cricket","called Kevin."],Y),(2.34,4.10,["For seven months,","he fed him lettuce."],Y),(4.62,6.20,["Kevin was","our smoke alarm."],Y),
(6.46,7.90,["He chirped,","so he got a house."],Y),(8.12,9.25,["Then a","swimming pool!"],Y),(9.36,11.85,["At three","in the morning,","I always remembered","the battery."],Y),(12.02,12.80,["At the shop?"],Y),(13.02,13.60,["Never."],Y),
(13.69,16.45,["But Kevin's the one","who wakes us up","if there's a fire."],1260),(16.90,19.20,["And all that time,","he'd been asking","for help."],Y),
(19.79,22.18,["So I texted Memopai","right then,","on WhatsApp:"],Y),(22.30,23.14,["remind me at five."],Y),(23.56,25.05,["And at five,","I was in the shop!"],Y),
(25.15,26.25,["Now he's quiet."],Y),(26.42,29.00,["And on the first","of every month,","it reminds me","to test him."],Y),(29.16,31.70,["My son","presses the button,","and Kevin sings!"],Y),
(31.96,33.70,["His next concert's","on Friday."],Y),(34.18,36.28,["I just don't know","who keeps eating","the lettuce!"],Y),
(36.40,37.86,["Something beeping","at your house?"],1060),(38.06,39.95,["Text Memopai,","on WhatsApp."],1060)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
SW=CUT[1:]+[7.33,8.10,8.63,21.90]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):
    if 28.55<=k/FPS<31.95-1e-6:
        def g(h):
            q=k
            while not os.path.exists(f'{FD}/{q:04d}{h}.jpg'):q-=1
            return Image.open(f'{FD}/{q:04d}{h}.jpg')
        im=Image.new('RGB',(W,H),'#fff');im.paste(g('a').resize((1080,840),Image.LANCZOS),(0,0));im.paste(g('b').resize((1080,1080),Image.LANCZOS),(0,840));ImageDraw.Draw(im).rectangle((0,834,W,845),fill='#fff');return im
    return srcg(k)
def srcg(k):   # rendered frame, or a motion-compensated in-between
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
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(74,12,46,int(225*a)));im.paste(l,(0,0),l)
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
            if not 13.62<=t<19.75:pill(im,tx,y,F(sz),1 if t0<.1 else ease((t-t0)/.12))
            shadowtext(im,tx,y,F(sz),a=1 if t0<.1 else ease((t-t0)/.12))
BX=(545,880,855,1290)
CHP=[(.10,800,470,92,-8),(4.60,790,560,104,-10),(6.45,745,470,84,-8),(14.3,760,560,70,-8),(18.15,780,520,96,-10),(19.0,300,560,96,10)]+[(28.55+.5*i,(800,280)[i%2],(450,600,525)[i%3],70,(-9,9)[i%2]) for i in range(7)]
def frame(k):
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=[.06,.05,.06,.20,.05,.30,.34,.06,.06,.05,.05,.05,.06,.06][s];im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*3.0;a=a+g
    gm,sat,ex=[(1.34,1.22,1.05),(1.38,1.22,1.05),(1.34,1.22,1.05),(1.02,1.18,1.12),(1.30,1.20,1.06),(.80,1.12,1.15),(.90,1.12,1.10),(1.12,1.14,1.12),(1.25,1.20,1.08),(1.38,1.22,1.05),(1.22,1.16,1.08),(1.34,1.22,1.05),(1.32,1.22,1.05),(1.30,1.22,1.06)][s]
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<36.3:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+11),tx,font=f,fill=(74,12,46,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    if s==0:chip('LAST YEAR',pp(.62,2.6),285,'#ffffff')
    if s==2:chip(('MAY','JUNE','JULY','NOVEMBER')[0 if t<7.33 else 1 if t<8.10 else 2 if t<8.63 else 3],1,285,'#ffd45e')
    if s==4:
        chip('17:00, THE SHOP',pp(12.02,13.62),285,'#ffffff')
        p=ease((t-12.45)/.25)
        if p>0:
            l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);x0,y0,x1,y1=BX;per=[(x0+u,y0) for u in range(0,x1-x0,8)]+[(x1,y0+u) for u in range(0,y1-y0,8)]+[(x1-u,y1) for u in range(0,x1-x0,8)]+[(x0,y1-u) for u in range(0,y1-y0,8)]
            for z,(X,Y_) in enumerate(per):
                if (z+int(t*10))%7<4:d.ellipse((X-7,Y_-7,X+7,Y_+7),fill=(255,255,255,int(255*p)))
            f=F(68,'ExtraBold')
            for z,tx in enumerate(('no','battery')):d.text(((x0+x1-f.getlength(tx))/2,(y0+y1)/2-84+z*76),tx,font=f,fill=(255,255,255,int(255*p)),stroke_width=6,stroke_fill=(90,10,20,int(255*p)))
            im.paste(l,(0,0),l)
    if s==6:chip('LOW BATTERY',pp(18.12,19.72),285,'#ff4a3c')
    if s==7:chip('MONDAY, 03:01',pp(19.8,23.15),285,'#ffd45e')
    if s==11:
        n=min(11,int((t-28.55)/3.40*12));M=('JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER')
        chip('LAST YEAR',pp(28.58,32.2),285);chip('THIS YEAR: 1 '+M[n],pp(28.58,32.2),868,'#7fdc4e',46)
    for t0,x,y,sz,an in CHP:   # chirp!
        u=t-t0
        if 0<=u<.42:
            f=F(int(sz*(.8+.2*ease(u/.08))),'ExtraBold');l=Image.new('RGBA',(700,300));d=ImageDraw.Draw(l);q=min(1,(.42-u)/.12);tx='chirp!';d.text((350-f.getlength(tx)/2,110),tx,font=f,fill=(255,255,255,int(255*q)),stroke_width=9,stroke_fill=(214,32,44,int(255*q)));l=l.rotate(an,resample=Image.BICUBIC);im.paste(l,(x-350,y-150),l)
    if t>=36.3:
        p=ease((t-37.55)/.45);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-990)/200,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([84,14,54])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#ffe3ee')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#ffd45e');d.text(((W-w)/2,1503),tx,font=f,fill='#4a0c2e');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
        caps(im,t)
    return im
FR=sorted(glob.glob('fr/*.jpg'))
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
