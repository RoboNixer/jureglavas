import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920;FPS=24;END=38.67;CUT=[0,2.35,4.93,8.60,11.48,13.92,14.72,15.40,17.38,20.70,22.65,26.68,28.82,30.14,31.62,34.32];OPEN=[13.92,14.72,15.40,17.38,32.41]
FZ=(0,1,4,5,6,7,8,14);LOGO=35.85
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
# from, to, lines, y, pill
PH=[(.10,1.80,["There's a snowman","living in our freezer."],1430,0),(2.40,3.55,["He's been there","since January,"],330,0),(3.60,4.80,["and that's my fault."],330,0),
(4.95,6.13,["I'd promised my son"],1500,1),(6.18,7.62,["we'd build a big one,","on Saturday."],1500,1),(7.69,8.58,["And I forgot."],1500,1),(8.74,9.55,["By Sunday,"],1440,0),(9.72,11.35,["that was all the snow","we had left."],1440,0),
(11.55,12.65,["So Leo saved him."],1440,0),(12.80,13.88,["Dressed him up, too!"],1440,0),(14.03,14.68,["For Easter,"],1440,0),(14.72,15.27,["for the summer,"],1440,0),(15.40,16.12,["for Halloween..."],1440,0),(16.27,17.32,["I thought it was sweet."],1440,0),
(17.57,18.28,["Until I moved"],1440,0),(18.30,19.05,["the peas."],1440,0),
(20.75,21.98,["They said snow","for Saturday,"],1490,1),(22.03,22.90,["and I know me."],1490,1),(23.02,24.35,["So I asked Memopai,"],1490,1),(24.39,24.95,["on WhatsApp,"],1490,1),(25.02,26.60,["to remind me","and my husband."],1490,1),(26.74,27.40,["Nine o'clock,"],1490,1),(27.42,28.70,["both our phones went."],1490,1),
(28.87,29.47,["We stayed out"],1500,1),(29.51,31.02,["till we couldn't","feel our fingers."],1500,1),(31.71,32.82,["And the freezer?"],330,0),(32.96,34.22,["It's got","a new sign."],1440,0),
(34.41,35.69,["Promised somebody","something?"],335,0),(36.00,38.02,["Let Memopai remind you,","on WhatsApp."],335,0)]
CAP=[]
for a,b,c,y,pl in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y,pl));p=e
SW=CUT[1:]+[24.45]+[o+d for o in OPEN for d in(.04,.085,.125)]+[12.80,13.05,13.30,13.55]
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
            A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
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
    t=k/FPS;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    if s==14 and t<32.41:a=sat(a,1.05)
    elif s in FZ:a=255*(np.clip(a,0,255)/255)**(1.05 if s==1 else 1.22);a=sat(a,1.22)
    elif s==2:a=sat(255*(a/255)**1.08,1.10)
    elif s==3:a=sat(255*(a/255)**.86,1.05);a=rain(a,t,.55)
    elif s in(9,10,11):a=sat(255*(a/255)**1.25,1.08)
    elif s in(12,13):a=sat(255*(a/255)**1.18,1.15);a=flakes(a,t,.55)
    elif s==15:a=sat(255*(a/255)**.92,1.08);a=flakes(a,t,.75,(225,234,255))
    if s in FZ:
        op=max([0]+[math.exp(-(t-o-.05)*2.2) for o in OPEN if t>=o+.05]) if s in(5,6,7,8,14) else 0
        if s!=14 and s!=1:a=mist(a,t,.20+.45*op,.46)
        if s==14 and t>33.2:a=mist(a,t,.22*min(1,(t-33.2)/.5),.46)
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    q=im.resize((270,480));hi=q.point(lambda v:max(0,v-170)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl=.22 if s in FZ else .16 if s in(9,10,11,12,13,2) else .45;im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.6;im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if s!=15:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff'):
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(50,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle(((W-w)/2-38,y,(W+w)/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text(((W-w)/2,y+11),tx,font=f,fill=((255,255,255) if bgc!='#ffffff' and bgc!='#ffc83d' else (24,28,44))+(int(255*a_),));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.18)*min(1,max(0,(b-t)/.12))
    for i,a_,b_,tx,y,c in((2,4.98,7.95,'LAST JANUARY',1372,'#ffffff'),(3,8.64,11.48,'SUNDAY',300,'#ffffff'),(5,14.0,14.72,'EASTER',300,'#b14be0'),(6,14.82,15.40,'JULY',300,'#ff8a1a'),(7,15.50,17.38,'OCTOBER',300,'#e8364a'),(8,17.48,18.9,'DECEMBER',300,'#1f6fd0'),(9,20.74,22.65,'THURSDAY',300,'#ffffff'),(11,26.72,28.82,'SATURDAY · 09:00',300,'#ffffff')):
        if s==i:chip(tx,pp(a_,b_),y,c)
    if s==15:
        p=ease((t-LOGO)/.45);z=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/230,0,1)[:,None,None]*.92*p;im=Image.fromarray((z*(1-m)+np.array([10,16,46])*m).astype('u1'))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(108,'ExtraBold');w=f.getlength('Memopai');x=(W-w-190)/2;lay.alpha_composite(masc,(int(x),1212+(170-masc.height)//2));d.text((x+190,1230),'Memopai',font=f,fill='#fff');f=F(46);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1398),tx,font=f,fill='#dfe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1486,(W+w)/2+44,1582),48,fill='#fff');d.text(((W-w)/2,1503),tx,font=f,fill='#14224a');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay);caps(im,t)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.84:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(END*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
