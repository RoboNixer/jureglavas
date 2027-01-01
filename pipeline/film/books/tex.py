from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
G_='/usr/share/fonts/truetype/google-fonts/';hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
AB=lambda s:ImageFont.truetype('abril.ttf',s);AR=lambda s:ImageFont.truetype(glob.glob(G_+'ofl/archivoblack/*.ttf')[0],s);PF=lambda s:ImageFont.truetype('pf900.ttf',s);FR=lambda s:ImageFont.truetype('fredoka.ttf',s);PM=lambda s:ImageFont.truetype('permanent-marker.ttf',s);HA=lambda s:ImageFont.truetype('homemade-apple.ttf',s);CV=lambda s:ImageFont.truetype('caveat.ttf',s);CR=lambda s,i=0:ImageFont.truetype(G_+'ofl/crimsontext/CrimsonText-%s.ttf'%('Italic' if i else 'Regular'),s)
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
def mid(d,x,y,t,f,c,**k):d.text((x,y),t,font=f,fill=c,anchor='mm',**k)
W,H=930,1410
# title, background, ink, display font, spine lines, drawing
B={}
def bk(k,title,bg,ink,f,draw,sp=None):B[k]=(title,bg,ink,f,draw,sp or title.replace('|',' '))
def d_door(d):
    d.rectangle((315,620,615,1230),fill=hx('#ffd23f'));d.polygon([(315,620),(180,560),(180,1330),(315,1230)],fill=hx('#fff3dc'));d.ellipse((205,930,235,960),fill=hx('#e5402f'));d.polygon([(315,1230),(615,1230),(760,1410),(240,1410)],fill=hx('#ffb52e'))
def d_moon(d):d.ellipse((265,640,665,1040),fill=hx('#ffe9a8'));[d.ellipse((x-7,y-7,x+7,y+7),fill=hx('#ffffff')) for x,y in((150,700),(800,660),(760,1100),(190,1150),(480,1240),(120,920),(850,900))]
def d_table(d):d.rounded_rectangle((170,760,760,815),14,fill=hx('#1b2a5c'));[d.line((x,810,x+o,1230),fill=hx('#1b2a5c'),width=34) for x,o in((250,-30),(680,30))];d.ellipse((400,660,530,765),fill=hx('#e5402f'))
def d_soup(d):
    d.ellipse((165,870,765,1000),fill=hx('#fff6e2'));d.pieslice((165,640,765,1220),0,180,fill=hx('#fff6e2'));d.ellipse((205,885,725,985),fill=hx('#ff7a1f'))
    for x in(330,460,590):d.line([(x+26*math.sin(y/26),y) for y in range(650,850,6)],fill=hx('#fff6e2'),width=20,joint='curve')
    for x,y in((330,930),(470,915),(600,940),(420,955)):d.ellipse((x-24,y-12,x+24,y+12),fill=hx('#4f9a3a'))
def d_hill(d):[d.ellipse((x-420,y,x+420,y+900),fill=hx(c)) for x,y,c in((200,820,'#2f8f6a'),(760,900,'#1f6f58'),(430,1040,'#ffcf5a'))];d.ellipse((600,600,760,760),fill=hx('#ff6a4a'))
def d_cat(d):d.polygon([(290,760),(310,600),(410,700),(520,700),(620,600),(640,760)],fill=hx('#151a30'));d.ellipse((270,670,660,1040),fill=hx('#151a30'));[d.ellipse((x-34,800,x+34,880),fill=hx('#ffe23f')) or d.ellipse((x-9,805,x+9,875),fill=hx('#151a30')) for x in(385,545)];d.ellipse((215,980,715,1500),fill=hx('#151a30'))
def d_wave(d):[d.line([(x,y+38*math.sin(x/70+k)) for x in range(-20,960,8)],fill=hx(('#ffffff','#9fe3ff')[k%2]),width=30,joint='curve') for k,y in enumerate(range(720,1400,90))]
def d_clock(d):d.ellipse((235,640,695,1100),fill=hx('#ffffff'));d.line((465,870,465,710),fill=hx('#151a30'),width=26);d.line((465,870,590,920),fill=hx('#151a30'),width=26)
def d_sun(d):
    for k in range(16):a=k*math.pi/8;d.polygon([(465+520*math.cos(a-.09),980+520*math.sin(a-.09)),(465,980),(465+520*math.cos(a+.09),980+520*math.sin(a+.09))],fill=hx('#ffef9a'))
    d.ellipse((265,780,665,1180),fill=hx('#ff5a3c'))
def d_leaf(d):[d.ellipse((465+220*math.cos(a)-90,930+220*math.sin(a)-90,465+220*math.cos(a)+90,930+220*math.sin(a)+90),fill=hx(c)) for a,c in zip([i*math.pi/3 for i in range(6)],('#ffcf3a','#ffe9c0','#ff9a2e')*2)];d.ellipse((385,850,545,1010),fill=hx('#7a2f12'))
def d_win(d):[d.rectangle((x,y,x+170,y+220),fill=hx('#ffd23f' if (x+y)%2 else '#3a4a9a')) for x in(181,380,581) for y in(640,890,1140)]
def d_star(d):d.polygon([(465+(330 if k%2==0 else 135)*math.sin(k*math.pi/5),940-(330 if k%2==0 else 135)*math.cos(k*math.pi/5)) for k in range(10)],fill=hx('#ffd23f'))
bk('jan','AN OPEN|DOOR','#e5402f','#fff3dc',AB,d_door);bk('feb','SOMEDAY|SOON','#27358f','#ffe9a8',AB,d_moon);bk('mar','A STEADY|HAND','#ffc21f','#1b2a5c',AR,d_table);bk('apr','100|SOUPS','#c9281c','#fff6e2',AR,d_soup)
bk('may','NEARLY|THERE','#9fd8ef','#12405a',AB,d_hill);bk('jun','THE CAT|NEXT DOOR','#ff8fb8','#151a30',AB,d_cat);bk('jul','THE LONG|SWIM','#0f86c9','#ffffff',AR,d_wave);bk('aug','ANY MINUTE|NOW','#ff7a2e','#ffffff',AB,d_clock)
bk('sep','ONE MORE|SUMMER','#ffb52e','#8a1f2a',AR,d_sun);bk('oct','WHAT THE|LEAVES SAID','#8a2f5a','#ffe9c0',AB,d_leaf);bk('nov','LIGHTS|OPPOSITE','#1f2a6a','#ffffff',AR,d_win);bk('dec','A SMALL|MIRACLE','#1f7a4f','#fff3dc',AB,d_star)
rg=np.random.default_rng(5)
def tx(im,g=3,s=1):a=np.asarray(im,'f4')+np.random.default_rng(s).normal(size=(im.height,im.width,1))*g;return Image.fromarray(np.clip(a,0,255).astype('u1'))
MN=dict(jan='JANUARY',feb='FEBRUARY',mar='MARCH',apr='APRIL',may='MAY',jun='JUNE',jul='JULY',aug='AUGUST',sep='SEPTEMBER',oct='OCTOBER',nov='NOVEMBER',dec='DECEMBER')
def fit(F,t,w,s):
    while F(s).getlength(t)>w:s-=4
    return F(s)
for k,(t,bg,ink,F,dr,sp) in B.items():
    im=Image.new('RGB',(W,H),hx(bg));d=ImageDraw.Draw(im);dr(d);ls=t.split('|');big=300 if k=='apr' else 210
    y=(210,470) if k=='apr' else (190,400)
    for i,l in enumerate(ls):mid(d,W/2,y[i],l,fit(F,l,800,big),hx(ink))
    # round book club sticker
    cx,cy=735,1230;d.ellipse((cx-150,cy-150,cx+150,cy+150),fill=hx('#ffffff'));d.ellipse((cx-132,cy-132,cx+132,cy+132),outline=hx('#0d8f7a'),width=9);mid(d,cx,cy-52,'BOOK CLUB',fit(FR,'BOOK CLUB',200,60),hx('#0d8f7a'));mid(d,cx,cy+28,MN[k],fit(FR,MN[k],236,92),hx('#151a30'))
    tx(im,3,len(t)).save(f'cv_{k}.png')
    w,h=1880,360;im=Image.new('RGB',(w,h),hx(bg));d=ImageDraw.Draw(im)   # spine: month sticker at the left, title
    d.rectangle((0,0,24,h),fill=hx(ink));d.rectangle((w-24,0,w,h),fill=hx(ink));lab=(70,46,760,h-46);d.rounded_rectangle(lab,46,fill=hx('#ffffff'));mid(d,415,h/2-4,MN[k],fit(FR,MN[k],620,200),hx('#151a30'))
    mid(d,1290,h/2-6,sp,fit(F,sp,960,210),hx(ink));tx(im,3,len(t)+9).save(f'sp_{k}.png')
# ---- title page with Ruth's hand
def page(seed=1,c='#f8efdb'):return paper(1200,1840,c,3,seed)
INK=hx('#1c3fae')
im=page(2);d=ImageDraw.Draw(im);mid(d,600,250,'AN OPEN DOOR',AB(104),hx('#2a2018'));mid(d,600,360,'a novel',CR(66,1),hx('#5a4a3a'));d.line((480,440,720,440),fill=hx('#5a4a3a'),width=4)
for y,t,s in((680,'Page 112',210),(890,'made me think',158),(1070,'of you.',190),(1330,'x  Ruth',190)):
    l=Image.new('RGBA',(1200,420));mid(ImageDraw.Draw(l),600,210,t,HA(int(s*.62)),(*INK,255),stroke_width=3,stroke_fill=(*INK,255));l=l.rotate(3.2,resample=3);im.paste(l,(0,y-210),l)
im.save('title.png')
# ---- prose (our own), set like a novel
TX="""The kettle had been boiling for some time before Marian noticed it, because Marian was busy not noticing things. She had a gift for it. There was the letter on the mat, and the library card, and the piano under its sheet, and all of them waited with the patience of furniture. Tomorrow, she told them. She said it kindly, the way you speak to a dog that wants a walk, and she put on her coat. Outside the lane had filled with the yellow light that comes before rain. Mr Pell was up his ladder again. He called down that the book was marvellous, wasn't it, and Marian called up that it was. She walked on a little faster. The baker had loved it. The postman had cried. Even the vicar, who never finished anything, had finished it by Tuesday. By the bridge she stopped to look at the water, which was going somewhere and made no secret of it. It would take one evening, she thought. Perhaps two. A lamp, a chair, a pot of tea. It was not that she did not want to. It was only that the evenings went by so quietly, one after another, like swans, and she never thought to count them until they had gone round the bend. The rain began. She put up her hood, and turned for home, and decided, for the first time that year, to be honest about it. """.replace('\n',' ')
def wrap(words,f,w):
    ls=[];c=[]
    for q in words:
        if f.getlength(' '.join(c+[q]))>w:ls.append(c);c=[q]
        else:c.append(q)
    return ls+[c]
def block(d,ls,x,y,w,f,lh,c=hx('#2b231b'),last=True):
    for i,l in enumerate(ls):
        if len(l)<2 or i==len(ls)-1 and last:d.text((x,y),' '.join(l),font=f,fill=c)
        else:
            sp=(w-sum(f.getlength(q) for q in l))/(len(l)-1);px=x
            for q in l:d.text((px,y),q,font=f,fill=c);px+=f.getlength(q)+sp
        y+=lh
    return y
def prose(no,off,name,n=23,sd=3):
    im=page(sd);d=ImageDraw.Draw(im);f=CR(58);w_=TX.split();w_=w_[off:]+w_[:off];ls=wrap(w_*2,f,920)[:n];block(d,ls,140,190,920,f,66,last=False);mid(d,600,110,'AN OPEN DOOR',CR(40),hx('#7a6a58'));mid(d,600,1750,str(no),CR(56),hx('#2b231b'));im.save(name)
for i,(n,o) in enumerate(((10,0),(31,40),(58,90),(77,140),(95,20))):prose(n,o,f'pr{i}.png',23,3+i)
prose(113,120,'p113.png',23,12)
# page 112: eight lines, THE sentence large enough for a phone, eight lines
im=page(20);d=ImageDraw.Draw(im);f=CR(58);mid(d,600,110,'AN OPEN DOOR',CR(40),hx('#7a6a58'));ls=wrap(TX.split()[60:],f,920);y=block(d,ls[:7],140,190,920,f,66,last=False)
g=CR(104);y+=34;L112=[]
for t in("She told everyone","she'd finished","the book."):d.text((140,y),t,font=g,fill=hx('#17110b'),stroke_width=1,stroke_fill=hx('#17110b'));L112.append((140,y,140+g.getlength(t),y+112));y+=112
y+=26;d.text((140,y),"She hadn't.",font=g,fill=hx('#17110b'),stroke_width=1,stroke_fill=hx('#17110b'));L112.append((140,y,140+g.getlength("She hadn't."),y+112));y+=150;block(d,ls[9:15],140,y,920,f,66,last=False)
mid(d,600,1750,'112',CR(84),hx('#2b231b'));im.save('p112.png');print('L112',L112)
# underline + heart in Ruth's ink, as its own layer (revealed on the last word)
im=Image.new('RGBA',(1200,1840));d=ImageDraw.Draw(im);x0,y0,x1,y1=L112[3];d.line([(x0-10+i*(x1-x0+20)/40,y1+4+7*math.sin(i*.5)) for i in range(41)],fill=(*INK,255),width=10,joint='curve');l=Image.new('RGBA',(700,300));mid(ImageDraw.Draw(l),350,150,'hello, you! x',CV(104),(*INK,255),stroke_width=2,stroke_fill=(*INK,255));l=l.rotate(5,resample=3);im.alpha_composite(l,(488,int(y0)-76));im.save('ruthink.png')
# ---- tag on the new parcel, brown paper, plaid, poster, mug band, page edges
im=paper(900,620,'#fff6e0',3,9);d=ImageDraw.Draw(im);d.ellipse((40,275,100,335),fill=hx('#6a4a2a'))
for y,t,s in((150,'JANUARY',150),(330,'NOT a doorstop!',90),(510,'x Ruth',120)):mid(d,505,y,t,(PM(s) if y<400 else HA(70)),INK if y!=330 else hx('#c2101f'),stroke_width=3 if y!=150 else 1,stroke_fill=INK if y!=330 else hx('#c2101f'))
im.save('tag.png')
im=paper(900,900,'#c9955a',4,10);im.save('kraft.png')
n=800;im=Image.new('RGB',(n,n),hx('#ffb92e'));a=np.asarray(im,'f4').copy()
for p,w,c,o in((0,200,'#f08a1e',.55),(470,60,'#0f6a6a',.75),(600,26,'#fff3dc',.9)):
    for ax in(0,1):
        s=[slice(None)]*2;s[ax]=slice(p,p+w);a[tuple(s)]=a[tuple(s)]*(1-o)+np.array(hx(c),'f4')*o
yy,xx=np.mgrid[0:n,0:n];a*=(.93+.07*np.sign(np.sin((xx+yy)*2*math.pi/8)))[...,None];Image.fromarray(np.clip(a,0,255).astype('u1')).save('plaid.png')
im=paper(900,1200,'#fff3dc',3,14);d=ImageDraw.Draw(im)
d.ellipse((170,300,730,860),fill=hx('#ff6a4a'));d.polygon([(250,640),(450,560),(650,640),(650,860),(450,790),(250,860)],fill=hx('#ffffff'));d.line((450,560,450,790),fill=hx('#0e4f58'),width=12)
mid(d,450,150,'BOOK CLUB',AB(140),hx('#0e4f58'));mid(d,450,1000,'last Friday',AB(92),hx('#0e4f58'));mid(d,450,1100,'of the month',AB(70),hx('#0e4f58'));im.save('poster.png')
yy,xx=np.mgrid[0:256,0:1024].astype('f4');r=np.random.default_rng(3).normal(size=(256,1));l=.93+.045*np.clip(r,-2,2)+.02*np.random.default_rng(4).normal(size=(256,1024));Image.fromarray(np.clip(np.array(hx('#f3e6c8'))*l[...,None],0,255).astype('u1')).save('edge.png')
