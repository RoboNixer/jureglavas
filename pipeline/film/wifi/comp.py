import math,json,os,sys,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageColor
W,H=1080,1920;FPS=24;LEN=49.2;CUT=[0,2.10,4.85,6.42,7.96,9.62,12.10,13.72,15.55,17.42,19.72,21.40,23.60,25.40,27.02,28.66,32.24,33.62,34.50,36.30,39.24,40.88,43.95]
wt=lambda t:t
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
Y=1500
PH=[(.02,1.92,["My son and I only talk","through the Wi-Fi!"],Y),(2.24,3.50,["I change the name","of ours,"],Y),(3.55,4.62,["and he answers","with his."],Y),
(5.07,6.22,["He's upstairs,","on his drums."],Y),(6.53,7.02,["So I write:"],Y),(8.00,8.50,["He writes:"],Y),(9.75,10.85,["Then in November,"],Y),(10.88,11.85,["he wrote:","gig on Friday."],Y),(11.89,12.28,["Coming?"],Y),(12.31,13.60,["And I wrote:","wouldn't miss it!"],Y),
(13.88,15.20,["And on Friday,","I made spaghetti."],Y),(17.55,19.25,["But his name","wasn't on the list."],Y),(19.85,21.05,["Because he was","at his gig."],1540),
(21.55,23.20,["At ten o'clock,","his name came back."],Y),(25.59,26.90,["The next one was","in three weeks."],Y),(27.13,28.55,["And I forget things","on the STAIRS!"],Y),(28.78,30.38,["So I told Memopai,","on WhatsApp:"],Y),(30.46,31.32,["on the eleventh, at six,"],Y),(31.36,32.15,["Sam's gig!"],Y),
(32.45,33.00,["Six o'clock:"],Y),(33.00,33.55,["ping!"],Y),(33.75,34.45,["And I ran."],Y),(34.64,36.15,["I still had my","oven gloves on!"],1540),(36.47,37.95,["Then I changed","my Wi-Fi again,"],Y),(38.00,39.25,["so the whole hall","could read it:"],Y),(41.00,42.10,["He wrote back","straight away."],Y),(42.54,43.05,["Mum."],Y),(43.24,43.92,["Stop."],Y)]
CAP=[]
for a,b,c,y in PH:
    T=sum(len(q)+1 for q in c);p=a
    for q in c:e=p+(b-a)*(len(q)+1)/T;CAP.append((p,e,q,y));p=e
import cv2;FD=os.environ.get('FD','fr')
exec(open('keys.py').read());SW=CUT[1:]+[1.12,2.60,2.90,3.55,7.05,8.52,12.72,16.25,22.45,29.9,30.35,31.15,32.98,36.85,37.35,37.85,38.35,38.85,42.50]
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
        while b<int(LEN*FPS) and not os.path.exists(f'{FD}/{b:04d}.jpg'):b+=1
        if b>=int(LEN*FPS) or any(wt(a/FPS)<c-1e-6<=wt(b/FPS)+1e-6 for c in SW):im=rd(a)
        else:
            A,B=rd(a),rd(b);u=(k-a)/(b-a)
            if any(a_<=k/FPS<b_ for a_,b_ in((28.66,32.9),)):return Image.fromarray(cv2.addWeighted(A,1-u,B,u,0)[...,::-1])
            ga,gb=cv2.cvtColor(A,6),cv2.cvtColor(B,6);f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
            im=cv2.addWeighted(cv2.remap(A,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=2),1-u,cv2.remap(B,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=2),u,0)
    return Image.fromarray(im[...,::-1])
def pill(im,s,y,f,a,o=222):
    w=f.getlength(s);l=Image.new('RGBA',im.size);ImageDraw.Draw(l).rounded_rectangle(((W-w)/2-34,y-8,(W+w)/2+34,y+f.size+26),44,fill=(16,26,66,int(o*a)));im.paste(l,(0,0),l)
def shadowtext(im,s,y,f,fill='#fff',a=1.0):
    w=f.getlength(s);x=(W-w)/2;l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y+3),s,font=f,fill=int(235*a),stroke_width=7,stroke_fill=int(235*a));l=l.filter(ImageFilter.GaussianBlur(11));im.paste((0,0,0),(0,0),l)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((x,y),s,font=f,fill=int(255*a));im.paste(fill,(0,0),l)
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((170,170),Image.LANCZOS)
yy,xx=np.mgrid[0:H,0:W];VG=(1.10-.32*np.clip(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2,0,1))[...,None].astype('f4');rng=np.random.default_rng(1);GR=[rng.normal(size=(H//2,W//2)).astype('f4') for _ in range(5)]
ease=lambda u:1-(1-min(1,max(0,u)))**3
def caps(im,t):
    for t0,t1,tx,y in CAP:
        if t0<=t+1e-6<t1:
            sz=92 if tx in('ping!','MY SON!','Stop.') else 80
            while F(sz).getlength(tx)>690:sz-=2
            pill(im,tx,y,F(sz),ease((t-t0)/.12),245 if 28.66<t<33.6 else 222)
            shadowtext(im,tx,y,F(sz),'#ffd45e' if tx in('through the Wi-Fi!','with his.',"it's going COLD!",'I like it cold.',"wouldn't miss it!",'Dinner!',"wasn't on the list.",'at his gig.','Saved you a seat.','on the STAIRS!',"Sam's gig!",'ping!','oven gloves on!','MY SON!','Stop.') else '#fff',a=ease((t-t0)/.12))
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
STEAM={0:[(430,1240,260,430,.62,0,0),(660,1230,220,380,.5,2,0)],7:[(430,1000,260,420,.62,0,14.3),(640,1000,220,380,.5,2,14.05)],17:[(520,1290,200,300,.45,1,0)],22:[(210,1010,200,330,.5,0,0),(820,980,200,330,.5,3,0)]};ZZ=[]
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
def talkd(im,tx,cx,cy,a,life,tx_=0,up=None):   # a speech bubble from somebody who stands on our side of the table
    if not 0<=a<life:return
    k=min(1,a/.10)*(1+.14*math.exp(-a*8)*math.sin(a*26));k*=min(1,(life-a)/.10);f=F(int(76*k)+1,'ExtraBold');bw,bh=int(f.getlength(tx)+90),int(134*k)
    if k<.1:return
    l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.polygon([(cx-44*k,cy+50*k),(cx+44*k,cy+50*k),(cx+tx_*k,cy+122*k)] if up is None else [(cx-60*k,cy-44*k),(cx-60*k,cy+30*k),(cx+tx_*k,cy+up*k)],fill=(255,255,255,252));d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),int(66*k),fill=(255,255,255,252));sh=l.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5));im.paste((4,30,40),(0,10),sh);im.paste(l,(0,0),l);ImageDraw.Draw(im).text((cx,cy),tx,font=f,fill='#0c3a40',anchor='mm')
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
BB={k:Image.open(f'b{k}.png').convert('RGBA') for k in range(1,10)}
HIT=[.10+.25*k for k in range(0,54)];GH=[19.70+.25*k for k in range(0,8)]+[34.25+.25*k for k in range(0,25)];EH=[44.0+.25*k for k in range(0,24)]
def since(t,H):q=[t-h for h in H if h<=t+1e-6];return q[-1] if q else 9
def card(im,k,cx,y,a,life=9,z=1.0):   # a network name that pops in like a chat bubble
    if not 0<=a<life:return
    p=min(1,a/.11)*(1+.13*math.exp(-a*8)*math.sin(a*26));p*=min(1,(life-a)/.08)*z;b=BB[k]
    if p<.08:return
    q=b.resize((max(2,int(b.width*p)),max(2,int(b.height*p))),Image.LANCZOS);x0,y0=int(cx-q.width/2),int(y+b.height*z/2-q.height/2);l=Image.new('L',im.size,0);l.paste(q.getchannel('A'),(x0,y0+12));l=l.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.5));im.paste((6,10,20),(0,0),l);im.paste(q,(x0,y0),q)
_dr=np.random.default_rng(9);DST=[(_dr.uniform(80,1000),_dr.uniform(0,1),_dr.uniform(1.6,4.6),_dr.uniform(.6,1.2)) for _ in range(46)]
def dust(im,t):   # a little plaster from the ceiling, with every second beat
    l=np.zeros((H,W),'f4')
    for x,ph,r_,v in DST:
        a=(t*v*.55+ph)%1;y=-30+1500*a*a*.9+220*a;cv2.circle(l,(int((x+22*math.sin(t*3+ph*9))*8),int(y*8)),int(r_*8),(1-a)*.85,-1,cv2.LINE_AA,3)
    l=cv2.GaussianBlur(l,(0,0),1.2)[...,None];a=np.asarray(im,'f4');return Image.fromarray(np.clip(a*(1-l)+np.array([255,246,232],'f4')*l,0,255).astype('u1'))
def beams(im,t,k=1.0):   # light through the haze
    l=np.zeros((H//4,W//4,3),'f4');p=.55+.45*math.exp(-since(t,GH)*6)
    for i,(x,c_) in enumerate(((60,(255,50,160)),(330,(40,220,255)),(560,(255,176,60)),(800,(255,50,160)),(1030,(40,220,255)))):
        an=.30*math.sin(t*1.9+i*1.7);x1=x+math.sin(an)*1500;w_=150;m=np.zeros((H//4,W//4),'f4');cv2.fillPoly(m,[np.array([(x-14,-40),(x+14,-40),(x1+w_,1250),(x1-w_,1250)],'f4').astype('i4')//4],1.0);m*=np.clip(1-np.arange(H//4)/300,0,1)[:,None]**1.3;l+=cv2.GaussianBlur(m,(0,0),5)[...,None]*np.array(c_,'f4')*(.30 if (i+int(t/.25))%3 else .12)
    l=cv2.resize(l,(W,H))*p*k;a=np.asarray(im,'f4');return Image.fromarray(np.clip(255-(255-a)*(1-l/255),0,255).astype('u1'))
def over(im,t,s):
    if s==3:card(im,3,540,1460,t-7.05,.90)
    if s==4:card(im,4,540,1460,t-8.52)
    if s==8:card(im,1,540,1460,t-15.80)
    if s==12:card(im,5,540,1460,t-23.86)
    if s==14:thought(im,['What did I','come up for?'],540,375,t-27.42,1.22,545,590)
    if s==20:card(im,6,525,1400,t-39.46)
def sm_(u):u=min(1,max(0,u));return u*u*(3-2*u)
def shadowtext2(im,s,x,y,f,fill,a):
    w=f.getlength(s);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((x-w/2-24,y,x+w/2+24,y+f.size+18),34,fill=(16,26,66,int(225*a)));d.text((x-w/2,y+4),s,font=f,fill=(*ImageColor.getrgb(fill),int(255*a)));im.paste(l,(0,0),l)
def frame(k):
    t=wt(k/FPS)+1e-4;src=srcf(k);im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,60,2));s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);s=2 if 1.12<=t<2.10 else s
    a=np.asarray(im,'f4')
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    sm=im.resize((270,480));hi=sm.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(13)).resize((W,H));bl={1:.03,5:.03,6:.03,9:.03,11:.04,15:.03,16:.05,19:.05,21:.06,10:.18,12:.14,18:.18,20:.14,2:.12}.get(s,.10);im=ImageChops.screen(im,hi.point(lambda v:int(v*bl)))
    a=np.asarray(im,'f4')*VG;g=np.kron(GR[k%5],np.ones((2,2),'f4'))[...,None]*2.0;a=a+g
    gm,sat,ex={0:(1.02,1.10,1.34),1:(1.0,1.08,1.30),2:(1.02,1.10,1.40),3:(1.02,1.10,1.34),4:(1.02,1.10,1.34),5:(1.0,1.08,1.32),6:(1.0,1.08,1.32),7:(1.02,1.10,1.34),8:(1.0,1.08,1.32),9:(1.0,1.06,1.24),10:(.96,1.08,1.50),11:(.98,1.05,1.26),12:(.96,1.08,1.45),13:(1.02,1.08,1.34),14:(1.03,1.08,1.28),15:(1.0,1.08,1.28),16:(1.0,1.08,1.28),17:(1.02,1.10,1.36),18:(.98,1.08,1.42),19:(.98,1.06,1.28),20:(.96,1.08,1.45),21:(1.0,1.06,1.30),22:(1.02,1.10,1.34)}.get(s,(1.04,1.1,1.25))
    a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    im=Image.fromarray(np.clip(a,0,255).astype('u1'))
    im=air(im,t,s)
    if s in(0,1,3,4):im=dust(im,t)
    if s in(10,18,20):im=beams(im,t,.55 if s==10 else .8)
    over(im,t,s)
    if t<43.95:caps(im,t)
    def chip(tx,a_,y=300,bgc='#ffffff',sz=50,cx=None):
        if a_<=0:return
        cx=cx or W/2
        rgb=tuple(int(bgc[i:i+2],16) for i in(1,3,5));f=F(sz,'ExtraBold');w=f.getlength(tx);l=Image.new('RGBA',im.size);d=ImageDraw.Draw(l);d.rounded_rectangle((cx-w/2-38,y,cx+w/2+38,y+84),42,fill=(*rgb,int(240*a_)));d.text((cx-w/2,y+42-sz*.62),tx,font=f,fill=(8,30,58,int(255*a_)));im.paste(l,(0,0),l)
    pp=lambda a,b:ease((t-a)/.22)*min(1,max(0,(b-t)/.12))
    yl='#ffd45e'
    for a_,b_,m_,c_,y_ in((9.64,12.08,'NOVEMBER',yl,292),(13.74,15.50,'FRIDAY',yl,838),(17.46,19.68,'STILL FRIDAY',yl,292),(21.44,23.56,'22:00',yl,292),(32.28,33.60,'THREE WEEKS LATER',yl,292),(44.05,46.3,'AND THE NEXT DAY',yl,292)):chip(m_,pp(a_,b_) if a_ else float(t<b_),y_,c_,52)
    if t>=43.95:
        p=ease((t-46.45)/.35);sh=np.asarray(im,'f4');m=np.clip((np.arange(H)-1090)/110,0,1)[:,None,None]*.95*p;im=Image.fromarray((sh*(1-m)+np.array([16,26,66])*m).astype('u1'))
        f=F(66,'ExtraBold')
        for a_,b_,q in((44.25,46.38,"So, what did YOU say|you wouldn't miss?"),(46.44,99,'Just text Memopai!')):
            if a_<=t<b_:
                yb=(1380) if '|' in q else 1168
                for n_,z in enumerate(q.split('|')):f=F(66 if len(z)<26 else 50,'ExtraBold');pill(im,z,yb+n_*96,f,ease((t-a_)/.15));shadowtext(im,z,yb+n_*96,f,'#fff',ease((t-a_)/.15))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104,'ExtraBold');w=f.getlength('Memopai');x=(W-w-170)/2;ms=masc.resize((int(masc.width*.88),int(masc.height*.88)));lay.alpha_composite(ms,(int(x),1300+(150-ms.height)//2));d.text((x+172,1308),'Memopai',font=f,fill='#fff');f=F(42);tx='Reminders in your WhatsApp';d.text(((W-f.getlength(tx))/2,1452),tx,font=f,fill='#dbe8ff')
        f=F(48,'ExtraBold');tx='memopai.com';w=f.getlength(tx);d.rounded_rectangle(((W-w)/2-44,1528,(W+w)/2+44,1620),46,fill='#ffd45e');d.text(((W-w)/2,1543),tx,font=f,fill='#0c2550');lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int(30*(1-p))),lay)
    return im

if len(sys.argv)>1:
    for q in sys.argv[1].split(','):frame(int(float(q)*FPS)).resize((360,640)).save(f'c_{float(q):05.2f}.jpg')
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14,alimiter=limit=0.74:level=false:attack=2:release=60','-c:v','libx264','-preset','medium','-crf','19','-maxrate','8M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],stdin=subprocess.PIPE)
for k in range(int(LEN*FPS)):p.stdin.write(frame(k).tobytes())
p.stdin.close();print(p.wait())
