import numpy as np,cv2,glob,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
AB=lambda s:ImageFont.truetype([p for p in fl if 'ExtraBold' in p and 'Italic' not in p and 'Display' not in p][0],s)
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
import os
SE=lambda s:ImageFont.truetype(next(p for p in glob.glob('/usr/share/fonts/**/*erif*old*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*erif*.ttf',recursive=True) if 'ans' not in os.path.basename(p) and 'talic' not in p),s)
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.ones((h,w,3),'f4')*np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4');a+=r.normal(size=(h,w,1))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)[...,None]*g;return Image.fromarray(a.clip(0,255).astype('u1'))
def rich(im,p,k=1.3,g=1.25):
    x=np.asarray(im.convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*k,0,1)**g;o=Image.fromarray((x*255).astype('u1'))
    if im.mode=='RGBA':o.putalpha(im.getchannel('A'))
    o.save(p)
def hand(d,x,y,s,f,c,sw=3):d.text((x,y),s,font=f,fill=c,anchor='mm',stroke_width=sw,stroke_fill=c)
def fit(s,F,w,sz):
    while F(sz).getlength(s)>w:sz-=4
    return F(sz)
# luggage tags: portrait, corners cut at the top, a ring hole; lines of handwriting, the last one big and red
def tag(name,c,lines,last,lc='#c8101e',ink='#1c2c5a',W=520,H=760,big=190,rim=None):
    im=paper(W,H,c,4,hash(name)%99).convert('RGBA');d=ImageDraw.Draw(im);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(110,0),(W-110,0),(W,120),(W,H),(0,H),(0,120)],fill=255);ImageDraw.Draw(m).ellipse((W/2-24,52,W/2+24,100),fill=0)
    d.ellipse((W/2-46,30,W/2+46,122),outline='#b8863a',width=20)
    if rim:d.line([(110,8),(W-110,8),(W-8,122),(W-8,H-8),(8,H-8),(8,122),(110,8)],fill=rim,width=18,joint='curve')
    n=len(lines);bot=H-190 if last else H-60;hh=(bot-150)/n
    for i,s in enumerate(lines):hand(d,W/2,150+hh*(i+.5),s,fit(s,CV,W-70,int(min(170,hh*1.02))),ink)
    if last:hand(d,W/2,H-108,last,fit(last,CV,W-110,big),lc,5)
    im.putalpha(m);rich(im,name+'.png')
tag('t_dad','#fff6df',["For a","special","occasion!"],"x Dad",rim='#d9a02a',big=170)
tag('t_house','#ffd23c',["New","house!"],"WARM")
tag('t_baby','#ff9fbe',["The","baby!"],"WARM")
tag('t_ny','#7fd6ff',["New","Year's","Eve"],"WARM")
tag('t_cat','#ff8a4a',["The cat's","birthday"],"STILL WARM",ink='#4a1408',lc='#7a0010')
tag('t_x1','#b9f08a',["Dad's","70th"],"WARM");tag('t_x2','#ffffff',["Christmas","2024"],"WARM");tag('t_x3','#ffb3d0',["Driving","test","(3rd go)"],"WARM");tag('t_x4','#ffd23c',["A Tuesday.","We tried."],"WARM");tag('t_x5','#9fe6da',["Easter"],"WARM");tag('t_x6','#d7b8ff',["New","job!"],"WARM");tag('t_x7','#ff7d6b',["New Year","AGAIN"],"WARM",ink='#4a0a10',lc='#7a0010')
tag('t_cold','#dff4ff',["New Year","2027"],"COLD!",lc='#0a55c8',big=210,rim='#2f8fe8')
# bottle label (wraps 150 degrees), neck band
im=paper(1400,860,'#fbf1d8',4,3);d=ImageDraw.Draw(im);d.rectangle((20,20,1380,840),outline='#b98421',width=16);d.rectangle((48,48,1352,812),outline='#b98421',width=5)
d.text((700,170),"CHAMPAGNE",font=SE(92),fill='#8a5c10',anchor='mm');d.text((700,385),"Plus Tard",font=SE(236),fill='#141a2e',anchor='mm');d.line((330,545,1070,545),fill='#b98421',width=8);d.text((700,640),"BRUT",font=SE(110),fill='#8a5c10',anchor='mm');d.text((700,750),"mis en bouteille un jour ou l'autre",font=SE(44),fill='#5a4a2a',anchor='mm');rich(im,'label.png',1.2,1.2)
# DAD on glass (alpha) and on the coaster
im=Image.new('RGBA',(900,460),(0,0,0,0));d=ImageDraw.Draw(im);d.text((450,215),"DAD",font=AB(330),fill='#ffffff',anchor='mm',stroke_width=16,stroke_fill='#12307e');im.save('dadg.png')
im=paper(900,900,'#d8a765',14,5);d=ImageDraw.Draw(im);r=random.Random(3)
for _ in range(2600):x,y=r.randrange(900),r.randrange(900);s=r.randrange(2,8);d.ellipse((x,y,x+s,y+s),fill=r.choice(('#a87434','#e9c48c','#8c5c28')))
d.ellipse((60,60,840,840),outline='#1a3fae',width=22);d.text((450,450),"DAD",font=AB(290),fill='#1a3fae',anchor='mm');rich(im,'coaster.png',1.2,1.2)
im=paper(900,900,'#d8a765',14,5);im.crop((0,0,400,400)).save('cork.png')
# cardboard box
im=paper(1100,800,'#c08e54',7,7);d=ImageDraw.Draw(im);d.rectangle((590,0,690,190),fill='#d9b27c');hand(d,640,300,"KITCHEN",AB(108),'#141414',2);hand(d,640,470,"(fragile!)",CV(150),'#141414',3);rich(im,'boxk.png',1.25,1.25)
# blocks
for ch,c in zip("BABY!",('#ff4a6e','#ffc21e','#19a7e0','#44b84a','#ff4a6e')):
    im=paper(400,400,'#fff3da',5,9);d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,374,374),40,outline=c,width=26);d.text((200,200),ch,font=AB(250),fill=c,anchor='mm');rich(im,f'blk_{ord(ch)}.png',1.2,1.2)
# frozen peas
im=Image.new('RGB',(800,1050),'#1c9a3c');d=ImageDraw.Draw(im);r=random.Random(5)
for _ in range(900):x,y=r.randrange(-20,800),r.randrange(500,1050);s=r.randrange(40,62);g=r.randrange(130,215);d.ellipse((x,y,x+s,y+s),fill=(int(g*.42),g,40),outline=(20,90,20),width=3);d.ellipse((x+s*.22,y+s*.18,x+s*.42,y+s*.36),fill=(200,255,170))
d.rectangle((0,60,800,560),fill='#ffffff');d.text((400,200),"FROZEN",font=AB(130),fill='#0b57b8',anchor='mm');d.text((400,400),"PEAS",font=AB(270),fill='#12913a',anchor='mm');rich(im,'peas.png',1.2,1.2)
# clock face 23:59
im=paper(800,800,'#fffaf0',2,4);d=ImageDraw.Draw(im)
for h in range(60):
    a=h*math.pi/30;R=370;l=60 if h%5==0 else 22;d.line((400+R*math.sin(a),400-R*math.cos(a),400+(R-l)*math.sin(a),400-(R-l)*math.cos(a)),fill='#15182a',width=16 if h%5==0 else 6)
for h in(12,3,6,9):a=h*math.pi/6;d.text((400+250*math.sin(a),400-250*math.cos(a)),str(h),font=AB(110),fill='#15182a',anchor='mm')
im.save('face.png')
# check tea towel
n=1024;a=np.ones((n,n,3),'f4')*250;x=np.arange(n);s=((x//64)%2)[:,None];s2=((x//64)%2)[None,:];b=np.array([230,45,60],'f4');k=(.5*s+.5*s2)[...,None];a=a*(1-k)+b*k;Image.fromarray(a.clip(0,255).astype('u1')).save('towel.png')
# jar labels, milk, sardine lid, cereal
def lab(n,w,h,c,t,tc='#1c2c5a',sz=200):
    im=paper(w,h,c,3,2);d=ImageDraw.Draw(im);d.rectangle((14,14,w-14,h-14),outline=tc,width=10);hand(d,w/2,h/2,t,fit(t,CV,w-90,sz),tc,4);rich(im,n+'.png',1.2,1.2)
lab('l_rice',700,360,'#fff6df','Rice');lab('l_pasta',700,360,'#fff6df','Pasta');lab('l_tea',700,360,'#fff6df','Tea');lab('l_jam',600,340,'#ffffff','Jam','#b3122a')
im=paper(700,900,'#ffffff',2,2);d=ImageDraw.Draw(im);d.rectangle((0,480,700,900),fill='#1f74e0');d.text((350,270),"MILK",font=AB(230),fill='#1f74e0',anchor='mm');rich(im,'milk.png',1.2,1.2)
im=paper(700,260,'#fff27a',2,2);d=ImageDraw.Draw(im);hand(d,350,130,"champagne?",fit("champagne?",CV,620,190),'#1c2c5a',4);rich(im,'postit.png',1.2,1.1)
