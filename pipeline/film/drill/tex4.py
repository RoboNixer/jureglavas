from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np,random,math
random.seed(7);rng=np.random.default_rng(7)
PX=4400;BW,BH,BZ=1.0,1.24,.05;W,H=int(BW*PX),int(BH*PX)
def hw(s,b=1):
    f=ImageFont.truetype('caveat.ttf',s)
    try:f.set_variation_by_axes([700 if b else 500])
    except Exception as e:print(e)
    return f
P=lambda x,z:((x+BW/2)*PX,(BZ+BH-z)*PX)
lo=np.asarray(Image.fromarray((rng.random((60,48))*255).astype('u1')).resize((W,H),Image.BICUBIC),'f4')/255
gr=np.asarray(Image.fromarray((rng.random((H//6,W//6))*255).astype('u1')).resize((W,H),Image.BICUBIC),'f4')/255
base=np.array([30,82,190],'f4')*(0.86+.20*lo+.10*(gr-.5))[...,None]
im=Image.fromarray(np.clip(base,0,255).astype('u1'));del base,lo
# holes, 25 mm apart, with a lit lower lip
d=ImageDraw.Draw(im);st=.025*PX;r=.0031*PX
for i in range(1,40):
    for j in range(1,50):
        x,y=i*st,j*st+.5*st-.5*st
        if y>H-20:continue
        d.ellipse((x-r-3,y-r+4,x+r+3,y+r+9),fill=(52,104,205));d.ellipse((x-r-3,y-r-7,x+r+3,y+r),fill=(16,42,110));d.ellipse((x-r,y-r,x+r,y+r),fill=(5,10,26))
def brushy(mask,op=.96,seed=0):
    n=np.asarray(Image.fromarray((np.random.default_rng(seed).random((mask.height//22+1,mask.width//22+1))*255).astype('u1')).resize(mask.size,Image.BICUBIC),'f4')/255
    a=np.asarray(mask,'f4')*np.clip(op+(n-.62)*.55,0,1);return Image.fromarray(np.clip(a,0,255).astype('u1'))
names='level saw sd1 sd2 hammer drill brush trowel pliers spanner'.split()
dm=None
for k in names:
    a=Image.open(f'mk/{k}.png').getchannel('A').point(lambda v:255 if v>90 else 0)   # 1600x1984 for BW*... x BH
    # ortho: height 1984 = BH, width 1600 = 1.0 m
    s=1600;a=a.resize((1600,1984))
    fil=a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    o=fil.filter(ImageFilter.GaussianBlur(7)).point(lambda v:255 if v>14 else 0).filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>128 else 0)
    i=o
    for _ in range(3):i=i.filter(ImageFilter.MinFilter(5))
    line=ImageChops.subtract(o,i).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4)).point(lambda v:min(255,max(0,int((v-90)*4))))
    if k=='drill':
        dm=i.copy();b_=i.resize((W,H),Image.BICUBIC);im.paste((22,62,150),(0,0),b_)
    im.paste((250,247,236),(0,0),brushy(line,.97,len(k)))
# chalk tally marks inside the drill's outline
dr=np.asarray(dm.resize((W//4,H//4)))>128;ch=Image.new('L',(W,H),0);c=ImageDraw.Draw(ch);groups=0
SC=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 1.5
gw,gh=.0215*SC,.0215*SC
def ok(x0,z0,x1,z1):
    a,b=P(x0,z1);e,f=P(x1,z0);q=dr[int(b/4):int(f/4),int(a/4):int(e/4)];return q.size and q.mean()>.985
z=.72
while z>.40:
    x=-.20
    while x<.20:
        if ok(x-.002,z-gh+.001,x+gw-.001,z-.001):
            if groups>=21:x+=gw;continue
            for k in range(4 if groups<20 else 2):
                xx=x+.0025*SC+k*.0042*SC+random.uniform(-.0004,.0004);a=P(xx+random.uniform(-.0006,.0006),z-.003*SC-random.uniform(0,.0008));b=P(xx+random.uniform(-.0006,.0006),z-gh+.0045*SC+random.uniform(0,.0008));c.line([a,b],fill=255,width=int(.0020*PX))
            if groups<20:c.line([P(x+.0002,z-gh+.0075*SC),P(x+.0175*SC,z-.0065*SC)],fill=255,width=int(.0020*PX))
            groups+=1;x+=gw
        else:x+=.002
    z-=gh+.0004
print('tally groups',groups)
ch=ch.filter(ImageFilter.GaussianBlur(1.5));n=rng.random((H//3+1,W//3+1));n=np.asarray(Image.fromarray((n*255).astype('u1')).resize((W,H),Image.BILINEAR),'f4')/255
a=np.asarray(ch,'f4')*np.clip(1.25-(n>.72)*.75,0,1);im.paste((255,244,200),(0,0),Image.fromarray(np.clip(a,0,255).astype('u1')))
# painted names
d=ImageDraw.Draw(im)
for t,x,z,s in(('drill',.085,.447,.040),('hammer',.262,.352,.030),('saw',-.02,.795,.030),('level',0,.985,.028)):
    l=Image.new('L',(1600,500),0);ImageDraw.Draw(l).text((800,250),t,font=hw(int(s*PX*1.05)),fill=255,anchor='mm',stroke_width=3 if t=='drill' else 1);a,b=P(x,z);im.paste((250,247,236),(int(a)-800,int(b)-250),brushy(l,.98,3))
im.save('board.png',compress_level=1);im.resize((1000,1240)).save('board_s.jpg')
def tapeimg(fn,t,c,ink,s=210,sz=(900,820)):
    w,h=sz;n=rng.normal(size=(h//4,w//4));n=np.kron(n,np.ones((4,4)))[:h,:w,None]*4;q=np.sin(np.arange(w)/5.5)[None,:,None]*2.5;b=np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')+n+q;i=Image.fromarray(np.clip(b,0,255).astype('u1'));dd=ImageDraw.Draw(i)
    y=h/2-(len(t)-1)*s*.40
    for l in t:dd.text((w/2,y),l,font=hw(s),fill=ink,anchor='mm',stroke_width=5);y+=s*.80
    i.save(fn)
tapeimg('tape.png',["GRAN'S!","Sunday!!"],'#f3e3b0','#1b2f66',265)
for k in(1,2,3):tapeimg(f'spare{k}.png',['spare']+([str(k)] if k>1 else []),'#f6ead0','#1b2f66',330)
w,h=1150,1500;n=rng.normal(size=(h//2,w//2));n=np.kron(n,np.ones((2,2)))[...,None]*2.4;i=Image.fromarray(np.clip(np.array([250,232,190],'f4')+n,0,255).astype('u1'));dd=ImageDraw.Draw(i);dd.rectangle((45,45,w-45,h-45),outline='#d8433c',width=16);dd.ellipse((w/2-48,90,w/2+48,186),fill='#4a2a20')
dd.text((w/2,520),'Sunday?',font=hw(330),fill='#1b2f66',anchor='mm',stroke_width=10)
cx,cy,R=w/2,1040,250;dd.ellipse((cx-R,cy-R,cx+R,cy+R),outline='#1b2f66',width=30);[dd.ellipse((cx+s*88-24,cy-105,cx+s*88+24,cy-25),fill='#1b2f66') for s in(-1,1)];dd.arc((cx-135,cy-105,cx+135,cy+145),20,160,fill='#1b2f66',width=30);i.save('tag.png')
