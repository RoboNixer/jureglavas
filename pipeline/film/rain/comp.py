import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
src_=open('film.py').read();LEN=46.0;FPS=24;W,H=1080,1920
exec(next(l for l in src_.split('\n') if l.startswith('CUT=')));exec(next(l for l in src_.split('\n') if l.startswith('T_R1')))
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1470
# (from, to, lines, y)
PH=[(.02,1.45,["It's been raining"],Y),(1.45,2.62,["in my neighbour's","living room"],Y),(2.62,2.74,["living room"],Y),(1.98,1.99,[""],Y)]
PH=[(.02,.95,["It's been raining"],Y),(.95,1.85,["in my neighbour's","living room"],Y),(1.85,2.66,["for a whole year."],Y),(2.88,4.02,["She's got an","umbrella up!"],Y),(4.36,5.50,["And it's coming","from my bath."],Y),
(5.68,6.60,["She never complains,"],430),(6.60,7.72,["she just sends","me notes."],430),(8.00,9.00,["Bit of a drip, dear!"],Y),(9.22,10.50,["I've popped a","teacup under it."],Y),
(10.74,12.24,["By April, her ferns","had moved in."],Y),(12.52,13.98,["By July, she'd","bought wellies."],Y),(14.26,15.06,["And in October:"],Y),(15.06,15.84,["we've got a frog!"],Y),
(16.15,17.50,["And I did mean to","ring a plumber!"],Y),(17.80,19.10,["But one drip","a second is"],Y),(19.10,20.62,["a hundred and eighty","showers a year."],Y),(21.17,22.20,["All of them","on Pearl."],Y),
(22.51,24.34,["So I texted Memopai,","on WhatsApp:"],Y),(24.40,25.35,["Monday at nine,","remind me,"],Y),(25.35,26.34,["ring a plumber!"],Y),(26.60,27.02,["Ping!"],Y),(27.26,28.16,["Fixed by lunch."],Y),
(28.93,30.16,["Then came","one more note."],Y),(30.46,32.02,["It's ever so","quiet now, dear."],Y),(32.32,34.05,["The frog keeps looking","at the ceiling."],Y),
(34.79,36.24,["So now I've got","a new reminder."],Y),(36.47,37.45,["Sundays at eleven:"],Y),(37.50,38.62,["take Pearl","some rain!"],Y),
(39.15,40.10,["And this morning,","she wrote:"],Y),(40.10,40.95,["Happy New Year!"],Y),(41.18,42.10,["There's two of","them now."],Y)]
GOLD={'for a whole year.','from my bath.','umbrella up!',"we've got a frog!",'a hundred and eighty','showers a year.','on Pearl.','ring a plumber!','Ping!','some rain!','them now.','at the ceiling.'}
PH=[(a,b,c,1522 if(14<a<15.9 or 30<a<34.1 or 39<a<42.2) else y) for a,b,c,y in PH]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
FD=os.environ.get('FD','fr');SW=CUT[1:]+SUB+[T_R1,T_PING,T_P2,35.55]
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
        while b<1200 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1200 or any(a/FPS<c-1e-6<=b/FPS+1e-6 for c in SW):im=rd(a)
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
            sz=100 if tx in('Ping!',) else 78
            while F(sz).getlength(tx)>745:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.10));shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in GOLD else '#fff',a=ease((t-t0)/.10))
def frame(k):
    t=k/FPS+1e-4;im=srcf(k);im=im.resize((W,int(W*im.height/im.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);ph=s in(12,16) or s==11 and t<25.3
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-160)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.03 if ph else .09;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;a=a+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.6
    gm,sat,ex=(1.04,1.06,1.06) if ph else (1.05,1.00,1.14) if s in(14,15) else (1.10,1.12,1.22) if s in(2,8,11,13) else (1.10,1.12,1.24)
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat;im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<42.3:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffd45e',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2;rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(44,16,84,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.20)*min(1,max(0,(b-t)/.10))
    for a_,b_,m_ in((4.24,5.50,'UPSTAIRS: MY BATH'),(16.0,17.62,'UPSTAIRS'),(5.60,9.12,'JANUARY'),(10.62,12.36,'APRIL'),(12.40,14.10,'JULY'),(14.14,15.96,'OCTOBER'),(28.66,34.38,'TUESDAY'),(39.06,42.2,"NEW YEAR'S DAY")):chip(m_,pp(a_,b_))
    chip('SUNDAYS: PEARL & ME',pp(37.6,39.0),1330)
    if 17.95<=t<21.0:   # the showers add up
        u=min(1,max(0,(t-18.05)/1.75));n=max(1,int(round(180*u**1.6)));al=ease((t-17.95)/.15);j=1+.10*math.exp(-max(0,t-19.8)*9)*(t>19.8);f=F(int(230*j),'ExtraBold');l=Image.new('L',(W,H),0);d=ImageDraw.Draw(l);d.text((W/2,1130),str(n),font=f,fill=int(255*al),anchor='mm',stroke_width=9,stroke_fill=int(255*al));l2=l.filter(ImageFilter.GaussianBlur(14));im.paste((44,16,84),(0,0),l2);im.paste((44,16,84),(0,0),l);ImageDraw.Draw(im).text((W/2,1130),str(n),font=f,fill='#ffd45e',anchor='mm')
        f=F(72,'ExtraBold');tx='SHOWERS A YEAR' if t>19.8 else 'SHOWERS';l=Image.new('L',(W,H),0);ImageDraw.Draw(l).text((W/2,1290),tx,font=f,fill=int(255*al),anchor='mm',stroke_width=8,stroke_fill=int(255*al));im.paste((44,16,84),(0,0),l.filter(ImageFilter.GaussianBlur(3)));ImageDraw.Draw(im).text((W/2,1290),tx,font=f,fill='#fff',anchor='mm')
    if t>=42.3:
        p=ease((t-44.30)/.30);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1090)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([52,18,98])*m).astype('u1'));f=F(68,'ExtraBold')
        for a_,b_,q in((42.46,44.20,"What have you been|meaning to fix?"),(44.40,99,'Just text Memopai.')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):y=(1400 if '|' in q else 1160)+n_*96;pill(im,z,y,f,ease((t-a_)/.12));shadowtext(im,z,y,f,'#fff',ease((t-a_)/.12))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1290+(150-ms.height)//2));d.text((x+172,1298),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1440),tx,font=f,fill='#efe3ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1512,(W+w)/2+44,1604),46,fill='#ffd45e');d.text(((W-w)/2,1527),tx,font=f,fill='#2c1054');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS+1e-6)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
