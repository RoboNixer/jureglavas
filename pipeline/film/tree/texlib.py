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
def crayon(im,layer,c,rough=.42):
    a=np.asarray(layer.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255;h,w=a.shape;g=.55*noise(h,w,3)+.30*noise(h,w,7)+.15*noise(h,w,26);g=np.clip((g-.30)/.22,0,1);a=a*(1-rough+rough*g);b=np.asarray(im,'f4');return Image.fromarray(np.clip(b*(1-a[...,None])+np.array(C(c),'f4')*a[...,None],0,255).astype('u1'))
def L_(w,h):l=Image.new('L',(w,h),0);return l,ImageDraw.Draw(l)
def wob(d,pts,wd,fill=255):
    for a,b in zip(pts,pts[1:]):d.line([a,b],fill=fill,width=wd);d.ellipse((a[0]-wd/2,a[1]-wd/2,a[0]+wd/2,a[1]+wd/2),fill=fill)
G['K']=[[(.05,0),(.04,1)],[(.74,.02),(.08,.55),(.80,1)]];G['V']=[[(0,0),(.40,1),(.84,0)]];G['P']=[[(.05,1),(.05,.0)]+arc(.32,.28,.42,.28,-80,95)+[(.08,.54)]];G['J']=[[(.6,0),(.6,.7)]+arc(.33,.72,.27,.27,0,170)]
def hw(s,wt=700):f=ImageFont.truetype('caveat.ttf',s);f.set_variation_by_axes([wt]);return f
