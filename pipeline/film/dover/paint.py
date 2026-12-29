# Dad's bedsheet paintings: a flat picture is built with PIL, then repainted with thousands of real bristle strokes -> colour + height map
import numpy as np,cv2,math,sys
from PIL import Image,ImageDraw,ImageFilter,ImageFont
PW,PH=2070,1980          # sheet 2.30 x 2.20 m
rng=np.random.default_rng(4)
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
def grad(d,y0,y1,c0,c1):
    for y in range(y0,y1):u=(y-y0)/(y1-y0);d.line((0,y,PW,y),fill=tuple(int(a+(b-a)*u) for a,b in zip(hx(c0),hx(c1))))
def stamps():
    out=[]
    for k in range(6):
        r=np.random.default_rng(k);h,w=40,160;b=r.random((h,1))*.75+.25;b=cv2.GaussianBlur(np.repeat(b,w,1)*(.75+.5*cv2.resize(r.random((h,8)).astype('f4'),(w,h))),(0,0),sigmaX=4,sigmaY=.6)
        x=np.linspace(0,1,w)[None];y=np.linspace(-1,1,h)[:,None];e0=.05+.04*r.random((h,1));e1=.84+.14*r.random((h,1));e0,e1=[cv2.GaussianBlur(q.astype('f4'),(0,0),sigmaX=.1,sigmaY=1.2) for q in(e0,e1)]
        a=np.clip((x-e0)/.05,0,1)*np.clip((e1-x)/.12,0,1)*np.clip((1-abs(y)**3)*2.4,0,1);dry=np.clip((b-.42*x**2)*3.2,0,1);out.append(((a*dry).astype('f4'),b.astype('f4')))
    return out
ST=stamps()
def repaint(base,name,mask=None,layers=((46,170,1.0),(24,95,.85),(12,52,.6),(6,30,.45)),ground='#efe6d3',dirf=None,jit=9):
    B=np.asarray(base.convert('RGB'),'f4');H,W=B.shape[:2];C=np.ones_like(B)*np.array(hx(ground),'f4');Z=np.zeros((H,W),'f4');M=np.ones((H,W),'f4') if mask is None else mask
    for w,L,dens in layers:
        R=cv2.GaussianBlur(B,(0,0),w*.28);g=cv2.GaussianBlur(R.mean(2),(0,0),max(2,w*.5));gx=cv2.Sobel(g,5,1,0);gy=cv2.Sobel(g,5,0,1);step=max(4,int(w*.55/dens**.5));P=[(x,y) for y in range(0,H,step) for x in range(0,W,int(step*1.9))];rng.shuffle(P)
        for x,y in P:
            x=int(x+rng.normal()*step*.6);y=int(y+rng.normal()*step*.5)
            if not(0<=x<W and 0<=y<H) or M[y,x]<rng.random()*.98+.01:continue
            c=R[y,x]
            if w<40 and np.abs(C[y,x]-c).mean()<(11 if w>12 else 15):continue
            m=math.hypot(gx[y,x],gy[y,x]);a=math.atan2(gy[y,x],gx[y,x])+math.pi/2 if m>1.2 else (dirf(x/W,y/H) if dirf else 0);a+=rng.normal()*.16
            ll=int(L*rng.uniform(.6,1.15));al,bh=ST[rng.integers(6)];s=int(ll*.75)+2;A=cv2.getRotationMatrix2D((80,20),-math.degrees(a),1);A=np.array([[math.cos(a)*ll/160,-math.sin(a)*w/40,0],[math.sin(a)*ll/160,math.cos(a)*w/40,0]]);A[0,2]=s-(A[0,0]*80+A[0,1]*20);A[1,2]=s-(A[1,0]*80+A[1,1]*20)
            q=cv2.warpAffine(al,A,(2*s,2*s),flags=1);z=cv2.warpAffine(bh,A,(2*s,2*s),flags=1);x0,x1,y0,y1=max(0,x-s),min(W,x+s),max(0,y-s),min(H,y+s);q=q[y0-y+s:y1-y+s,x0-x+s:x1-x+s];z=z[y0-y+s:y1-y+s,x0-x+s:x1-x+s]
            cc=c+rng.normal()*jit+rng.normal(size=3)*jit*.45;C[y0:y1,x0:x1]+=(cc*(.93+.14*z[...,None])-C[y0:y1,x0:x1])*(q*.96)[...,None];Z[y0:y1,x0:x1]+=(z*.6+.25-Z[y0:y1,x0:x1])*q
        print(name,w,len(P),flush=True)
    r=np.random.default_rng(9);wv=(np.sin(np.arange(W)*2.1)[None]+np.sin(np.arange(H)*2.1)[:,None])*.02
    C*=(1+wv)[...,None];Image.fromarray(np.clip(C,0,255).astype('u1')).save(name+'.jpg',quality=93);Image.fromarray(np.clip((Z+wv)*210+20,0,255).astype('u1')).save(name+'_h.png');return C
def blob(d,x,y,rx,ry,c,n=9,seed=0):
    r=np.random.default_rng(seed)
    for _ in range(n):dx,dy=r.normal()*rx*.5,r.normal()*ry*.4;s=r.uniform(.45,.9);d.ellipse((x+dx-rx*s,y+dy-ry*s,x+dx+rx*s,y+dy+ry*s),fill=c)
def gull(d,x,y,s,w=9):
    d.arc((x-2*s,y-s*.6,x,y+s*1.0),200,340,fill='#4b5563',width=w+4);d.arc((x,y-s*.6,x+2*s,y+s*1.0),200,340,fill='#4b5563',width=w+4);d.arc((x-2*s,y-s*.6-3,x,y+s-3),200,340,fill='#ffffff',width=w);d.arc((x,y-s*.6-3,x+2*s,y+s-3),200,340,fill='#ffffff',width=w)
def dover():
    im=Image.new('RGB',(PW,PH));d=ImageDraw.Draw(im);grad(d,0,962,'#4fa8dc','#d6eef2');hz=960
    for x,y,rx,ry,s in((420,250,190,60,1),(1500,190,230,70,2),(1080,430,150,42,3),(1850,470,160,45,4),(140,520,150,40,5)):blob(d,x,y+22,rx,ry,'#b9d6e6',10,s);blob(d,x,y,rx,ry,'#ffffff',12,s+9)
    grad(d,hz,1500,'#1d7fa8','#4fc3bf')
    r=np.random.default_rng(3)
    for _ in range(210):y=int(r.uniform(hz+15,1480));x=int(r.uniform(0,PW));k=(y-hz)/520;L=int(30+140*k);d.line((x,y,x+L,y+int(r.normal()*4)),fill=['#a7e6df','#e9fbf7','#12698f','#0f7f9e'][r.integers(4)],width=int(3+9*k))
    # white cliffs, big on the left, running away to the right
    top=[(0,470),(180,440),(330,475),(520,520),(700,560),(860,610),(1010,690),(1130,770),(1240,840),(1330,905),(1390,hz)];d.polygon(top+[(0,1190),(0,470)],fill='#f7f3e6')
    foot=[(1390,hz),(1240,985),(1060,1010),(860,1050),(640,1090),(400,1130),(180,1175),(0,1200)];d.polygon(top+foot,fill='#f8f4e8')
    for k in range(46):
        x=r.uniform(10,1330);yt=np.interp(x,[p[0] for p in top],[p[1] for p in top]);yb=np.interp(x,[p[0] for p in foot[::-1]],[p[1] for p in foot[::-1]]);a=r.uniform(.12,.5);d.line((x,yt+(yb-yt)*a,x+r.normal()*16,yt+(yb-yt)*min(.98,a+r.uniform(.2,.6))),fill=['#c9c3b4','#b8c4cf','#ddd6c2','#ffffff'][r.integers(4)],width=int(r.uniform(6,20)))
    d.line([(x,y-6) for x,y in top[:-1]],fill='#5b9c3a',width=54,joint='curve');d.line([(x,y-30) for x,y in top[:-2]],fill='#86bf45',width=26,joint='curve')
    # lighthouse
    d.rectangle((292,300,352,452),fill='#ffffff');d.rectangle((292,340,352,372),fill='#d5342b');d.rectangle((292,408,352,436),fill='#d5342b');d.rectangle((300,262,344,300),fill='#ffd24a');d.polygon([(290,264),(354,264),(322,226)],fill='#d5342b')
    # ferry
    d.polygon([(1560,1000),(1930,1000),(1895,1062),(1600,1062)],fill='#c8322c');d.rectangle((1610,944,1870,1000),fill='#ffffff');d.rectangle((1660,900,1800,946),fill='#ffffff');d.rectangle((1745,850,1785,902),fill='#1c5f9c');[d.rectangle((1628+i*38,960,1646+i*38,980),fill='#1c5f9c') for i in range(6)]
    # beach
    d.polygon([(0,1430),(380,1470),(900,1490),(1500,1465),(PW,1500),(PW,PH),(0,PH)],fill='#ecc985');d.line([(0,1424),(380,1464),(900,1484),(1500,1459),(PW,1494)],fill='#ffffff',width=30,joint='curve')
    for _ in range(120):x,y=r.uniform(0,PW),r.uniform(1530,PH);d.ellipse((x-14,y-7,x+14,y+7),fill=['#d9ad62','#f6dda6','#c99a55'][r.integers(3)])
    for x,y,s in((980,250,46),(1260,330,34),(760,330,30),(1700,640,40),(1490,560,28)):gull(d,x,y,s)
    return im
def paris():
    im=Image.new('RGB',(PW,PH));d=ImageDraw.Draw(im);grad(d,0,620,'#2b2a72','#8a4fa3');grad(d,620,1000,'#8a4fa3','#ff8f7a');grad(d,1000,1300,'#ff8f7a','#ffd08a');r=np.random.default_rng(5)
    for x,y,rx,ry,s in((300,560,260,38,1),(1650,470,300,36,2),(1250,860,260,30,3),(420,930,280,30,4)):blob(d,x,y,rx,ry,'#e078a0',12,s);blob(d,x,y+14,rx*.8,ry*.6,'#ffb08a',8,s+3)
    for _ in range(40):x,y=r.uniform(0,PW),r.uniform(20,520);d.ellipse((x-6,y-6,x+6,y+6),fill='#fff2c0')
    d.ellipse((1560,170,1700,310),fill='#fff0c4');d.ellipse((1515,150,1665,290),fill='#3b3382')
    x=0;k=0
    while x<PW:   # roofs
        w=int(r.uniform(120,210));h=int(r.uniform(150,270));y=1430-h;c=['#c9a58c','#b78f86','#dcbb98','#a78298'][k%4];d.rectangle((x,y,x+w,1470),fill=c);d.polygon([(x-6,y),(x+w+6,y),(x+w-22,y-62),(x+22,y-62)],fill=['#4a4f78','#5b5686'][k%2]);d.rectangle((x+w*.62,y-104,x+w*.76,y-56),fill='#b2583f')
        for i in range(int(w//46)):
            for j in range(int(h//62)):d.rectangle((x+16+i*44,y+18+j*60,x+38+i*44,y+54+j*60),fill='#ffd76a' if r.random()<.6 else '#5a4a78')
        x+=w;k+=1
    grad(d,1470,1660,'#6a4a9a','#2d3f86')
    for _ in range(170):x,y=r.uniform(0,PW),r.uniform(1480,1625);L=r.uniform(30,130);d.line((x,y,x+L,y),fill=['#ffb27a','#ff8f8a','#463a8a','#ffd98a'][r.integers(4)],width=int(r.uniform(5,12)))
    cx=1035;T=tower(cx);dk='#6b3a26';lt='#c9824a'
    for a,b,w in T['beams']:d.line((*a,*b),fill=dk,width=w+8)
    for a,b,w in T['beams']:d.line((a[0]-3,a[1],b[0]-3,b[1]),fill=lt,width=max(4,w-6))
    for y,w,h in T['decks']:d.rectangle((cx-w,y-h,cx+w,y+h),fill=dk);d.rectangle((cx-w,y-h,cx+w,y),fill=lt)
    d.polygon([(0,1640),(PW,1640),(PW,PH),(0,PH)],fill='#8a8296')
    for j in range(6):
        for i in range(16):d.ellipse((i*140-(j%2)*70+6,1662+j*54,i*140-(j%2)*70+128,1708+j*54),fill=['#a49bab','#766f8c','#b9a9a8'][(i*7+j*3)%3])
    for x in(150,1890):blob(d,x,1400,130,150,'#2f6b4a',16,x);blob(d,x-30,1360,90,90,'#5aa05a',10,x+1);d.rectangle((x-16,1540,x+16,1745),fill='#4a3040')
    return im
def tower(cx,y0=1700,y1=250):   # beams of the Eiffel tower as lines, used by the painting, the pencil lines and the fairy lights
    H=y0-y1;wd=lambda u:28+(330*(1-u)**2.6 if u<1 else 0)+12*(1-u);P=lambda s,u:(cx+s*wd(u),y0-H*u);b=[]
    us=[i/26 for i in range(27)]
    for s in(-1,1):
        for a,c in zip(us,us[1:]):b.append((P(s,a),P(s,c),22 if a<.4 else 14))
        for a,c in zip(us[:11],us[1:12]):b.append(((cx+s*wd(a)*.52,y0-H*a),(cx+s*wd(c)*.52,y0-H*c),14))
        for a,c in zip(us[:11],us[1:12]):b.append((P(s,a),(cx+s*wd(c)*.52,y0-H*c),8));b.append((P(s,c),(cx+s*wd(a)*.52,y0-H*a),8))
    for a,c in zip(us[11:24],us[12:25]):b.append((P(-1,a),P(1,c),8));b.append((P(1,a),P(-1,c),8))
    n=22;arc=[(cx+wd(0)*.52*math.cos(math.pi*i/n),y0-H*.02-H*.145*math.sin(math.pi*i/n)) for i in range(n+1)];b+=[(p,q,14) for p,q in zip(arc,arc[1:])]
    b.append(((cx,y1),(cx,y1-90),10));return dict(beams=b,decks=[(int(y0-H*.20),int(wd(.20)+18),16),(int(y0-H*.42),int(wd(.42)+16),13),(int(y0-H*.92),44,10)],edge=[P(-1,u) for u in us]+[P(1,u) for u in us[::-1]],P=P)
def rome():
    im=Image.new('RGB',(PW,PH));d=ImageDraw.Draw(im);grad(d,0,1432,'#3f9fe0','#eaf4ea');r=np.random.default_rng(8)
    for x,y,rx,ry,s in((380,300,180,55,1),(1500,260,200,60,2)):blob(d,x,y,rx,ry,'#ffffff',12,s)
    colosseum(d,True);d.rectangle((0,1430,PW,PH),fill='#8fb45a');d.polygon([(700,1430),(1370,1430),(1800,PH),(300,PH)],fill='#e9d3a4');[blob(d,x,1330,60,130,'#2f7a45',12,x) for x in(90,230)];return im
def colosseum(d,fill,ink='#5b5f68'):
    cx,cy,W,rows=1035,1130,800,3;rh=170
    prof=lambda x:560 if x<cx+230 else 560+min(1,(x-cx-230)/160)*rh   # broken edge on the right
    if fill:
        d.polygon([(cx-W,1430),(cx-W,600)]+[(cx-W+i*20,560+40*abs(i/40-1)**2) for i in range(52)]+[(cx+260,730),(cx+W,760),(cx+W,1430)],fill='#e3b26c')
    for j in range(4):
        y=1430-j*rh-20
        for i in range(-9,10):
            a=i/9.6*math.pi/2;x=cx+W*math.sin(a);w=62*math.cos(a)**.8+4
            if j==3 and x>cx+230:continue
            h=rh*.66 if j<3 else 60
            if fill:d.rectangle((x-w*.5,y-h*.62,x+w*.5,y),fill='#6b3f2c');d.ellipse((x-w*.5,y-h,x+w*.5,y-h*.3),fill='#6b3f2c')
            else:d.line([(x-w*.5,y),(x-w*.5,y-h*.62)],fill=ink,width=6);d.line([(x+w*.5,y),(x+w*.5,y-h*.62)],fill=ink,width=6);d.arc((x-w*.5,y-h,x+w*.5,y-h*.3),180,360,fill=ink,width=6)
        Y=1430-j*rh-rh+4
        if fill:d.line((cx-W,Y+14,cx+(W if j<3 else 230),Y),fill='#b9803f',width=16)
        else:d.line((cx-W,Y+10,cx+(W if j<3 else 230),Y),fill=ink,width=6)
    if not fill:d.line([(cx+W,1430),(cx+W,760)],fill=ink,width=6);d.line((0,1430,PW,1430),fill=ink,width=6)
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k=='dover':dover().save('b_dover.png');repaint(dover(),'dover',dirf=lambda x,y:.05 if y>.45 else -.12)
        if k=='paris':paris().save('b_paris.png');repaint(paris(),'paris',dirf=lambda x,y:.04 if y<.74 else 0)
        if k=='romef':repaint(rome(),'romef')
        if k=='rome':
            # finished on the left, only pencil on the right
            X,Y=np.meshgrid(np.arange(PW),np.arange(PH));w=940+110*np.sin(Y/170.)+60*np.sin(Y/61.);m=np.clip((w-X)/60,0,1).astype('f4');rome().save('b_rome.png');C=repaint(rome(),'rome',mask=m)
            im=Image.fromarray(np.clip(C,0,255).astype('u1'));l=Image.new('RGB',im.size,'#fff');colosseum(ImageDraw.Draw(l),False,'#6a6e78');a=np.asarray(l.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255;pn=1-(1-a)*(.55+.45*cv2.resize(rng.random((PH//4,PW//4)).astype('f4'),(PW,PH)))[...,None];k_=np.clip((X-w)/70,0,1)[...,None]
            Image.fromarray(np.clip(C*(1-k_+k_*pn),0,255).astype('u1')).save('rome.jpg',quality=93)
