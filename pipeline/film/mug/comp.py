import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
src_=open('film.py').read();LEN=46.4;FPS=24;W,H=1080,1920
exec(next(l for l in src_.split('\n') if l.startswith('CUT=')));exec(next(l for l in src_.split('\n') if l.startswith('T_LAND')))
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1480
PH=[(.05,1.45,["My boyfriend asked me","to marry him"],Y),(1.45,2.30,["last January."],Y),(2.55,3.35,["I only found out"],Y),(3.35,4.20,["on Christmas Eve!"],Y),
(4.40,5.18,["He'd written it"],Y),(5.18,6.15,["at the bottom","of my tea."],Y),(6.52,7.85,["And I never","finish my tea!"],Y),
(8.12,8.74,["I put it down,"],Y),(8.74,9.66,["just for a second."],Y),(9.95,10.80,["In the wardrobe."],Y),(10.97,11.78,["In the fridge!"],Y),(11.97,13.05,["On the roof","of my car."],Y),
(13.25,14.75,["So Sam got me","a smaller cup."],Y),(14.98,15.95,["Then an espresso."],Y),(16.09,17.60,["In October, it was","an egg cup!"],Y),(18.05,19.15,["And I forgot","that, too."],Y),
(19.38,20.70,["Every night,","he washed it up,"],Y),(20.84,22.55,["and every morning,","he tried again."],Y),
(23.04,24.35,["When he got","to a thimble,"],Y),(24.47,25.80,["I texted Memopai,","on WhatsApp:"],Y),(25.83,26.95,["Every morning at eight,"],Y),(26.95,27.40,["remind me:"],Y),(27.40,28.45,["drink Sam's tea!"],Y),
(28.58,28.95,["Ping!"],Y),(29.60,29.95,["So I drank it."],Y),(30.10,30.85,["All of it."],Y),
(32.13,33.95,["I said, why didn't","you just ask me?"],Y),(34.15,34.60,["He said:"],Y),(34.60,35.22,["I did."],Y),(35.33,36.58,["Every single","morning."],1516),
(36.72,37.95,["So I made him","a coffee."],Y),(38.08,39.05,["He hates coffee."],Y),(39.50,41.0,["He finished it","in four seconds!"],1516)]
GOLD={'that, too.','on Christmas Eve!','of my tea.','finish my tea!','of my car.','an egg cup!','he tried again.','to a thimble,',"drink Sam's tea!",'Ping!','All of it.','I did.','morning.','in four seconds!','In the fridge!'}
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
FD=os.environ.get('FD','fr');SW=CUT[1:]+T_SW+[T_C1,T_C2,T_PING]+T_K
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
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((4,24,34),(0,0),l)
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
_wr=np.random.default_rng(3);WSP=[cv2.GaussianBlur(cv2.resize(_wr.random((9,5)).astype('f4'),(220,420),interpolation=cv2.INTER_CUBIC),(0,0),5) for _ in range(5)]
def wisp(a,t,x,y,w,h,g,sd=0,col=(255,240,222)):   # a curl of steam that rises from (x,y)
    x,y,w,h=map(int,(x,y,w,h));yy_,xx_=np.mgrid[0:h,0:w].astype('f4');v=1-yy_/h;cx=w/2+w*.16*np.sin(v*5.2-t*2.4+sd)*v;r=w*(.07+.20*v);k=np.exp(-((xx_-cx)/r)**2)*np.clip(np.sin(np.pi*np.clip(v*.96+.04,0,1)),0,1)**.8
    n=cv2.remap(np.vstack([WSP[sd%5],WSP[sd%5][::-1]]),xx_/w*219,((yy_/h*380+t*150)%820).astype('f4'),1);k=np.clip(k*(.25+1.2*n),0,1)*g;x0,y0=x-w//2,y-h;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return a
    q=k[Y0-y0:Y1-y0,X0-x0:X1-x0,None];a[Y0:Y1,X0:X1]=a[Y0:Y1,X0:X1]*(1-q)+np.array(col,'f4')*q;return a
NV=(8,40,58)
def pill(im,s,y,f,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(*NV,int(205*a)));im.paste(l,(0,0),l)
# steam: shot -> (x, y, w, h, strength, seed, from)
STEAM={2:[(470,1190,210,330,.34,0,8.1)],6:[(0,0,0,0,0,0,0)],10:[(505,820,260,520,.50,1,0)],12:[(330,790,300,460,.50,2,0)],15:[(545,1180,240,380,.42,3,0)],1:[],9:[]}
def frame(k):
    t=k/FPS+1e-4;im=srcf(k);im=im.resize((W,int(W*im.height/im.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);ph=s==11
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-165)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.03 if ph else .08;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;a=a+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.2
    gm,sat,ex=(1.04,1.06,1.12) if ph else (1.06,1.12,1.22) if s in(0,5,7,17) else (1.10,1.10,1.22) if s in(1,9,13,14,16) else (1.08,1.12,1.22) if s==8 else (1.12,1.14,1.24)
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    for (x,y,w,h,g,sd,t0) in STEAM.get(s,[]):
        if s==6:
            i=sum(t>=q for q in T_SW);x,y,w,h,g,sd,t0=(520,(1120,1175,1215,1180)[i],(200,210,170,150)[i],330,.36,i,([0]+T_SW)[i])
        if t>=t0:a=wisp(a,t,x,y,w,h,g*min(1,(t-t0)/.35),sd)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<41.2:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffd45e',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2;rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(*NV,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.18)*min(1,max(0,(b-t)/.08))
    for a_,b_,m_ in((6.30,9.85,'JANUARY'),(T_SW[0],T_SW[1],'APRIL'),(T_SW[1],T_SW[2],'JULY'),(T_SW[2],19.2,'OCTOBER'),(23.0,24.4,'DECEMBER'),(28.5,29.6,'CHRISTMAS EVE')):chip(m_,pp(a_,b_))
    if 39.48<=t<41.15:n_=min(4,1+int((t-39.48)/.24));chip(f'{n_} SECOND'+('S' if n_>1 else ''),ease((t-39.48)/.1),815)
    if t>=41.2:
        f=F(68,'ExtraBold')
        for a_,b_,q in((41.30,42.85,"So, what's going cold|at your house?"),(43.44,99,'Just text Memopai.')):
            if a_<=t<b_:
                for n_,z in enumerate(q.split('|')):y=(1400 if '|' in q else 1160)+n_*96;pill(im,z,y,f,ease((t-a_)/.12));shadowtext(im,z,y,f,'#fff',ease((t-a_)/.12))
        p=ease((t-43.15)/.30)
        if p>0:
            sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1080)/120,0,1)[:,None,None]*.95*p;im2=Image.fromarray((sh*(1-m)+np.array([6,62,70])*m).astype('u1'));im.paste(im2)
            if t>=43.44:y=1160;pill(im,'Just text Memopai.',y,f,ease((t-43.44)/.12));shadowtext(im,'Just text Memopai.',y,f,'#ffd45e',ease((t-43.44)/.12))
            lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1290+(150-ms.height)//2));d.text((x+172,1298),'Memopai',font=f,fill='#fff');f=F(48);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1440),tx,font=f,fill='#dff5f2')
            f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1512,(W+w)/2+44,1604),46,fill='#ffd45e');d.text(((W-w)/2,1527),tx,font=f,fill='#083a40');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS+1e-6)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','8M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
