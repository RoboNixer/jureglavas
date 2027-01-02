import math,json,os,sys,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageColor
W,H=1080,1920;FPS=24;LEN=17.0;FD=os.environ.get('FD','fr')
T_TURN=2.55;T_PH=4.42;T_HALL=9.05;T_PING=10.06;T_GRAB=10.58;T_SAT=11.05;T_END=12.98
exec(open('keys.py').read());T_K=[5.25+.105*i for i in range(len(KT))];T_C1=T_K[-1]+.22;T_C3=T_C1+.40;T_C2=T_C1+.95
SW=[T_PH,T_HALL,T_PING,T_SAT]
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
_fc={}
def F(s,w='ExtraBold'):
    if (s,w) not in _fc:_fc[(s,w)]=ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
    return _fc[(s,w)]
CAM=json.load(open('cam.json'));masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox())
_c={}
def rd(i):
    if i not in _c:
        if len(_c)>6:_c.clear()
        _c[i]=cv2.imread(f'{FD}/{i:04d}.jpg')
    return _c[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);ok=lambda k:os.path.exists(f'{FD}/{k:04d}.jpg');NF=int(LEN*FPS)
def src(k):
    if ok(k):return rd(k)
    a,b=k-1,k+1
    while a>=0 and not ok(a):a-=1
    while b<NF and not ok(b):b+=1
    if a<0:return rd(b)
    if b>=NF or any(a/FPS<c-1e-6<=b/FPS+1e-6 for c in SW):return rd(a)
    A,B=rd(a),rd(b);u=(k-a)/(b-a);ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
    return cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
ease=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def proj(k,p):
    m,l=np.array(CAM[k][:4]),CAM[k][4];q=np.linalg.inv(m)@np.array([*p,1.0]);s=l/36*H
    return None if q[2]>-.05 else (W/2+q[0]/-q[2]*s,H/2-q[1]/-q[2]*s)
yy,xx=np.mgrid[0:H,0:W].astype('f4');VG=(1.06-.34*np.clip(((xx-W/2)/(W*.80))**2+((yy-H*.52)/(H*.74))**2,0,1))[...,None];TOPS=np.clip((620-yy)/520,0,1)[...,None]**1.1
rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
# rain in four depths, drops that burst on the ground
_r=np.random.default_rng(7);RL=[(_r.uniform(-100,1180,n),_r.uniform(0,2300,n),_r.uniform(.8,1.25,n),L,v,w,o,b) for n,L,v,w,o,b in((420,34,2300,1,.24,.6),(240,62,3000,1,.30,.8),(90,120,3900,2,.34,1.4),(16,260,5200,4,.28,4))]
SPL=[(_r.uniform(0,1080),_r.uniform(1130,1900),_r.uniform(0,1)) for _ in range(90)]
def rain(a,t,g=1.0,ground=True):
    for x,y,k,L,v,w,o,b in RL:
        l=np.zeros((H//2,W//2),'f4');Y=(y+v*k*t)%2300-180;X=x-.10*(Y)+60
        for i in range(len(x)):cv2.line(l,(int(X[i]/2*8),int(Y[i]/2*8)),(int((X[i]-.10*L)/2*8),int((Y[i]+L)/2*8)),float(k[i]),w,cv2.LINE_AA,3)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),b),(W,H))[...,None]*o*g;a=a*(1-l)+np.array([214,226,240],'f4')*l
    if ground:
        l=np.zeros((H,W),'f4')
        for x,y,p in SPL:
            u=(t*2.4+p)%1;n=int(t*2.4+p);X=(x+n*373)%1080;Y=1130+(y-1130+n*197)%770;s=.35+.9*(Y-1130)/770
            cv2.ellipse(l,(int(X),int(Y)),(int(26*u*s)+1,int(8*u*s)+1),0,0,360,float((1-u)*.9),1,cv2.LINE_AA)
            for d in(-1,0,1):cv2.circle(l,(int(X+d*20*u*s),int(Y-(34*u-44*u*u)*s)),max(1,int(2.1*s)),float(1-u),-1,cv2.LINE_AA)
        a=a+l[...,None]*np.array([150,160,172],'f4')*.55*g
    return a
_ui={}
def ui(n):
    if n not in _ui:_ui[n]=cv2.imread(n+'.png')[...,::-1].astype('f4')
    return _ui[n]
def screen(a,k,t):
    cr=CAM[k][5];n=CAM[k][6]
    if not cr:return a
    q=k
    while q>0 and not os.path.exists(f'{FD}/{q:04d}m.jpg'):q-=1
    if not os.path.exists(f'{FD}/{q:04d}m.jpg'):return a
    m=cv2.imread(f'{FD}/{q:04d}m.jpg').astype('f4');m=np.clip((np.minimum(m[...,0],m[...,2])-m[...,1]-70)/90,0,1)
    if q!=k and CAM[q][5]:M0=cv2.getPerspectiveTransform(np.array([(x*m.shape[1],y*m.shape[0]) for x,y in CAM[q][5]],'f4'),np.array([(x*m.shape[1],y*m.shape[0]) for x,y in cr],'f4'));m=cv2.warpPerspective(m,M0,(m.shape[1],m.shape[0]))
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC);m=np.clip((cv2.GaussianBlur(m,(0,0),1.6)-.35)/.35,0,1)
    U=ui(n);h_,w_=U.shape[:2];D=np.array([(x*W,y*H) for x,y in cr],'f4');sc=np.linalg.norm(D[1]-D[0])/w_
    if sc<.7:U=cv2.GaussianBlur(U,(0,0),.42/sc)
    M=cv2.getPerspectiveTransform(np.array([(0,0),(w_,0),(w_,h_),(0,h_)],'f4'),D);X=cv2.warpPerspective(U,M,(W,H),flags=cv2.INTER_LINEAR);V_=cv2.warpPerspective(np.ones((h_,w_),'f4'),M,(W,H));m=(m*V_)[...,None]
    X=X*np.array([.985,.98,.955],'f4')*(.93 if t<T_HALL else .97);X=X+(12-X*.03);return a*(1-m)+X*m
def noise2(w,h,s,seed):r=np.random.default_rng(seed);o=sum(cv2.resize(r.random((max(2,h//(s>>i))+2,max(2,w//(s>>i))+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*.55**i for i in range(4));return (o-o.min())/(o.max()-o.min())
FN=[noise2(256,1024,64,i) for i in(1,2,3)]
def flames(a,k,t):   # burning logs: noise that rises, shaped like tongues, coloured by heat
    c=proj(k,(0,-1.55,.10));c2=proj(k,(0,-1.55,1.0))
    if not c or not c2:return a
    s=abs(c[1]-c2[1]);w,h=int(s*.74),int(s*.92)
    if w<8:return a
    yy_,xx_=np.mgrid[0:256,0:256].astype('f4');v=1-yy_/255;x=(xx_/255-.5)*2
    def smp(N_,sp,sx,o):return cv2.remap(N_,((xx_*sx+o*37+18*np.sin(v*6+t*3+o))%255).astype('f4'),((yy_*1.5+t*sp+o*171)%1000).astype('f4'),1,borderMode=4)
    n=.60*smp(FN[0],560,1.0,0)+.40*smp(FN[1],860,1.7,1);n2=smp(FN[2],700,1.3,2);x2=x+.20*(n2-.5)*v*2.2
    body=(np.exp(-(x2/.24)**2)+.72*np.exp(-((x2+.36)/.17)**2)*np.clip(1-v*1.7,0,1)+.78*np.exp(-((x2-.34)/.18)**2)*np.clip(1-v*1.45,0,1))*(1-v)**.5*1.12;f=np.clip(body-(.92*n*(.42+v*1.15)),0,1);f=np.clip(f*2.1,0,1)*np.clip(v/.05,0,1)
    R=np.clip(f*2.4,0,1);G=np.clip(f*1.35-.22,0,1)**1.35;B=np.clip(f*1.5-1.02,0,1)**1.4;im=np.stack([R*255,G*235,B*190],-1);im=cv2.resize(im,(w,h));al=cv2.resize(np.clip(f*2.2,0,1),(w,h))[...,None]*.90;X,Y=int(c[0]-w/2),int(c[1]-h+s*.02);x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+w),min(H,Y+h)
    if x1<=x0 or y1<=y0:return a
    i=im[y0-Y:y1-Y,x0-X:x1-X];l=al[y0-Y:y1-Y,x0-X:x1-X];a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-l*.75)+i*l*1.15;return a
def txt(lay,s,x,y,f,fill,a,anchor='mm',sh=170,blur=14):
    l=Image.new('L',lay.size,0);ImageDraw.Draw(l).text((x,y+4),s,font=f,fill=int(sh*a),anchor=anchor,stroke_width=3,stroke_fill=int(sh*a));l=l.filter(ImageFilter.GaussianBlur(blur));lay.paste((4,10,20),(0,0),l);l=Image.new('L',lay.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a),anchor=anchor);lay.paste(fill,(0,0),l)
HD=[(.0,2.42,["Tom forgot","the tent"],"four friends, zero tents"),(2.50,4.95,["“Tom, just text","Memopai!”"],"the reminder assistant in your WhatsApp"),(5.05,9.0,["Text it","like a friend"],"Memopai remembers it for you"),(9.08,10.02,["Friday, 16:59"],"Tom is packing"),(10.06,11.0,["Ping! The tent!"],"right when he needs it"),(11.10,13.0,["Saturday:","we've got a tent"],"four friends, one tent"),(13.06,14.52,["Always forgetting","something?"],"")]
STEP=[(0,2.5,0),(2.5,9.05,1),(9.05,13.0,2)]
def hud(im,t):
    if t>=13.0:return
    x0,y=212,318;ms=masc.resize((58,int(58*masc.height/masc.width)),Image.LANCZOS);im.paste(ms,(x0,y-ms.height//2),ms);txt(im,'Memopai',x0+72,y,F(42),'#ffffff',1,'lm')
    lay=Image.new('RGBA',im.size);d=ImageDraw.Draw(lay)
    for k,(a,b,_) in enumerate(STEP):
        X=x0+290+k*124;u=min(1,max(0,(t-a)/(b-a)));d.rounded_rectangle((X,y-7,X+112,y+7),7,fill=(255,255,255,95))
        if u>0:d.rounded_rectangle((X,y-7,X+max(14,112*u),y+7),7,fill=(*ImageColor.getrgb(('#ff6a5a','#ffd45e','#7ae07a')[k]),255))
    im.paste(lay,(0,0),lay)
def headline(im,t):
    for a,b,L,sub in HD:
        if a<=t<b:
            p=1 if a==0 else ease((t-a)/.18);q=min(1,(b-t)/.10);A=p*q;f=F(96 if max(F(96).getlength(z) for z in L)<770 else 84);y=430
            for i,z in enumerate(L):txt(im,z,W/2,y+i*100+(1-p)*18,f,'#ffffff',A)
            if sub:txt(im,sub,W/2,y+len(L)*100-16+(1-p)*18,F(42,'Bold'),'#ffe9b8',A,sh=200,blur=9)
def outline(im,k,t):   # the tent that should have been here
    a=ease((t-.25)/.35)*min(1,max(0,(2.55-t)/.15))
    if a<=0:return
    y0,y1,w,h=1.0,2.4,2.1,2.72;P=[(-w,y0,0),(0,y0,h),(w,y0,0),(-w,y0,0)];B=[((0,y0,h),(0,y1,h)),((0,y1,h),(w,y1,.0)),((w,y0,0),(w,y1,0))];S=[(P[i],P[i+1]) for i in range(2)]+B;l=np.zeros((H,W),'f4')
    for s0,s1 in S:
        A,C=np.array(proj(k,s0)),np.array(proj(k,s1));L=np.linalg.norm(C-A);n=max(1,int(L/36));o=(t*1.2)%1
        for i in range(-1,n+1):
            u0,u1=(i+o)/n,(i+o+.58)/n;u0,u1=max(0,u0),min(1,u1)
            if u1>u0:cv2.line(l,tuple(int(q*8) for q in A+(C-A)*u0),tuple(int(q*8) for q in A+(C-A)*u1),1.0,7,cv2.LINE_AA,3)
    cut=proj(k,(0,0,1.90))[1];l*=np.clip((cut+40-yy)/110,0,1);g=cv2.GaussianBlur(l,(0,0),9);im_=np.asarray(im,'f4');m=(np.clip(l,0,1)*a)[...,None];im_=im_*(1-g[...,None]*.25*a);im_=im_*(1-m)+np.array([255,255,255],'f4')*m;im.paste(Image.fromarray(np.clip(im_,0,255).astype('u1')))
    c=proj(k,(0,y0,2.18));txt(im,'?',c[0],c[1],F(int(120*back(min(1,(t-.35)/.3)) if t>.36 else 1)),'#ffffff',a)
def bubble(im,tx,cx,cy,a,life,dx,dy,sz=64):
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.14*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(sz*k)+1);bw,bh=int(f.getlength(tx)+80),int(sz*1.8*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.polygon([(cx-30*k,cy+bh*.3),(cx+30*k,cy+bh*.3),(cx+dx*k,cy+dy*k)],fill=(255,255,255,252));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(bh*.48),fill=(255,255,255,252));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.45));im.paste((8,14,24),(0,8),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#14304a',anchor='mm')
def frame(k):
    t=k/FPS+1e-4;s=src(k)[...,::-1];im=Image.fromarray(s).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2));r=t<T_HALL;h=T_HALL<=t<T_SAT
    a=np.asarray(im,'f4');ph=float(t>=T_PH) if r else 0
    ex,gm,sat,wb=(1.20,1.16,1.16,(.98,1.0,1.04)) if r else (1.20,1.10,1.16,(1.03,1,.96)) if h else (1.26,1.12,1.26,(1.03,1.0,.97))
    if r and ph:ex=1.30;sat=1.10
    a=255*np.clip(a*ex/255,0,1)**gm*np.array(wb,'f4');l=a.mean(2,keepdims=True);a=l+(a-l)*sat;a=255*(1-np.exp(-np.clip(a,0,None)/255*1.75))/(1-math.exp(-1.75))*.55+a*.45
    if T_SAT<=t<13.6:b0=a.copy();a=flames(a,k,t);fz=min(1,max(0,(13.55-t)/.5));a=b0*(1-fz)+a*fz
    # glow: bright things bleed light
    sm=cv2.resize(np.clip(a,0,255),(270,480));hi=np.clip(sm-(212 if not r else 225),0,255)*(1.5 if not r and not h else .5);g1=cv2.GaussianBlur(hi,(0,0),5);g2=cv2.GaussianBlur(hi,(0,0),22);a=a+cv2.resize(g1,(W,H))*.55+cv2.resize(g2,(W,H))*(.75 if not r and not h else .2)*np.array([1.0,.72,.45],'f4')
    if r:
        g=(1-.35*ph) if t<T_PH else .30;a=rain(a,t,g,ground=t<3.1)
        if .95<t<1.35 or 1.0<t<1.12:a=a*(1+.55*math.exp(-((t-1.02)/.05)**2)+.35*math.exp(-((t-1.2)/.07)**2))
    if T_PH<=t<T_SAT:
        b_=a;a=screen(a,k,t)
    a=a*(1-.34*TOPS*(1 if not(h) else 1.25))*VG+np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.0;im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    if t<2.5:
        q=proj(k,(.22,-.22,1.84));bubble(im,'Oops...',q[0]+90,q[1]-62,t-.45,1.85,-60,95)
    if r and 2.5<t<3.9:
        for tx,p,dx,T0 in(('TOM!',(-.64,.02,1.86),20,2.58),('TOM!!',(.72,.12,1.84),-20,2.74)):
            q=proj(k,p)
            if q and -400<q[0]<1480:bubble(im,tx,min(860,max(220,q[0])),max(700,q[1]-60),t-T0,1.05,dx,100)
    hud(im,t);headline(im,t)
    if t>=13.0:
        p=ease((t-14.45)/.35);sh=np.asarray(im,'f4');m=(np.clip((yy-1180)/260,0,1)[...,None]*.86*ease((t-13)/.5));im=Image.fromarray((sh*(1-m)+np.array([6,16,26],'f4')*m).astype('u1'));q=ease((t-13.1)/.35)
        if t>=14.55:txt(im,'Just text',W/2,430,F(96),'#ffffff',p);txt(im,'Memopai!',W/2,530,F(104),'#ffd45e',p)
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(112);w=f.getlength('Memopai');ms=masc.resize((150,int(150*masc.height/masc.width)),Image.LANCZOS);x=(W-w-172)/2;lay.alpha_composite(ms,(int(x),1352+(140-ms.height)//2));d.text((x+172,1422),'Memopai',font=f,fill='#fff',anchor='lm');d.text((W/2,1512),'Reminders in your WhatsApp',font=F(44,'Bold'),fill='#dfe9f5',anchor='mm');f=F(50);w=f.getlength('memopai.com');z=1+.03*math.sin(max(0,t-14.5)*6)*(t>14.5);d.rounded_rectangle((W/2-(w/2+46)*z,1596-44*z,W/2+(w/2+46)*z,1596+44*z),47,fill='#ffd45e');d.text((W/2,1596),'memopai.com',font=f,fill='#14202e',anchor='mm');lay.putalpha(lay.getchannel('A').point(lambda v:int(v*q)));im.paste(lay,(0,int(26*(1-q))),lay)
    return im
if __name__=='__main__' and not os.environ.get('CS'):
    if len(sys.argv)>1:
        for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((540,960)).save(f'c_{float(q):05.2f}.jpg')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.74:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
    for k in range(NF):p.stdin.write(frame(k).tobytes())
    p.stdin.close();print(p.wait())
