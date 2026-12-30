# The twelve pages of Mum's calendar (paper 40 x 57 cm = 1000 x 1425), painted pictures, tickets, notes
import calendar as C,numpy as np,cv2,math,random,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src=open('paint.py').read().split('def dover()')[0];sys_argv=sys.argv;exec(src)
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
AB=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ArchivoBlack-Regular.ttf' if os.path.exists('/usr/share/fonts/truetype/google-fonts/ArchivoBlack-Regular.ttf') else FB,s)
import glob;FB=[p for p in glob.glob('/usr/share/fonts/**/*.*tf',recursive=True) if 'ArchivoBlack' in p.replace(' ','')][0]
MO='JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER'.split()
BG=['#cfe6f5','#ffc9d3','#d9ecb4','#c9e8e2','#ffd9a8','#fff0a6','#a9dcee','#ffd3bd','#f3dfa2','#ffc48a','#e6cbb0','#cfe3cf']
INK=['#1f4f8f','#c81e3c','#3f7a1f','#1f7f86','#d9541e','#d98a00','#0f6fa8','#d1442f','#a3480f','#b8430c','#7a3a1c','#b3142c']
W,H=1000,1425;PWd,PHt=920,560
def pic(i):
    im=Image.new('RGB',(PWd,PHt),['#a8d0ec','#ffb0bf','#bfe3f2','#9fc9dd','#ffc27a','#8fd3ee','#7cc9ea','#8fd0e6','#f7d98a','#f2a860','#d9b48f','#22345f'][i]);d=ImageDraw.Draw(im);r=random.Random(i+3)
    def hill(y,c,a=40,p=0):d.polygon([(x,y+a*math.sin(x/170+p)) for x in range(0,PWd+20,20)]+[(PWd,PHt),(0,PHt)],fill=c)
    def flower(x,y,s,c,cc,n=6,st='#4f8f2f'):
        d.line((x,y,x+r.uniform(-8,8),PHt),fill=st,width=int(s*.24))
        for k in range(n):a=k*2*math.pi/n;d.ellipse((x+s*.62*math.cos(a)-s*.5,y+s*.62*math.sin(a)-s*.5,x+s*.62*math.cos(a)+s*.5,y+s*.62*math.sin(a)+s*.5),fill=c)
        d.ellipse((x-s*.45,y-s*.45,x+s*.45,y+s*.45),fill=cc)
    if i==0:   # snowy hills, red cottage
        hill(330,'#dcebf7');hill(410,'#ffffff',30,2);d.rectangle((330,290,560,430),fill='#c8372d');d.polygon([(300,300),(590,300),(445,190)],fill='#ffffff');d.rectangle((420,340,475,430),fill='#5a2a1c');[d.rectangle((x,325,x+42,370),fill='#ffd45e') for x in(350,500)]
        for x,h in((130,220),(230,150),(700,200),(820,260)):[d.polygon([(x-h*.32*(1-k*.22),430-h*.25*k),(x+h*.32*(1-k*.22),430-h*.25*k),(x,430-h*.25*k-h*.45)],fill='#2f7a55') for k in range(3)]
        [d.ellipse((x-7,y-7,x+7,y+7),fill='#fff') for x,y in[(r.uniform(0,PWd),r.uniform(0,300)) for _ in range(40)]]
    elif i==1:   # one big heart, little hearts
        def heart(x,y,s,c):d.polygon([(x+s*16*math.sin(t)**3/17,y-s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in np.linspace(0,6.283,60)],fill=c)
        for x,y,s,c in((120,120,60,'#ff7d92'),(800,110,70,'#fff0ee'),(90,420,75,'#fff0ee'),(830,430,64,'#ff7d92'),(260,250,38,'#fff0ee'),(690,280,36,'#e8405a')):heart(x,y,s,c)
        heart(462,272,232,'#d61a38');heart(400,215,60,'#ef4a60')
    elif i==2:
        hill(400,'#8cc152');[flower(x,y,s,'#ffd21f','#ff8a1e') for x,y,s in((130,260,58),(300,180,66),(470,250,60),(640,160,68),(800,270,58),(220,380,46),(560,390,50))]
    elif i==3:   # umbrellas
        [d.line((x,y,x-14,y+44),fill='#e9f6fb',width=7) for x,y in[(r.uniform(0,PWd),r.uniform(0,PHt)) for _ in range(60)]]
        for x,y,s,c in((300,330,190,'#ff5a4d'),(650,260,170,'#ffd21f')):
            d.pieslice((x-s,y-s,x+s,y+s),180,360,fill=c);[d.ellipse((x-s+k*s*2/3,y-s*.17,x-s+(k+1)*s*2/3,y+s*.17),fill='#9fc9dd') for k in range(3)];d.line((x,y-s*.1,x,y+s*.9),fill='#5a3a1c',width=13);d.arc((x-44,y+s*.7,x,y+s*1.1),0,180,fill='#5a3a1c',width=13)
    elif i==4:   # strawberries
        for x,y,s in((210,250,120),(480,320,150),(740,220,125)):
            d.polygon([(x-s,y-s*.4),(x-s*.5,y-s*.8),(x+s*.5,y-s*.8),(x+s,y-s*.4),(x+s*.5,y+s*.6),(x,y+s*1.1),(x-s*.5,y+s*.6)],fill='#e0202c');[d.ellipse((x+a*s-7,y+b*s-10,x+a*s+7,y+b*s+10),fill='#ffe27a') for a,b in((-.5,-.2),(0,-.3),(.5,-.2),(-.25,.2),(.25,.2),(0,.6))];[d.polygon([(x,y-s*.8),(x+s*.6*math.cos(a),y-s*.8+s*.4*math.sin(a)),(x+s*.5*math.cos(a+.5),y-s*.8+s*.35*math.sin(a+.5))],fill='#3f9a3a') for a in(0,1,2,3,4,5)]
    elif i==5:   # sun and deckchair
        d.ellipse((90,50,300,260),fill='#ffd21f');d.rectangle((0,330,PWd,PHt),fill='#1f9ac0');hill(420,'#f3d48a',16);d.line((600,130,560,520),fill='#7a4a1f',width=18);d.pieslice((360,90,840,570),188,372,fill='#e8243f');[d.pieslice((360,90,840,570),188+k*26.3,188+(k+1)*26.3,fill=('#e8243f','#ffffff')[k%2]) for k in range(7)];d.ellipse((350,420,440,510),fill='#ff7a1e');d.pieslice((350,420,440,510),200,290,fill='#ffffff');d.polygon([(620,500),(860,470),(880,505),(640,540)],fill='#1f6fd0')
    elif i==6:   # ice lollies
        for x,c,e in((230,'#ff5a7a','#ffd21f'),(470,'#ff8a1e','#ffffff'),(710,'#6fd08a','#ffffff')):d.rectangle((x-22,360,x+22,530),fill='#e5bd84');d.rounded_rectangle((x-95,60,x+95,390),90,fill=c);d.rectangle((x-95,180,x+95,250),fill=e)
    elif i==7:   # sailing boat
        d.rectangle((0,330,PWd,PHt),fill='#1f86b8');[d.arc((x,y,x+90,y+30),200,340,fill='#c8f0f4',width=8) for x,y in[(r.uniform(-20,PWd),r.uniform(350,540)) for _ in range(26)]];d.polygon([(460,60),(460,360),(260,360)],fill='#fff');d.polygon([(480,100),(480,360),(660,360)],fill='#ff6a4d');d.polygon([(230,375),(700,375),(630,460),(300,460)],fill='#8a3d1d')
    elif i==8:   # apples
        for x,y,s,c in((230,300,135,'#d9281f'),(500,330,150,'#e8a51c'),(760,290,128,'#c8322c')):d.ellipse((x-s,y-s*.9,x+s,y+s*.95),fill=c);d.line((x,y-s*.8,x+18,y-s*1.25),fill='#5a3a1c',width=16);d.ellipse((x+18,y-s*1.3,x+100,y-s*.98),fill='#5f9a35');d.ellipse((x-s*.6,y-s*.5,x-s*.2,y),fill='#fbd0a0')
    elif i==9:   # pumpkin
        hill(440,'#b0561c',16);[d.ellipse((460+o-w_,150,460+o+w_,500),fill=c) for o,w_,c in((-170,130,'#d85c0c'),(170,130,'#d85c0c'),(-90,130,'#f07a18'),(90,130,'#f07a18'),(0,110,'#ff9330'))];d.polygon([(430,170),(490,170),(520,70),(470,60)],fill='#4f7a2a')
    elif i==10:   # leaves
        for _ in range(26):x,y,s,a=r.uniform(0,PWd),r.uniform(0,PHt),r.uniform(50,95),r.uniform(0,6);d.polygon([(x+s*math.cos(a+t)*(1 if k%2 else .45),y+s*math.sin(a+t)*(1 if k%2 else .45)) for k,t in enumerate(np.linspace(0,6.28,11)[:-1])],fill=r.choice(['#d9481c','#f2a01e','#a83218','#f6c945','#7a2f16']))
    else:   # night, fir with lights
        hill(440,'#eaf2ff',18);[d.polygon([(460-(210-k*48),430-k*92),(460+(210-k*48),430-k*92),(460,430-k*92-170)],fill='#1f8a55') for k in range(4)];d.rectangle((436,430,484,480),fill='#6b3b1c');[d.ellipse((x-14,y-14,x+14,y+14),fill=c) for x,y,c in((330,400,'#ff4d4d'),(460,390,'#ffd45e'),(590,402,'#6fd0ff'),(390,300,'#ffd45e'),(530,306,'#ff4d4d'),(460,220,'#6fd0ff'),(420,140,'#ff4d4d'),(505,170,'#ffd45e'))];d.polygon([(460+(48 if k%2==0 else 20)*math.sin(k*math.pi/5),30-(48 if k%2==0 else 20)*math.cos(k*math.pi/5)) for k in range(10)],fill='#ffd21f');[d.ellipse((x-6,y-6,x+6,y+6),fill='#fff') for x,y in[(r.uniform(0,PWd),r.uniform(0,420)) for _ in range(46)]]
    return im
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=2
    return f(s)
def page(i,year=2026,gridy=790):
    im=paper(W,H,BG[i],4,i);im.paste(Image.open(f'pic{i}.jpg'),((W-PWd)//2,46));d=ImageDraw.Draw(im)
    f=fit(AB,MO[i],900,178);d.text((W/2,700),MO[i],font=f,fill=INK[i],anchor='mm')
    m=C.monthcalendar(year,i+1);cw=128
    for k,s in enumerate('MTWTFSS'):d.text((W/2+(k-3)*cw,826),s,font=AB(40),fill=INK[i],anchor='mm')
    for a,wk in enumerate(m):
        for k,q in enumerate(wk):
            if q:d.text((W/2+(k-3)*cw,900+a*92),str(q),font=CV(86),fill='#2a2f45' if k<5 else INK[i],anchor='mm',stroke_width=1,stroke_fill='#2a2f45' if k<5 else INK[i])
    return im,d
def hand(d,x,y,s,f,fill='#1d2f6f',anchor='mm',sw=2):d.text((x,y),s,font=f,fill=fill,anchor=anchor,stroke_width=sw,stroke_fill=fill)
if __name__=='__main__':
    for i in range(12):
        if not os.path.exists(f'pic{i}.jpg'):repaint(pic(i),f'pic{i}',layers=((30,120,1.0),(16,64,.8),(8,34,.55),(4.5,20,.4)),jit=7)
    for i in range(12):
        im,d=page(i)
        if i==8:   # ring round the 12th
            x,y=W/2+(5-3)*128,900+1*92;d.ellipse((x-62,y-48,x+62,y+50),outline='#c81e3c',width=9)
        im.save(f'page{i}.jpg',quality=94)
    im,d=page(0,2027);im.save('page12.jpg',quality=94)
    # notes
    def note(name,w,h,c,L,seed=3):
        im=paper(w,h,c,4,seed);d=ImageDraw.Draw(im)
        for x,y,s,sz,col in L:hand(d,x,y,s,CV(sz),col)
        im.save(name)
    note('n_jan.png',560,240,'#fffdf4',[(280,112,'Happy New Year!',86,'#1d2f6f'),(280,190,'x Mum',84,'#1d2f6f')])
    note('n_feb.png',560,240,'#fffdf4',[(280,112,'Eat me with tea',96,'#1d2f6f'),(280,190,'x Mum',84,'#1d2f6f')])
    note('n_mar.png',560,720,'#fbf0cf',[(280,560,'plant me',110,'#1d2f6f'),(280,650,'in March!',110,'#1d2f6f')]);im=Image.open('n_mar.png');d=ImageDraw.Draw(im);d.rectangle((0,0,560,130),fill='#3f9a3a');d.text((280,66),'SEEDS',font=AB(92),fill='#fff',anchor='mm')
    for k in range(16):a=k*math.pi/8;d.ellipse((280+105*math.cos(a)-34,320+105*math.sin(a)-34,280+105*math.cos(a)+34,320+105*math.sin(a)+34),fill='#ffc21a')
    d.ellipse((190,230,370,410),fill='#6b3b1c');im.save('n_mar.png')
    im=paper(1000,720,'#fffdf4',4,5);d=ImageDraw.Draw(im);hand(d,500,130,'£20 for you',CV(215));hand(d,500,300,'if you find it in June!',CV(130))
    d.rounded_rectangle((190,400,810,680),20,outline='#b9b2a0',width=5);im.save('n_jun.png')
    im=Image.new('RGBA',(1000,560),(0,0,0,0));d=ImageDraw.Draw(im);d.text((500,190),'TOO LATE!',font=CV(290),fill='#d0142c',anchor='mm',stroke_width=9,stroke_fill='#d0142c');d.text((640,430),'x Mum',font=CV(200),fill='#d0142c',anchor='mm',stroke_width=5,stroke_fill='#d0142c');im.save('late.png')
    # tickets, 560 x 900 (upright)
    def ticket(name,who,seat,date,sub,c,c2):
        im=paper(560,900,c,3,8);d=ImageDraw.Draw(im);d.rectangle((0,0,560,230),fill=c2);d.text((280,70),'THE OLD TOWN',font=AB(54),fill='#ffe9b0',anchor='mm');d.text((280,150),'ORCHESTRA',font=AB(72),fill='#fff',anchor='mm')
        d.text((280,305),date,font=AB(66),fill='#23202a',anchor='mm');d.text((280,380),sub,font=AB(44),fill='#7a6a58',anchor='mm')
        for x in range(20,560,36):d.line((x,450,x+18,450),fill='#a08a70',width=6)
        d.text((280,510),'SEAT',font=AB(50),fill='#7a6a58',anchor='mm');d.text((280,612),seat,font=AB(150),fill=c2,anchor='mm');hand(d,280,780,who,CV(190),sw=4);im.save(name)
    ticket('t_mum.png','Mum','C12','SAT 12 SEPT','19:30','#fff6e2','#1c4fa0');ticket('t_me.png','You','C13','SAT 12 SEPT','19:30','#fff6e2','#1c4fa0')
    ticket('t2_mum.png','Mum','C12','THU 31 DEC',"NEW YEAR'S EVE",'#fff6e2','#b3142c');ticket('t2_me.png','You','C13','THU 31 DEC',"NEW YEAR'S EVE",'#fff6e2','#b3142c')
    note('n_sep.png',900,250,'#fffdf4',[(450,115,'You and me? ♥'.replace(' ♥',''),190,'#1d2f6f')]);note('n_dec.png',900,250,'#fffdf4',[(450,120,"Let's try again.",160,'#1d2f6f')])
    note('n_20.png',900,560,'#fffdf4',[(450,170,"Here's your £20.",150,'#1d2f6f'),(450,370,'You found it! x Mum',128,'#c81e3c')])
    # white tile with a cobalt flower, stripes, seat plates
    T=512;im=paper(T,T,'#f6f4ec',3,2);d=ImageDraw.Draw(im);b='#1f4fae'
    for a in range(4):
        an=a*math.pi/2;[d.ellipse((256+110*math.cos(an)*k-42,256+110*math.sin(an)*k-42,256+110*math.cos(an)*k+42,256+110*math.sin(an)*k+42),fill=b) for k in(.75,1.0)];x,y=256+256*math.cos(an+math.pi/4)*1.41,256+256*math.sin(an+math.pi/4)*1.41;d.ellipse((x-92,y-92,x+92,y+92),fill=b);d.ellipse((x-54,y-54,x+54,y+54),fill='#f6f4ec');d.ellipse((x-26,y-26,x+26,y+26),fill='#f2b51e')
    d.ellipse((212,212,300,300),fill='#f2b51e');d.rectangle((0,0,T-1,T-1),outline='#d8d4c6',width=7);im.save('tile.png')
    im=Image.new('RGB',(512,512),'#f7f3e8');d=ImageDraw.Draw(im);[d.rectangle((x,0,x+w_,512),fill='#1f4fae') for x,w_ in((40,70),(140,16),(180,16),(296,70),(396,16),(436,16))];im.save('stripe.png')
    for k in('11','12','13','14'):
        im=Image.new('RGBA',(240,240),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((2,2,238,238),fill='#f3dca0',outline='#6b4a16',width=8);d.text((120,122),'C'+k,font=AB(84),fill='#3a1a08',anchor='mm');im.save(f's{k}.png')
    r=np.random.default_rng(6);n=cv2.resize(r.random((512,5)).astype('f4'),(1024,1024),interpolation=2)*.55+cv2.resize(r.random((170,3)).astype('f4'),(1024,1024),interpolation=2)*.8+cv2.resize(r.random((1024,40)).astype('f4'),(1024,1024),interpolation=2)*.35
    X,Y=np.meshgrid(np.arange(1024,dtype='f4'),np.arange(1024,dtype='f4'));n=cv2.remap(n,X,Y+14*np.sin(X/170)+7*np.sin(X/61+1),1,borderMode=2);n=(n-n.min())/(n.max()-n.min());Image.fromarray((120+n*135).astype('u1')).save('grain.png')
    w=[Image.open(f'page{i}.jpg').resize((250,356)) for i in range(12)];S=Image.new('RGB',(1500,712+330),'#888');[S.paste(q,(i%6*250,i//6*356)) for i,q in enumerate(w)]
    for i,n_ in enumerate(('n_jan.png','n_mar.png','n_jun.png','t_mum.png','t2_me.png','n_dec.png','n_20.png','tile.png')):q=Image.open(n_).convert('RGB');q.thumbnail((185,320));S.paste(q,(i*187,716))
    S.save('tex.jpg')
    # torn, used ticket: only the lower part is left, with a ragged top edge
    im=Image.open('t_mum.png').convert('RGBA');d=ImageDraw.Draw(im);l=Image.new('RGBA',(460,190),(0,0,0,0));q=ImageDraw.Draw(l);q.rounded_rectangle((8,8,452,182),22,outline=(208,20,44,235),width=13);q.text((230,96),'USED',font=AB(130),fill=(208,20,44,235),anchor='mm');l=l.rotate(13,expand=True,resample=3);im.alpha_composite(l,(50,560))
    a=np.array(im);r=np.random.default_rng(3);e=cv2.resize(r.random((1,46)).astype('f4'),(560,1),interpolation=1)[0]*34+cv2.resize(r.random((1,7)).astype('f4'),(560,1),interpolation=2)[0]*60+385
    yy=np.arange(900)[:,None];m=yy>e[None];rim=m&(yy<e[None]+9);a[rim]=(255,255,255,255);a[...,3]=m*255;Image.fromarray(a).save('t_torn.png')
    im=paper(910,400,'#cdb6ee',4,9);d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,884,374),30,outline='#5b2fa8',width=14);hand(d,455,205,'£20',CV(330),'#4a1f98',sw=9);im.save('money.png')
    # richer copies for the set (AgX washes pictures out)
    for p in ['page%d.jpg'%i for i in range(13)]+['t_mum.png','t_me.png','t2_mum.png','t2_me.png','t_torn.png','n_mar.png','tile.png','stripe.png']:
        im=Image.open(p);A=im.getchannel('A') if im.mode=='RGBA' else None;x=np.asarray(im.convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*1.32,0,1)**1.35;o=Image.fromarray((x*255).astype('u1'))
        if A:o.putalpha(A)
        o.save('x_'+p,**({'quality':95} if p.endswith('jpg') else {}))
