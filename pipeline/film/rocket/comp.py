import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
src_=open('film.py').read();LEN=50.90;FPS=24;W,H=1080,1920
exec(next(l for l in src_.split('\n') if l.startswith('CUT=')));exec(next(l for l in src_.split('\n') if l.startswith('T_R0')));exec(next(l for l in src_.split('\n') if l.startswith('TYP=')))
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1470
PH=[(.02,.92,["My daughter put me"],Y),(.92,1.72,["in charge of","the weather."],Y),(1.90,2.74,["And I forgot!"],Y),(3.02,3.66,["It's for Rocket,"],Y),(3.66,4.30,["her snail."],Y),(4.54,5.76,["My husband does","the sunshine,"],Y),(5.98,6.72,["and I do the rain."],Y),(6.98,8.16,["Every evening, at six."],Y),
(8.38,9.74,["And Ida puts","her raincoat on,"],Y),(9.80,10.90,["so she doesn't","get wet!"],Y),(11.10,12.20,["One evening,","I was late."],Y),(12.44,13.48,["Then I was","on the phone."],Y),(13.72,14.70,["Then I just forgot."],Y),(14.94,16.16,["Ida never","said a word."],Y),(16.68,18.04,["But Rocket shut","his front door."],Y),
(18.36,19.40,["I thought: oh no!"],Y),(19.70,20.86,["But that's what","snails do!"],Y),(21.14,21.96,["When it's too dry,"],Y),(21.96,22.76,["they seal the door"],Y),(22.76,23.62,["and wait for rain."],Y),(23.90,25.16,["Some of them","wait for years!"],Y),
(25.36,26.74,["So he was only","waiting, for me."],Y),(27.40,28.24,["And so was she."],Y),(28.54,29.60,["In her raincoat."],Y),(30.18,31.60,["I'm always on my","phone anyway."],Y),(31.84,33.66,["So I texted Memopai,","on WhatsApp:"],Y),(33.84,34.66,["every evening at six,"],Y),(34.66,35.60,["rain for Rocket!"],Y),(35.96,36.50,["Ping!"],Y),
(36.66,37.40,["And it rained!"],Y),(37.56,38.36,["First one eye."],Y),(38.58,39.28,["Then the other."],Y),(39.36,40.10,["It took him"],Y),(40.10,40.92,["forty minutes","to come out."],Y),(41.16,42.34,["For him,","that's a sprint!"],Y),(42.56,44.24,["Now Ida wants","snow on Friday."],Y),(44.74,46.04,["That's Daddy's","department!"],Y)]
GOLD={'the weather.','And I forgot!','Every evening, at six.','get wet!','his front door.','wait for years!','waiting, for me.','In her raincoat.','rain for Rocket!','Ping!','And it rained!',"that's a sprint!",'snow on Friday.','department!'}
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
FD=os.environ.get('FD','fr');SW=CUT[1:]+SUB+[a for a,_ in TYP]+[T_R0,T_R1,T_PING,41.82]
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def srcf(k):
    if os.path.exists(f'{FD}/{k:04d}.jpg'):im=rd(k)
    else:
        a,b=k-1,k+1
        while a>=0 and not os.path.exists(f'{FD}/{a:04d}.jpg'):a-=1
        while b<1230 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1230 or any(a/FPS<c-1e-6<=b/FPS+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y_=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y_-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y_-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(44,16,84,int(200*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((20,4,40),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.08-.28*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            if 30.14<=t<35.70:y=306
            sz=100 if tx in('Ping!',) else 78
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.10));shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in GOLD else '#fff',a=ease((t-t0)/.10))
def frame(k):
    t=k/FPS+1e-4;im=srcf(k);im=im.resize((W,int(W*im.height/im.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);ph=s in(15,16)
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-160)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.03 if ph else .09;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;a=a+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.6
    gm,sat,ex=(1.04,1.06,1.06) if ph else (1.08,1.08,1.16) if s in(8,14) else (1.14,1.16,1.06) if s==12 else (1.10,1.14,1.18) if s in(9,10,11,12,13) else (1.16,1.22,1.12)
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat;im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<46.28:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffd45e',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2;rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(44,16,84,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.20)*min(1,max(0,(b-t)/.10))
    for a_,b_,m_ in((6.30,8.22,'18:00 ☂'),(44.6,46.2,'FRIDAY')):chip(m_.replace(' ☂',''),pp(a_,b_))
    if s in(10,11) and t>18.5:chip('DAY %d WITHOUT RAIN'%min(21,1+int((t-18.5)/5.1*21)),pp(18.5,23.66))
    if 27.5<t<30.14:chip('18:00',pp(27.5,30.10))
    if s==12:y_=int((t-23.70)/1.58*3)+1;chip('%d YEAR%s'%(y_,'' if y_==1 else 'S'),pp(23.72,25.24),300,'#ffd45e',62)
    if 37.56<=t<42.44:
        mi=0 if t<39.5 else int(round(40*min(1,(t-39.5)/1.30)));chip('18:%02d'%mi,pp(37.56,42.44),300,'#ffd45e',74)
    if t>=46.28:
        p=ease((t-48.02)/.30);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1090)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([52,18,98])*m).astype('u1'));f=F(68,'ExtraBold')
        for a_,b_,q in((46.34,47.90,"Who's waiting|for you?"),(48.10,99,'Text Memopai.')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):y=(1400 if '|' in q else 1160)+n_*96;pill(im,z,y,f,ease((t-a_)/.12));shadowtext(im,z,y,f,'#fff',ease((t-a_)/.12))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1290+(150-ms.height)//2));d.text((x+172,1298),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1440),tx,font=f,fill='#efe3ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1512,(W+w)/2+44,1604),46,fill='#ffd45e');d.text(((W-w)/2,1527),tx,font=f,fill='#2c1054');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS+1e-6)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','7800k','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
