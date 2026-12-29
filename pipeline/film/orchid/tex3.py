from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random,math,numpy as np,glob
random.seed(3);rng=np.random.default_rng(3)
def hw(s,b=1):
    f=ImageFont.truetype('caveat.ttf',s)
    try:f.set_variation_by_axes([700 if b else 500])
    except Exception as e:print(e)
    return f
IF=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def F(s,w='Bold'):return ImageFont.truetype([p for p in IF if w in p and 'Italic' not in p and 'Display' not in p][0],s)
def paper(w,h,c):
    n=rng.normal(size=(h//2,w//2));n=np.kron(n,np.ones((2,2)))[:h,:w,None]*2.2;b=np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')+n
    return Image.fromarray(np.clip(b,0,255).astype('u1'))
# petals: u along (bottom->top = base->tip), v across
def petal(fn,base,edge,vein,vk,spot=0):
    W,H=256,256;y,x=np.mgrid[0:H,0:W];u=1-y/H;v=(x/W-.5)*2;b,e,vn=[np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4') for c in(base,edge,vein)]
    k=np.clip(u*1.9,0,1)[...,None]**.7;im=b*(1-k)+e*k
    ve=0
    for j in range(-6,7):
        c0=j*.16*(u**.55)*1.05;ve=ve+np.exp(-((v-c0)/.018)**2)*(.6+.4*np.sin(u*9+j))
    ve=np.clip(ve*vk*np.clip(1.15-u,0,1),0,1)[...,None];im=im*(1-ve)+vn*ve
    if spot:
        s=np.zeros((H,W))
        for _ in range(spot):
            cx,cy,r=random.uniform(60,196),random.uniform(110,250),random.uniform(3,7);s=np.maximum(s,np.exp(-(((x-cx)**2+(y-cy)**2)/r**2)))
        im=im*(1-s[...,None]*.8)+vn*s[...,None]*.8
    Image.fromarray(np.clip(im,0,255).astype('u1')).save(fn)
petal('pw.png','#e9f0c4','#fffdf8','#cfd2b0',.35);petal('pp.png','#fbe3ee','#e0539a','#a81e66',.55);petal('lw.png','#f7c62e','#c21c6b','#8a0f45',.5,30);petal('lp.png','#ffd23a','#8f0f4e','#5e0732',.5,30);petal('lf.png','#6f9a3a','#3f7a34','#9fc06a',.25)
petal('lfp.png','#4fae3f','#3aa03a','#7fd06a',.5)
# Vera's note
def note(fn,lines,w,h,c='#fff6dc',lined=0,ink='#23407a'):
    im=paper(w,h,c);d=ImageDraw.Draw(im)
    if lined:
        for y in range(150,h,lined):d.line((0,y,w,y),fill='#a9c3dc',width=3)
        d.line((90,0,90,h),fill='#e59a9a',width=3)
    for tx,x,y,s,co in lines:
        f=hw(s)
        if x is None:x=(w-f.getlength(tx))/2
        d.text((x,y),tx,font=f,fill=co or ink)
    return im,d
im,d=note('',[('ONE JOB!',None,40,215,'#c9263f'),('Water my orchid',None,275,138,None),('every SUNDAY.',None,415,160,None),('Thank you! Vera x',None,610,118,None)],900,780)
d.line((150,268,745,258),fill='#c9263f',width=9);im.save('note1.png')
im,d=note('',[('How tall is she?',120,26,132,'#c9263f'),('January',130,190,128,None),('42 cm',540,190,128,None),('February',130,330,128,None),('42 cm',540,330,128,None),('March',130,470,128,None),('42 cm',540,470,128,None),('April',130,610,128,None),('42 cm?!',530,610,122,None),('More plant food!',118,778,122,'#c9263f')],900,930,'#fffdf4',140)
d.line((120,898,760,888),fill='#c9263f',width=8);im.save('note2.png')
im,d=note('',[('So beautiful!',None,40,165,None),('Vera x',None,215,130,None)],760,400,'#ffe27a');im.save('note3.png')
# shop tag
im=paper(620,900,'#fbfbf8');d=ImageDraw.Draw(im);d.rectangle((0,0,620,250),fill='#d92f3a')
for y,t,f,c in((150,'100%',F(108,'Black'),'#fff'),(365,'PLASTIC',F(136,'Black'),'#1a1a1a'),(500,'Artificial orchid',F(66,'SemiBold'),'#333'),(590,'DO NOT WATER',F(70,'ExtraBold'),'#d92f3a')):d.text((310,y),t,font=f,fill=c,anchor='mm')
x=80
while x<540:
    w=random.choice((4,4,7,11));d.rectangle((x,680,x+w,820),fill='#111');x+=w+random.choice((5,7,10))
d.ellipse((285,22,335,72),fill='#5a1216');im.save('tag.png')
# plant food label
im=Image.new('RGB',(800,560),'#1f8f4d');d=ImageDraw.Draw(im);d.rectangle((0,400,800,560),fill='#f6d33c')
d.text((400,130),'ORCHID',font=F(140,'Black'),fill='#fff',anchor='mm');d.text((400,290),'FOOD',font=F(170,'Black'),fill='#fff',anchor='mm');d.text((400,480),'Grow! Grow! Grow!',font=F(72,'ExtraBold'),fill='#14532d',anchor='mm');im.save('food.png')
# frost (alpha) for the panes
n=512;y,x=np.mgrid[0:n,0:n]/n;e=np.minimum(np.minimum(x,1-x)*1.2,np.minimum(1-y,y*2.2));q=np.zeros((n,n))
for s in(4,8,16,32,64,128):q+=np.asarray(Image.fromarray(rng.random((s,s)).astype('f4')).resize((n,n),Image.BICUBIC))/6
a=np.clip((.20-e)/.16+(q-.5)*2.2,0,1)*np.clip((.34-e)/.14,0,1);Image.fromarray(np.dstack([np.full((n,n,3),245,'u1'),(a*235).astype('u1')])).save('frost.png')
S=Image.new('RGB',(1500,700),'#777');xx=0
for f in('note1','note2','note3','tag','food','pw','pp','lw'):
    i=Image.open(f+'.png').convert('RGB');i.thumbnail((300,340));S.paste(i,(xx%1500,xx//1500*350));xx+=310 if xx%1500<1190 else 1500-xx%1500
S.save('texsheet.jpg')
