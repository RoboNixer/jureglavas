import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageColor
W,H=1080,1920;FPS=24;LEN=51.0
CUT=[0,4.86,8.72,10.42,13.60,16.92,19.02,20.74,28.20,33.20,34.55,36.90,40.25,42.70,44.45]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(.02,2.26,["My grandad's been living","on his roof since April."],Y),(2.52,3.46,["And it's my fault."],Y),(3.68,4.80,["I've got his ladder!"],Y),
(4.90,6.20,["He was only fixing","the aerial."],Y),(6.34,8.66,["I said, can I borrow that,","just for five minutes?"],Y),(8.92,10.30,["And then...","my phone rang."],Y),
(10.48,12.56,["So now, I send his dinner","up in a bucket."],Y),(12.68,13.56,["Every evening!"],Y),(13.76,14.96,["And every evening I think:"],Y),(15.04,16.84,["there was something else","I meant to bring him."],Y),
(16.98,18.95,["By June, he had","tomatoes in the gutter."],Y),(19.08,20.66,["By October,","he had a telly!"],Y),
(20.80,22.00,["And the worst part?"],Y),(22.40,24.14,["He can see my garden","from up there."],Y),(24.26,26.30,["He's been looking at","his own ladder, all year."],Y),(26.44,28.00,["And he never said a word."],Y),
(28.28,30.62,["So last night, I finally","told Memopai, on WhatsApp:"],Y),(30.70,33.10,["half past seven, remind me:","Grandad's ladder!"],Y),(33.24,33.84,["And this morning..."],Y),(33.86,34.50,["Ping!"],Y),
(34.60,35.36,["Up I went."],Y),(35.48,36.86,["I said, why didn't","you shout?"],Y),(36.96,38.70,["He said: you told me,","five minutes."],Y),(38.84,40.20,["I didn't like to rush you."],Y),
(40.28,41.50,["And that second chair?"],Y),(41.70,42.66,["It was for me."],Y),(43.05,44.40,["Since April."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
exec(open('keys.py').read());SW=CUT[1:]+[11.50,12.56,24.24,24.88,25.50,26.34,42.98,43.26,29.30,31.60,32.20,33.86]+[29.42+.125*i for i in range(len(KT))]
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
        while b<1224 and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=1224 or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if any(a_<=k/FPS<b_ for a_,b_ in((29.3,33.2),)):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a,o=222):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(5,40,32,int(o*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=92 if tx=="Ping!" else 80
            while F(sz).getlength(tx)>690:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12),245 if 29.3<t<34.5 else 222)
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('on his roof since April.',"I've got his ladder!",'just for five minutes?','my phone rang.','up in a bucket.','tomatoes in the gutter.','he had a telly!','his own ladder, all year.',"Grandad's ladder!",'Ping!','five minutes.','Since April.') else '#fff',a=ease((t-t0)/.12))
_rs=np.random.default_rng(6);FLK=[(_rs.uniform(-60,1140,n),_rs.uniform(0,2000,n),_rs.uniform(.6,1.4,n),_rs.uniform(0,6,n),r_,v_,bl_,o_) for n,r_,v_,bl_,o_ in((90,3.0,130,1,.75),(45,5.5,230,2.2,.70),(12,15,420,8,.42))]
_wr=np.random.default_rng(3);WSP=[cv2.GaussianBlur(cv2.resize(_wr.random((9,5)).astype('f4'),(220,420),interpolation=cv2.INTER_CUBIC),(0,0),5) for _ in range(5)]
def wisp(a,t,x,y,w,h,g,sd=0,col=(255,240,222)):   # a curl of steam that rises from (x,y)
    x,y,w,h=map(int,(x,y,w,h));yy_,xx_=np.mgrid[0:h,0:w].astype('f4');v=1-yy_/h;cx=w/2+w*.16*np.sin(v*5.2-t*2.4+sd)*v;r=w*(.07+.20*v);k=np.exp(-((xx_-cx)/r)**2)*np.clip(np.sin(np.pi*np.clip(v*.96+.04,0,1)),0,1)**.8
    n=cv2.remap(np.vstack([WSP[sd%5],WSP[sd%5][::-1]]),xx_/w*219,((yy_/h*380+t*150)%820).astype('f4'),1);k=np.clip(k*(.25+1.2*n),0,1)*g;x0,y0=x-w//2,y-h;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return a
    q=k[Y0-y0:Y1-y0,X0-x0:X1-x0,None];a[Y0:Y1,X0:X1]=a[Y0:Y1,X0:X1]*(1-q)+np.array(col,'f4')*q;return a
def zzz(im,t,x,y,s=1.0):
    d=ImageDraw.Draw(im)
    for k in range(3):
        a=((t*.55+k/3)%1);z=int((46+70*a)*s);px=x+90*a*s+14*math.sin(a*8+k);py=y-230*a*s;al=math.sin(math.pi*a)**.6;l=Image.new('L',im.size,0) if 0 else None
        f=F(z,'ExtraBold');lay=Image.new('RGBA',(z*2,z*2));ImageDraw.Draw(lay).text((z,z),'z',font=f,fill=(255,255,255,int(255*al)),anchor='mm',stroke_width=max(2,z//18),stroke_fill=(30,40,80,int(150*al)));lay=lay.rotate(12*math.sin(a*6+k),resample=3);im.paste(lay,(int(px-z),int(py-z)),lay)
def air(im,t,s):
    a=np.asarray(im,'f4').copy();h=False
    for S_,L in STEAM.items():
        if s!=S_:continue
        for (x,y,w,hh,g,sd,t0) in L:
            if t>=t0:a=wisp(a,t,x,y,w,hh,g*min(1,(t-t0)/.4),sd);h=True
    if h:im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    for S_,x,y,sc,t0,t1 in ZZ:
        if s==S_ and t0<=t<t1:zzz(im,t,x,y,sc)
    return im
STEAM={};ZZ=[]
def fallers(im,t,s):   # petals, leaves, snow: whatever the month lets fall
    k={0:('#ffffff',.55,1),1:('#ffc2dc',.35,1.7),10:('#ffffff',.5,1),11:('#ffffff',.5,1),12:('#ffffff',.45,1),14:('#fff4e0',.45,1)}.get(s)
    if s==8 and t<29.3:k=('#ffffff',.6,1)
    if s==3:k=(('#ffc2dc',.3,1.7),None,('#ff9a2a',.3,2.2))[sum(t>=q for q in(11.50,12.56))]
    if s==6:k=('#ff9a2a',.35,2.2)
    if s==7 and t>=25.5:k=('#ffffff',.5,1)
    if s==7 and 24.88<=t<25.5:k=('#ff9a2a',.35,2.2)
    if s==13:k=(('#ff9a2a',.35,2.2),None,('#ffc2dc',.45,1.7))[sum(t>=q for q in(42.98,43.26))]
    if not k:return im
    a=np.asarray(im,'f4');col=np.array(ImageColor.getrgb(k[0]),'f4')
    for x,y,q,ph,r_,v_,bl_,o_ in FLK:
        l=np.zeros((H//2,W//2),'f4');Yp=(y+v_*q*t*.9)%2000-40;Xp=x+26*np.sin(t*1.3+ph)+14*t
        for i in range(int(len(x)*k[1])):
            p=(int((Xp[i]%1200-60)*8),int(Yp[i]*8));r=r_*q[i]*k[2]
            if k[2]>1:cv2.ellipse(l,p,(int(r*8),int(r*(.25+.7*abs(math.sin(t*3+ph[i])))*8)),math.degrees(ph[i]+t*2),0,360,1.0,-1,cv2.LINE_AA,4)
            else:cv2.circle(l,p,int(r*8),1.0,-1,cv2.LINE_AA,4)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl_*(.6 if k[2]==1 else .35)),(W,H))[...,None]*min(1,o_*(1 if k[2]==1 else 1.25));a=a*(1-l)+col*l
    return Image.fromarray(np.clip(a,0,255).astype('u1'))
def snowfall(a,t,amt=1.0,zoom=0):
    for x,y,k,ph,r_,v_,bl_,o_ in FLK:
        l=np.zeros((H//2,W//2),'f4');Yp=(y+v_*k*t)%2000-40;Xp=x+26*np.sin(t*1.3+ph)+14*t
        for i in range(int(len(x)*amt)):cv2.circle(l,(int((Xp[i]%1200-60)*8),int(Yp[i]*8)),int(r_*k[i]*8),1.0,-1,cv2.LINE_AA,4)
        l=cv2.resize(cv2.GaussianBlur(l,(0,0),bl_*.6),(W,H))[...,None]*o_;a=a*(1-l)+np.array([248,246,255],'f4')*l
    return a
def bubble(im,k,x,y,a,right=True):
    p=1-(1-min(1,a/.20))**3;z=p*(1+.10*math.sin(min(1,a/.26)*math.pi));b=BUB[k]
    if z<.05:return
    q=b.resize((int(b.width*z),int(b.height*z)),Image.LANCZOS);im.paste(q,(int(x-q.width) if right else int(x),int(y+b.height-q.height)),q)
def big(im,s,x,y,a):   # a white number that jumps out with the call
    k=min(1,a/.07);z=int(300*(1+.25*math.exp(-a*9)*math.cos(a*30))*k)
    if z<20:return
    f=F(z,'ExtraBold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=235,anchor='mm',stroke_width=10,stroke_fill=235);l=l.filter(ImageFilter.GaussianBlur(16));im.paste((40,16,8),(0,0),l)
    d=ImageDraw.Draw(im);d.text((x,y),s,font=f,fill='#ffd45e',anchor='mm')

def talkb(im,tx,cx,cy,a,life,tail=1):   # a speech bubble from somebody we never see (the other side of the bed)
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.12*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(74*k)+1,'ExtraBold');bw,bh=int((f.getlength(tx)+90)),int(150*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.polygon([(cx+tail*60*k,cy+50*k),(cx+tail*150*k,cy+40*k),(cx+tail*205*k,cy+135*k)],fill=(255,255,255,250));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(60*k),fill=(255,255,255,250));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.45));im.paste((8,10,40),(0,8),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#1d2f7a',anchor='mm')
def talkd(im,tx,cx,cy,a,life,tx_=0):   # a speech bubble from somebody who stands on our side of the table
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.14*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(76*k)+1,'ExtraBold');bw,bh=int(f.getlength(tx)+90),int(134*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.polygon([(cx-44*k,cy+50*k),(cx+44*k,cy+50*k),(cx+tx_*k,cy+122*k)],fill=(255,255,255,252));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(66*k),fill=(255,255,255,252));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5));im.paste((4,30,40),(0,10),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#0c3a40',anchor='mm')
def thought(im,lines,cx,cy,a,life,sx,sy):   # a thought cloud; small puffs run towards (sx,sy)
    if not 0<=a<life:return
    k=min(1,a/.14)*(1+.10*math.exp(-a*8)*math.sin(a*24));k*=min(1,(life-a)/.10);f=F(int(66*k)+1,'ExtraBold');bw=int(max(f.getlength(q) for q in lines)+110*k);bh=int((74*len(lines)+56)*k)
    if k<.12:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);w=(255,255,255,252);d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(64*k),fill=w);n=7
    for i in range(n):
        u=(i+.5)/n;r=int((34+10*(i%2))*k);x=cx-bw/2+bw*u
        for y in(cy-bh/2+8*k,cy+bh/2-8*k):d.ellipse((x-r*1.25,y-r*.8,x+r*1.25,y+r*.8),fill=w)
    ex,ey=cx+(sx-cx)*.45,cy+(1 if sy>cy else -1)*(bh/2+34)
    for u,r in((.25,20),(.75,12)):x,y=ex+(sx-ex)*u,ey+(sy-ey)*u;d.ellipse((x-r*k,y-r*k,x+r*k,y+r*k),fill=w)
    sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.45));im.paste((30,10,10),(0,10),sh);im.paste(l,(0,0),l);d=ImageDraw.Draw(im)
    for i,q in enumerate(lines):d.text((cx,cy+(i-(len(lines)-1)/2)*74*k),q,font=f,fill='#3a1230',anchor='mm')
def talkl(im,tx,cx,cy,a,life,dx,dy):   # a speech bubble whose tail points to (cx+dx, cy+dy)
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.14*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(70*k)+1,'ExtraBold');bw,bh=int(f.getlength(tx)+90),int(128*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);bx=cx+max(-bw*.3,min(bw*.3,dx*.6));d.polygon([(bx-38*k,cy+44*k),(bx+38*k,cy+44*k),(cx+dx*k,cy+dy*k)],fill=(255,255,255,252));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(62*k),fill=(255,255,255,252));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5));im.paste((20,24,50),(0,10),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#1d2f7a',anchor='mm')
def over(im,t,s):
    if s==1:talkl(im,'Five minutes!',500,1260,t-7.50,1.16,-170,150)
    if s==4:thought(im,['Something','yellow?'],540,420,t-15.10,1.74,745,830)
    if s==14:talkl(im,'Just five minutes!',425,420,t-48.95,9,330,150)
def sm_(u):u=min(1,max(0,u));return u*u*(3-2*u)
def shadowtext2(im,s,x,y,f,fill,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((x-w/2-24,y,x+w/2+24,y+f.size+18),34,fill=(5,40,32,int(225*a)));d.text((x-w/2,y+4),s,font=f,fill=(*ImageColor.getrgb(fill),int(255*a)));im.paste(l,(0,0),l)
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={8:.02,9:.03}.get(s,.10);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.0;a=a+g
    gm,sat,ex={0:(1.12,1.16,1.12),1:(1.10,1.14,1.24),2:(1.04,1.10,1.36),3:(1.08,1.08,1.18),4:(1.0,1.10,1.34),5:(1.08,1.08,1.18),6:(1.06,1.08,1.26),7:(1.04,1.10,1.34),8:(1.0,1.10,1.20),9:(1.0,1.10,1.18),10:(1.08,1.10,1.24),11:(1.08,1.12,1.26),12:(1.08,1.12,1.26),13:(1.08,1.12,1.24),14:(1.10,1.12,1.26)}[s]
    if s==7 and t>=25.5:ex=1.06
    if s==13 and t>=43.26:ex=1.10
    if s==8 and t<29.3:gm,sat,ex=1.05,1.12,1.25
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    im=air(im,t,s);im=fallers(im,t,s)
    over(im,t,s)
    if t<44.45:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_,c_,y_ in((.0,3.0,'DAY 268 ON THE ROOF',yl,300),(4.90,8.66,'APRIL',yl,300),(10.46,13.56,'EVERY EVENING',yl,300),(16.96,18.98,'JUNE',yl,300),(19.06,20.70,'OCTOBER',yl,300),(28.22,29.28,'LAST NIGHT',yl,300),(34.60,36.1,'THIS MORNING',yl,300),(42.70,42.98,'OCTOBER',yl,300),(42.98,43.26,'JULY',yl,300),(43.26,44.44,'APRIL',yl,300)):chip(m_,(pp(a_,b_) if a_<42 else float(a_<=t<b_)) if a_ else float(t<b_),y_,c_,52)
    if t>=44.45:
        p=ease((t-46.60)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1010)/150,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([6,44,36])*m).astype('u1'))
        f=F(54 if t<46.6 else 62,'ExtraBold')
        for a_,b_,q in((44.56,46.52,"So, what have you still got|that isn't yours?"),(46.72,99,"Text Memopai,|and take it back!")):
            if a_<=t<b_:
                yb=1430 if t<46.6 else 1108
                for n_,z in enumerate(q.split('|')):pill(im,z,yb+n_*88,f,ease((t-a_)/.15));shadowtext(im,z,yb+n_*88,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#dbe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#0c2550');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.74:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','8M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
