import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
src_=open('film.py').read();LEN=47.8;FPS=24;W,H=1080,1920
exec(next(l for l in src_.split('\n') if l.startswith('CUT=')));exec(next(l for l in src_.split('\n') if l.startswith('T_R0')));exec(next(l for l in src_.split('\n') if l.startswith('TYP=')))
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1470
PH=[(.02,1.22,["There's a tortoise","in our fridge!"],Y),(1.58,2.24,["Between the butter"],Y),(2.24,2.95,["and the beans."],Y),(3.25,4.33,["And he's meant","to be in there."],Y),
(4.61,5.20,["That's Clive,"],Y),(5.20,6.22,["my gran's tortoise."],Y),(6.53,7.52,["They sleep","all winter,"],Y),(7.60,8.45,["and lots of owners"],Y),(8.45,9.62,["really do","use a fridge."],Y),(9.92,10.54,["It's cold,"],Y),(10.59,11.12,["it's dark,"],Y),(11.12,12.22,["and nobody","bothers you."],Y),
(12.48,13.46,["I just had","to wake him up,"],Y),(13.60,14.52,["on the 1st of March."],Y),(14.79,15.44,["On the second,"],Y),(15.44,16.60,["somebody ate","our lettuce."],Y),(16.91,17.84,["I blamed","my husband,"],Y),(17.84,18.75,["and he blamed me!"],Y),(19.05,19.66,["On the third,"],Y),(19.66,20.80,["there were footprints","in the butter."],Y),
(21.12,21.92,["And there he was."],Y),(21.92,22.56,["Top shelf!"],Y),(22.86,24.05,["He looked at me"],Y),(24.05,25.00,["as if I was letting","the cold out."],Y),(25.30,26.98,["Gran had written","the date on his box."],Y),(27.36,28.42,["So it was","in the fridge."],Y),(28.79,29.60,["In the dark."],Y),
(29.97,30.52,["So next time,"],Y),(30.52,31.53,["before I shut","the door,"],Y),(31.60,33.32,["I texted Memopai,","on WhatsApp:"],Y),(33.42,34.48,["1st of March at 9,"],Y),(34.48,35.38,["remind me and Gran:"],Y),(35.38,36.16,["wake up Clive!"],Y),
(36.86,37.46,["A warm bath,"],Y),(37.46,38.08,["one strawberry,"],Y),(38.08,38.90,["and Gran!"],Y),(39.03,39.96,["Now he's","back in there."],Y),(40.28,40.98,["Between the butter"],Y),(40.98,41.68,["and the beans."],Y)]
GOLD={'in our fridge!','to be in there.','use a fridge.','on the 1st of March.','our lettuce.','and he blamed me!','in the butter.','Top shelf!','the cold out.','In the dark.','wake up Clive!','Ping!','and Gran!','and the beans.'}
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
FD=os.environ.get('FD','fr');SW=CUT[1:]+SUB+[a for a,_ in TYP]+[T_R0,T_R1,T_PING,10.86,11.24,12.14]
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
        while b<1148 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1148 or any(a/FPS<c-1e-6<=b/FPS+1e-6 for c in SW):im=rd(a)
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
            if 31.55<=t<36.82:y=306
            sz=100 if tx in('Ping!','Top shelf!') else 78
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.10));shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in GOLD else '#fff',a=ease((t-t0)/.10))
MK=lambda s:ImageFont.truetype('fredoka.ttf',s)
def zzz(im,t,x,y):
    for i in range(3):
        q=((t*.55+i/3)%1);s=int(44+54*q);l=Image.new('RGBA',(160,160));d=ImageDraw.Draw(l);d.text((80,80),'z',font=MK(s),fill=(255,255,255,int(255*math.sin(math.pi*q)**.6)),anchor='mm',stroke_width=5,stroke_fill=(24,40,110,int(225*math.sin(math.pi*q)**.6)));l=l.rotate(12*math.sin(q*6+i));im.paste(l,(int(x+70*q+22*math.sin(q*7+i)-80),int(y-190*q-80)),l)
def bubble(im,tx,x,y,dx,a):
    if a<=.30:return
    f=MK(72);w=f.getlength(tx)+84;h=128;k=max(.05,a);l=Image.new('RGBA',(int(w)+80,h+120));d=ImageDraw.Draw(l);X0=40;cx=X0+w/2+(dx if abs(dx)<w/2-50 else math.copysign(w/2-50,dx))*.8
    d.polygon([(cx-26,h-8+10),(cx+26,h-8+10),(cx+(18 if dx>0 else -18),h+64)],fill=(255,255,255,255));d.rounded_rectangle((X0,10,X0+w,10+h),60,fill=(255,255,255,255));d.text((X0+w/2,10+h/2),tx,font=f,fill=(30,18,60,255),anchor='mm')
    g=Image.new('RGBA',l.size,(30,18,60,0));g.putalpha(l.getchannel('A').point(lambda q:int(q*.45)));g=g.filter(ImageFilter.GaussianBlur(9));g.alpha_composite(l);l=g
    l=l.resize((max(1,int(l.width*k)),max(1,int(l.height*k))),Image.LANCZOS);im.paste(l,(int(x-l.width/2),int(y-l.height/2)),l)
def frame(k):
    t=k/FPS+1e-4;im=srcf(k);im=im.resize((W,int(W*im.height/im.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);ph=s in(16,17)
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-160)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.03 if ph else .09;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;a=a+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.6
    gm,sat,ex=(1.04,1.08,1.06) if ph else (1.02,1.10,1.30) if s==20 else (1.06,1.12,1.16) if s==18 else (1.26,1.34,1.07)
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat;im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<41.90:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffd45e',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2;rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(44,16,84,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.20)*min(1,max(0,(b-t)/.10))
    for a_,b_,m_ in((8.05,9.80,'REALLY TRUE'),(13.55,14.64,'1 MARCH'),(14.76,18.90,'2 MARCH'),(19.0,24.15,'3 MARCH'),(36.86,38.92,'1 MARCH'),(39.10,41.60,'TODAY'),(30.0,31.50,'NEXT WINTER')):chip(m_,pp(a_,b_))
    if t>9.90 and t<10.52:chip('5 °C',pp(9.9,10.5))
    if s==3:zzz(im,t,700,640)
    if s==4:zzz(im,t,800,560)
    if s==16 and t<31.3:zzz(im,t,690,700)
    for a_,b_,tx,x,y,dx in((17.42,18.90,'You!',750,560,120),(18.05,18.90,'You!',320,560,-120),(24.22,25.10,'Door!',640,610,40),(36.34,36.82,'Ping!',300,470,80),(42.95,46.80,'Is it March yet?',560,455,-10)):
        if a_<=t<b_:bubble(im,tx,x,y,dx,ease((t-a_)/.16)*min(1,(b_-t)/.08))
    if t>=41.90:
        p=ease((t-44.45)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-930)/150,0,1)[:,None,None]*.93*p;im=Image.fromarray((sh*(1-m)+np.array([52,18,98])*m).astype('u1'));f=F(74,'ExtraBold')
        for a_,b_,q in((42.15,44.34,"So don't leave the note|in the fridge."),(44.52,99,'Text Memopai!')):
            if a_<=t<b_:
                f=F(64 if '|' in q else 74,'ExtraBold')
                for n_,z in enumerate(q.split('|')):y=(1380 if '|' in q else 1130)+n_*90;pill(im,z,y,f,ease((t-a_)/.12));shadowtext(im,z,y,f,'#ffd45e' if z=='in the fridge.' else '#fff',ease((t-a_)/.12))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1270+(150-ms.height)//2));d.text((x+172,1278),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1420),tx,font=f,fill='#efe3ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1496,(W+w)/2+44,1588),46,fill='#ffd45e');d.text(((W-w)/2,1511),tx,font=f,fill='#2c1054');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS+1e-6)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','7800k','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
