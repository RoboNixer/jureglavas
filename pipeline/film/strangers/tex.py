# photos cropped + the shop label, Mum's notes, name cards, stocking names, wallpaper, loo tiles
import numpy as np,cv2,math,glob,os,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
FB=[p for p in glob.glob('/usr/share/fonts/**/*.*tf',recursive=True)];AB_=[p for p in FB if 'ArchivoBlack' in p.replace(' ','')][0];AB=lambda s:ImageFont.truetype(AB_,s)
IN=lambda s,w='Bold':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
SE_=[p for p in FB if any(k in os.path.basename(p) for k in('PlayfairDisplay','Playfair','EBGaramond','Lora','CormorantGaramond','DejaVuSerif','LiberationSerif'))];print(SE_[:6])
def hx(c):return tuple(int(c[i:i+2],16) for i in(1,3,5))
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=2
    return f(s)
def hand(d,x,y,s,f,fill='#1d2f6f',sw=2):d.text((x,y),s,font=f,fill=fill,anchor='mm',stroke_width=sw,stroke_fill=fill)
box_=(100,215,1100,1465)
st=Image.open('stock0.jpg').crop(box_);l=Image.new('RGB',(430,250),'#fffdf6');d=ImageDraw.Draw(l);d.rectangle((0,0,430,66),fill='#d8232f');d.text((215,34),'SAMPLE PHOTO',font=fit(IN,'SAMPLE PHOTO',380,60),fill='#fff',anchor='mm');d.text((22,112),'Frame 8 x 10 in',font=IN(38),fill='#222',anchor='lm');d.text((22,186),'£6.99',font=IN(86,'ExtraBold'),fill='#111',anchor='lm')
x=292;r=random.Random(4)
while x<408:w=r.choice((3,3,5,8));d.rectangle((x,140,x+w,226),fill='#111');x+=w+r.choice((3,4,6))
S=st.convert('RGBA');q=l.convert('RGBA').resize((375,218),3).rotate(4,expand=True,resample=3);sh=Image.new('RGBA',q.size,(0,0,0,0));sh.putalpha(q.getchannel('A').point(lambda v:v//2));sh=sh.filter(ImageFilter.GaussianBlur(6));S.alpha_composite(sh,(606,1002+8));S.alpha_composite(q,(600,1002));S.convert('RGB').save('stock.jpg',quality=95);st.save('stock_nl.jpg',quality=95)
Image.open('us.jpg').crop(box_).save('usc.jpg',quality=95)
def note(name,w,h,c,L,seed=3):
    im=paper(w,h,c,4,seed);d=ImageDraw.Draw(im)
    for x,y,s,sz,col in L:f_=fit(CV,s,w*.84,sz);hand(d,x,y,s,f_,col,sw=max(2,f_.size//42))
    im.save(name)
note('n_who.png',1000,330,'#ffe04a',[(500,150,'Who are these two??',150,'#16255e')]);im=Image.open('n_who.png');d=ImageDraw.Draw(im);d.line([(500,232),(496,300)],fill='#16255e',width=11);d.line([(468,272),(496,304),(528,274)],fill='#16255e',width=11);im.save('n_who.png')
note('n_us.png',800,330,'#ffe04a',[(400,150,"That's us! x",190,'#c4142e')]);im=Image.open('n_us.png');d=ImageDraw.Draw(im);d.line([(400,240),(396,304)],fill='#c4142e',width=11);d.line([(368,276),(396,306),(428,278)],fill='#c4142e',width=11);im.save('n_us.png')
note('n_san.png',600,300,'#fffaf0',[(300,150,'Sandra',230,'#c4142e')]);note('n_kei.png',600,300,'#fffaf0',[(300,150,'Keith',240,'#1c4fa0')])
note('n_ann.png',760,960,'#ffd9c4',[(380,210,'Happy',210,'#c4142e'),(380,380,'Anniversary',190,'#c4142e'),(380,650,'Sandra',200,'#16255e'),(380,800,'& Keith!',200,'#16255e')])
note('n_bday.png',760,960,'#fff3da',[(380,300,'Happy',230,'#1c7f86'),(380,480,'Birthday',230,'#1c7f86'),(380,720,'Mum!',270,'#c4142e')])
note('n_loo.png',900,520,'#ffe04a',[(450,150,'Please knock!',210,'#16255e'),(450,360,"S & K are in",190,'#c4142e')])
# plaque: brass with engraved letters (alpha for the letters only)
f=[p for p in SE_ if p.endswith('LiberationSerif-Bold.ttf')]
im=Image.new('RGBA',(1200,210),(0,0,0,0));d=ImageDraw.Draw(im);F=ImageFont.truetype((f or [AB_])[0],160)
try:F.set_variation_by_axes([800])
except Exception:pass
d.text((600,100),'MUM & ME',font=F,fill='#241405',anchor='mm',stroke_width=3,stroke_fill='#241405');im.save('plaque.png')
for k,c in(('SANDRA','#c4142e'),('KEITH','#1c4fa0'),('MUM','#c4142e'),('ME','#16255e')):
    im=Image.new('RGBA',(700,240),(0,0,0,0));d=ImageDraw.Draw(im);d.text((350,120),k,font=fit(AB,k,660,190),fill=c,anchor='mm');im.save(f'k_{k.lower()}.png')
# wallpaper: periwinkle, paler trellis of leaves, small cream flowers (tile 1024)
T=1024;im=Image.new('RGB',(T*2,T*2),'#6f82ee');d=ImageDraw.Draw(im)
def leaf(x,y,a,s,c):
    P=[(x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a))) for u,v in((0,0),(.25,.17),(.55,.21),(.82,.12),(1,0),(.82,-.12),(.55,-.21),(.25,-.17))];d.polygon(P,fill=c)
for ox in(-1,0,1):
    for oy in(-1,0,1):
        for cx,cy in((512,512),(1536,1536)):
            X,Y=cx+ox*2048,cy+oy*2048
            for k in range(4):
                a=k*math.pi/2+math.pi/4
                for s in range(1,8):
                    r_=s*88;x,y=X+r_*math.cos(a)+26*math.sin(s*1.5)*math.sin(a),Y+r_*math.sin(a)-26*math.sin(s*1.5)*math.cos(a);leaf(x,y,a+(.9 if s%2 else -.9),92,'#a3b1fb')
            for k in range(8):leaf(X,Y,k*math.pi/4+.2,130,'#5b6ddd')
            for k in range(6):
                a=k*math.pi/3;d.ellipse((X+52*math.cos(a)-40,Y+52*math.sin(a)-40,X+52*math.cos(a)+40,Y+52*math.sin(a)+40),fill='#fbf4e4')
            d.ellipse((X-26,Y-26,X+26,Y+26),fill='#ffb52e')
        for cx,cy in((1536,512),(512,1536)):
            X,Y=cx+ox*2048,cy+oy*2048
            for k in range(6):leaf(X,Y,k*math.pi/3,96,'#a9b6fc')
            for k in range(5):a=k*2*math.pi/5;d.ellipse((X+30*math.cos(a)-22,Y+30*math.sin(a)-22,X+30*math.cos(a)+22,Y+30*math.sin(a)+22),fill='#dfe4ff')
im.resize((T,T),3).save('wallp.png')
# loo wallpaper: jade with white cranes? no: simple hand-printed fish scales in jade
im=Image.new('RGB',(1024,1024),'#0f9a80');d=ImageDraw.Draw(im);R_=128
for j in range(-1,18):
    for i in range(-1,6):
        x=i*2*R_+(R_ if j%2 else 0);y=j*64
        for k,(q,c) in enumerate(((R_,'#0b7a66'),(R_-10,'#17ab8f'),(R_-42,'#0f8f78'),(R_-52,'#17ab8f'),(R_-84,'#f6ecd2'),(R_-96,'#17ab8f'))):d.ellipse((x-q,y-q,x+q,y+q),fill=c)
im.save('loow.png')
r=np.random.default_rng(6);n=cv2.resize(r.random((512,5)).astype('f4'),(1024,1024),interpolation=2)*.55+cv2.resize(r.random((170,3)).astype('f4'),(1024,1024),interpolation=2)*.8+cv2.resize(r.random((1024,40)).astype('f4'),(1024,1024),interpolation=2)*.35
X,Y=np.meshgrid(np.arange(1024,dtype='f4'),np.arange(1024,dtype='f4'));n=cv2.remap(n,X,Y+14*np.sin(X/170)+7*np.sin(X/61+1),1,borderMode=2);n=(n-n.min())/(n.max()-n.min());Image.fromarray((120+n*135).astype('u1')).save('grain.png')
for p in('stock.jpg','usc.jpg','wallp.png','loow.png','n_who.png','n_us.png','n_loo.png','n_ann.png'):
    x=np.asarray(Image.open(p).convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*(1.08 if 'wall' in p else 1.30),0,1)**(1.1 if 'wall' in p else 1.30);Image.fromarray((x*255).astype('u1')).save('x_'+p,**({'quality':95} if p.endswith('jpg') else {}))
W=Image.new('RGB',(1500,900),'#999');X=0
for i,p in enumerate(('x_stock.jpg','x_usc.jpg','x_wallp.png','x_loow.png')):q=Image.open(p).convert('RGB');q.thumbnail((370,470));W.paste(q,(i*375,0))
for i,p in enumerate(('n_who.png','n_us.png','n_san.png','n_kei.png','n_ann.png','n_bday.png','n_loo.png','plaque.png','k_sandra.png','k_me.png')):q=Image.open(p).convert('RGBA');q.thumbnail((290,200));W.paste(q,(i%5*300,480+i//5*210),q)
W.save('tex.jpg')
