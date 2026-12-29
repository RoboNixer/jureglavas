# TEXTURES for the freezer film: a child's block letters (kid()), cardboard signs, crayon drawing, frozen food packs (invented brands)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math,glob,cv2
rng=np.random.default_rng(11);C=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
IN=[p for p in glob.glob('/usr/share/fonts/**/Inter*',recursive=True)]
def F(s,w='Black'):return ImageFont.truetype([p for p in IN if w in p and 'Italic' not in p and 'Display' not in p][0],s)
def noise(h,w,s):return cv2.resize(rng.random((max(2,int(h/s)),max(2,int(w/s)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def arc(cx,cy,rx,ry,a,b,n=14):return[(cx+rx*math.cos(math.radians(a+(b-a)*i/n)),cy+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
# strokes in a unit box, y down
G={'A':[[(0,1),(.42,0),(.88,1)],[(.18,.62),(.72,.6)]],'C':[arc(.5,.5,.48,.5,-50,-310)],'E':[[(.72,.03),(.05,0),(.03,1),(.76,.97)],[(.05,.5),(.6,.48)]],'F':[[(.74,.0),(.05,.02),(.04,1)],[(.05,.48),(.6,.46)]],
'G':[arc(.5,.5,.48,.5,-50,-340)+[(.95,.62),(.55,.6)]],'H':[[(.05,0),(.03,1)],[(.78,0),(.8,1)],[(.04,.52),(.8,.48)]],'I':[[(.1,0),(.12,1)]],'L':[[(.06,0),(.04,.98),(.7,1)]],'M':[[(0,1),(.10,0),(.5,.7),(.88,0),(1,1)]],'N':[[(.03,1),(.05,0),(.76,1),(.8,0)]],
'O':[arc(.48,.5,.46,.5,-90,270,20)],'R':[[(.05,1),(.05,.0)]+arc(.32,.26,.42,.27,-80,95)+[(.10,.52),(.78,1)]],'S':[arc(.42,.26,.36,.26,-30,-250)+arc(.42,.75,.38,.26,-80,140)],'T':[[(0,.03),(.88,0)],[(.45,.02),(.43,1)]],'U':[[(.04,0),(.04,.6)]+arc(.42,.62,.38,.38,180,0)[1:]+[(.82,0)]],
'W':[[(0,0),(.24,1),(.52,.3),(.80,1),(1.05,0)]],'X':[[(0,0),(.8,1)],[(.8,0),(0,1)]],'Y':[[(0,0),(.4,.5)],[(.82,0),(.32,1)]],'D':[[(.05,0),(.05,1)]+arc(.1,.5,.72,.5,90,-90)],'B':[[(.05,0),(.05,1)],arc(.1,.26,.5,.26,-90,90)+arc(.1,.76,.6,.24,-90,90)],
'!':[[(.1,0),(.12,.66)],[(.12,.94),(.13,.97)]],':':[[(.1,.3),(.11,.33)],[(.1,.8),(.11,.83)]],"'":[[(.1,0),(.06,.2)]],'+':[[(.4,.25),(.4,.8)],[(.1,.52),(.7,.52)]],'e':[[(.08,.7),(.62,.66)]+arc(.36,.7,.29,.3,-10,-310)],'m':[[(.05,.4),(.05,1)],[(.05,.55)]+arc(.25,.6,.18,.18,180,360)+[(.43,1)],[(.43,.6)]+arc(.62,.6,.18,.18,180,360)+[(.82,1)]],'u':[[(.05,.4),(.05,.8)]+arc(.28,.8,.22,.2,180,0)[1:]+[(.5,.4),(.52,1)]],' ':[]}
WD={'I':.2,'!':.25,':':.25,"'":.18,'M':1.0,'W':1.05,'e':.66,'m':.85,'u':.56,' ':.45}
def kid(im,tx,cx,top,h,c,sw,wob=1,seed=1,maxw=None):   # a six-year-old's letters: uneven size, tilt and baseline
    r=np.random.default_rng(seed);k=[(ch,h*.82*WD.get(ch,.85)*r.uniform(.92,1.1),h*r.uniform(.90,1.10)) for ch in tx];gap=h*.20;W=sum(a for _,a,_ in k)+gap*(len(k)-1)
    if maxw and W>maxw:return kid(im,tx,cx,top,h*maxw/W,c,sw,wob,seed)
    x=cx-W/2;d=ImageDraw.Draw(im)
    for ch,w,hh in k:
        a=r.uniform(-.09,.09)*wob;y0=top+r.uniform(-.05,.05)*h*wob;ww=h*.82*w/(h*.82*WD.get(ch,.85))
        for st in G[ch]:
            P=[];
            for i,(u,v) in enumerate(st):
                X,Y=u*ww-w/2,(v-.5)*hh;P.append((x+w/2+X*math.cos(a)-Y*math.sin(a)+r.normal()*h*.008,y0+h/2+X*math.sin(a)+Y*math.cos(a)+r.normal()*h*.008))
            Q=[]
            for i in range(len(P)-1):
                n=max(2,int(math.dist(P[i],P[i+1])/4));Q+=[(P[i][0]+(P[i+1][0]-P[i][0])*j/n,P[i][1]+(P[i+1][1]-P[i][1])*j/n) for j in range(n)]
            Q.append(P[-1])
            for i,(X,Y) in enumerate(Q):s=sw/2*(1+.10*math.sin(i/17+x));d.ellipse((X-s,Y-s,X+s,Y+s),fill=c)
        x+=w+gap
def card(w,h,seed=1):   # corrugated cardboard
    base=np.array(C('#b98a55'),'f4');n=(noise(h,w,40)-.5)*14+(noise(h,w,5)-.5)*12+rng.normal(size=(h,w))*4;y=np.arange(w)[None,:];n=n+4*np.sin(y/9.5);a=base[None,None]+n[...,None]*np.array([1,.95,.8]);return Image.fromarray(np.clip(a,0,255).astype('u1'))
K='#1c1a22'
def sign(fn,fnc,w=1200,h=900):im=card(w,h);fnc(im);im.save(fn)
def s1(im):kid(im,'WAITING',600,70,215,K,34,1,3,1010);kid(im,'FOR',560,345,200,K,34,1,4);kid(im,'MUM',600,600,235,'#c4142c',40,1,5)
sign('sign1.png',s1)
def s2(im):
    kid(im,'WAITING FOR MUM',600,90,150,K,22,1,3,1000);d=ImageDraw.Draw(im)
    for y0,y1,s in((120,205,1),(215,135,2)):
        r=np.random.default_rng(s);X=np.linspace(70,1130,60);Y=np.linspace(y0,y1,60)+8*np.sin(X/70+s);d.line(list(zip(X,Y)),fill='#98000e',width=20,joint='curve')
    kid(im,"SHE'S",600,310,235,'#98000e',40,1,8);kid(im,'HERE!',600,605,235,'#98000e',40,1,9)
sign('sign2.png',s2)
def s3(im):
    kid(im,'NEXT:',560,70,220,K,34,1,12,900);kid(im,'IGLOO',600,350,235,'#1456c8',40,1,13,1000);d=ImageDraw.Draw(im);cx,cy=600,860
    d.pieslice((cx-240,cy-220,cx+240,cy+220),180,360,fill='#f4f8ff',outline=C(K),width=14)
    for r_ in(80,150):d.arc((cx-r_*1.5,cy-r_*1.36,cx+r_*1.5,cy+r_*1.36),180,360,fill=C('#7aa4d8'),width=8)
    for a in(-60,-25,25,60):d.line([(cx+80*math.sin(math.radians(a)),cy-70*math.cos(math.radians(a))),(cx+232*math.sin(math.radians(a)),cy-212*math.cos(math.radians(a)))],fill=C('#7aa4d8'),width=8)
    d.pieslice((cx-85,cy-105,cx+85,cy+105),180,360,fill=C(K))
sign('sign3.png',s3)
# the drawing on the fridge
def crayon(im,layer,c,rough=.42):
    a=np.asarray(layer.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255;h,w=a.shape;g=.55*noise(h,w,3)+.30*noise(h,w,7)+.15*noise(h,w,26);g=np.clip((g-.30)/.22,0,1);a=a*(1-rough+rough*g);b=np.asarray(im,'f4');return Image.fromarray(np.clip(b*(1-a[...,None])+np.array(C(c),'f4')*a[...,None],0,255).astype('u1'))
w,h=1100,1500;im=Image.fromarray(np.clip(np.array(C('#fbf8ef'),'f4')+(noise(h,w,6)[...,None]-.5)*6,0,255).astype('u1'))
def L_():l=Image.new('L',(w,h),0);return l,ImageDraw.Draw(l)
def wob(d,pts,wd,fill=255):
    for a,b in zip(pts,pts[1:]):d.line([a,b],fill=fill,width=wd);d.ellipse((a[0]-wd/2,a[1]-wd/2,a[0]+wd/2,a[1]+wd/2),fill=fill)
def circ(d,cx,cy,r,wd,turns=1.1,s=0):wob(d,[(cx+(r+6*math.sin(3*t+s))*math.cos(t),cy+(r+6*math.sin(2*t+s))*math.sin(t)) for t in np.linspace(s,s+6.283*turns,70)],wd)
def scrib(d,x0,x1,y0,y1,step,wd,fn=None):
    p=[];y=y0;k=0
    while y<y1:
        a,b=(x0,x1) if fn is None else fn(y)
        if b>a:p.append((a if k%2 else b,y+rng.normal()*4))
        y+=step;k+=1
    wob(d,p,wd)
l,d=L_();scrib(d,40,1060,1215,1300,22,20);im=crayon(im,l,'#49a7e0',.5)      # snow line
l,d=L_();kid(l,'SATURDAY!',550,70,175,255,30,1,21,960);im=crayon(im,l,'#d8202c',.35)
l,d=L_();circ(d,560,1010,215,22,1.15,.4);circ(d,560,660,150,22,1.15,1);circ(d,560,425,105,22,1.12,2);im=crayon(im,l,'#1f6fd0',.4)
l,d=L_();scrib(d,0,0,520,575,14,20,lambda y:(450,672));wob(d,[(640,560),(700,690),(676,760)],34);im=crayon(im,l,'#d8202c')
l,d=L_();wob(d,[(560,425),(690,452),(560,462)],26);wob(d,[(566,440),(660,452)],24);im=crayon(im,l,'#f07a10',.25)
l,d=L_();[d.ellipse((x-15,y-15,x+15,y+15),fill=255) for x,y in((522,395),(600,392),(560,610),(560,680),(560,750))];wob(d,[(505,480),(540,508),(590,506),(622,478)],16);wob(d,[(420,640),(260,540)],20);wob(d,[(312,572),(290,500)],16);wob(d,[(700,640),(850,530)],20);wob(d,[(800,566),(850,600)],16);im=crayon(im,l,'#33241c',.2)
def person_(x,y,s,c,hc,skirt):
    global im
    l,d=L_();circ(d,x,y-190*s,62*s,14);wob(d,[(x-24*s,y-198*s),(x-22*s,y-196*s)],12);wob(d,[(x+22*s,y-198*s),(x+24*s,y-196*s)],12);wob(d,[(x-30*s,y-170*s),(x,y-152*s),(x+30*s,y-172*s)],10);wob(d,[(x-20*s,y+80*s),(x-24*s,y+190*s)],14);wob(d,[(x+20*s,y+80*s),(x+24*s,y+190*s)],14);im=crayon(im,l,'#33241c',.2)
    l,d=L_();scrib(d,0,0,y-120*s,y+90*s,11,14,lambda q:(x-(30+(q-y+120*s)/(210*s)*(60 if skirt else 22))*s,x+(30+(q-y+120*s)/(210*s)*(60 if skirt else 22))*s));wob(d,[(x-34*s,y-90*s),(x-120*s,y-150*s)],18);wob(d,[(x+34*s,y-90*s),(x+120*s,y-150*s)],18);im=crayon(im,l,c)
    l,d=L_();n=[(x+70*s*math.cos(a)*(1+.1*(i%2)),y-195*s+70*s*math.sin(a)*(1+.12*(i%2))) for i,a in enumerate(np.linspace(math.pi*(.95 if not skirt else .75),math.pi*(2.05 if not skirt else 2.25),26))];wob(d,n,24);im=crayon(im,l,hc)
person_(190,1040,.80,'#18a050','#8a4a1a',False);person_(925,960,1.12,'#8a30b8','#5a2c10',True)
l,d=L_();kid(l,'me + mum',560,1345,100,255,20,1,31,700);im=crayon(im,l,'#1a8a3c',.3)
for x,y in((170,300),(250,450),(930,310),(840,430),(120,640),(990,560),(400,330)):
    l,d=L_();[wob(d,[(x-26*math.cos(a),y-26*math.sin(a)),(x+26*math.cos(a),y+26*math.sin(a))],9) for a in(0,1.05,2.1)];im=crayon(im,l,'#49a7e0',.3)
im.save('drawing.png')
# packs
def pea_field(im,box,n,rm=(20,32)):
    d=ImageDraw.Draw(im);x0,y0,x1,y1=box
    P=sorted([(rng.uniform(x0,x1),rng.uniform(y0,y1),rng.uniform(*rm)) for _ in range(n)],key=lambda p:p[1])
    for x,y,r in P:
        g=rng.uniform(.85,1.1);d.ellipse((x-r,y-r+4,x+r,y+r+6),fill=(24,70,16));d.ellipse((x-r,y-r,x+r,y+r),fill=tuple(int(min(255,q*g)) for q in(82,160,44)));d.ellipse((x-r*.7,y-r*.8,x+r*.45,y+r*.3),fill=tuple(int(min(255,q*g)) for q in(120,196,70)));d.ellipse((x-r*.45,y-r*.6,x-r*.1,y-r*.25),fill=(214,240,176))
def ctext(d,tx,cx,y,f,c,sw=0,sc=None):d.text((cx-f.getlength(tx)/2,y),tx,font=f,fill=c,stroke_width=sw,stroke_fill=sc or c)
im=Image.new('RGB',(900,1200),C('#0f7a3a'));pea_field(im,(0,560,900,1200),900);d=ImageDraw.Draw(im);d.ellipse((-160,-330,1060,640),fill='#f7f3df');d.ellipse((-160,-330,1060,622),fill='#0f8a42');ctext(d,'GARDEN',450,120,F(120),'#f7f3df');ctext(d,'PEAS',450,235,F(262),'#ffe14a');ctext(d,'900 g',450,520,F(60),'#f7f3df');im.save('peas.png')
im=Image.new('RGB',(900,1300),C('#f07a14'));d=ImageDraw.Draw(im);d.rectangle((0,0,900,470),fill='#123a7c');ctext(d,'FISH',450,30,F(230),'#ffffff');ctext(d,'FINGERS',450,262,F(158),'#ffd23c')
for i,(x,y,a) in enumerate(((430,720,-12),(470,880,4),(420,1050,-6))):
    l=Image.new('RGBA',(720,200),(0,0,0,0));e=ImageDraw.Draw(l);e.rounded_rectangle((20,40,700,180),30,fill='#a4560e');e.rounded_rectangle((20,24,700,160),30,fill='#e8a030')
    for _ in range(420):q,p=rng.uniform(30,690),rng.uniform(32,152);z=rng.uniform(3,8);e.ellipse((q-z,p-z,q+z,p+z),fill=('#f6c660','#cf8420','#ffd98a')[rng.integers(3)])
    l=l.rotate(a,expand=True,resample=Image.BICUBIC);im.paste(l,(int(x-l.width/2),int(y-l.height/2)),l)
d.ellipse((640,1090,860,1270),fill='#d8202c');ctext(d,'x 24',750,1138,F(76),'#fff');im.save('fish.png')
im=Image.new('RGB',(1200,700),C('#ff5a8c'));d=ImageDraw.Draw(im)
for i in range(8):d.polygon([(i*160-60,700),(i*160+20,700),(i*160+190,0),(i*160+110,0)],fill='#ff7aa4')
ctext(d,'ICE',420,40,F(250),'#fff');ctext(d,'LOLLIES',440,310,F(190),'#ffe14a')
for x,c in((900,'#e8202c'),(1050,'#1f9ae0')):d.rounded_rectangle((x-56,90,x+56,480),56,fill=c);d.rectangle((x-14,480,x+14,620),fill='#e8c48c')
im.save('lolly.png')
im=Image.new('RGB',(1600,420),C('#fff3c8'));d=ImageDraw.Draw(im)
for k in(0,800):ctext(d,'VANILLA',k+400,90,F(170),'#7a3a14');ctext(d,'ICE CREAM',k+400,280,F(74),'#d8202c')
d.rectangle((0,0,1600,46),fill='#d8202c');d.rectangle((0,374,1600,420),fill='#d8202c');im.save('tub.png')
im=Image.new('RGB',(900,1100),C('#6a1f8c'));d=ImageDraw.Draw(im)
for _ in range(420):
    x,y=rng.uniform(0,900),rng.uniform(430,1100);r=rng.uniform(28,46);c=((190,20,50),(60,40,120),(150,16,70))[rng.integers(3)];d.ellipse((x-r,y-r,x+r,y+r),fill=tuple(int(q*.5) for q in c));d.ellipse((x-r*.9,y-r*.95,x+r*.8,y+r*.7),fill=c);d.ellipse((x-r*.5,y-r*.6,x-r*.1,y-r*.2),fill=tuple(min(255,q+90) for q in c))
d.rectangle((0,0,900,430),fill='#6a1f8c');ctext(d,'BERRY',450,60,F(180),'#fff');ctext(d,'MIX',450,230,F(180),'#ffb3d8');im.save('berry.png')
T=Image.new('RGB',(2000,1000),'#444');x=0
for f,wd in(('sign1',400),('sign2',400),('sign3',400),('drawing',330),('peas',330)):a=Image.open(f+'.png').convert('RGB');a.thumbnail((wd,480));T.paste(a,(x,10));x+=a.width+10
x=0
for f in('fish','lolly','tub','berry'):a=Image.open(f+'.png').convert('RGB');a.thumbnail((480,480));T.paste(a,(x,510));x+=a.width+10
T.save('tex.jpg')
