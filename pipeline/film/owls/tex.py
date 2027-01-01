from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));rr=np.random.default_rng(4)
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
# body pictures: u = round the owl (front in the middle), v = height
def body(name,base,belly,mark,style,W=1536,H=768):
    im=Image.new('RGB',(W,H),hx(base));d=ImageDraw.Draw(im);b,k,m=hx(base),hx(belly),hx(mark);dk=tuple(int(v*.72) for v in b);cx=W//2
    for j in range(9):   # back and sides: rows of feathers
        for i in range(-1,17):
            x=i*100+(50 if j%2 else 0);y=j*92-20
            if style!='plain':d.arc((x,y,x+100,y+92),20,160,fill=dk,width=8)
    d.ellipse((cx-250,20,cx+250,H+60),fill=k)
    if style=='v':
        for j in range(7):
            for i in range(-2,3):
                x=cx+i*82+(41 if j%2 else 0);y=150+j*84
                if abs(x-cx)<205-abs(j-3)*12:d.line([(x-22,y-14),(x,y+14),(x+22,y-14)],fill=m,width=13,joint='curve')
    elif style=='scal':
        for j in range(8):
            for i in range(-3,4):
                x=cx+i*84+(42 if j%2 else 0);y=90+j*78
                if abs(x-cx)<225-abs(j-3.5)*14:d.pieslice((x-44,y-44,x+44,y+44),0,180,fill=m if (i+j)%2 else dk);d.arc((x-44,y-44,x+44,y+44),0,180,fill=k,width=7)
    elif style=='dots':
        for j in range(7):
            for i in range(-2,3):
                x=cx+i*84+(42 if j%2 else 0);y=130+j*88
                if abs(x-cx)<205-abs(j-3)*12:d.ellipse((x-19,y-19,x+19,y+19),fill=m)
    elif style=='folk':
        for s in(-1,1):
            d.line([(cx,H-90),(cx+s*40,430),(cx+s*130,330)],fill=(60,120,70),width=14,joint='curve')
            for q,(x,y) in enumerate(((cx+s*130,320),(cx+s*70,520),(cx+s*150,480))):
                for a in range(6):d.ellipse((x+30*math.cos(a*1.047)-22,y+30*math.sin(a*1.047)-22,x+30*math.cos(a*1.047)+22,y+30*math.sin(a*1.047)+22),fill=m)
                d.ellipse((x-16,y-16,x+16,y+16),fill=hx('#ffc93a'))
        d.polygon([(cx,300),(cx-60,230),(cx-56,180),(cx-26,172),(cx,200),(cx+26,172),(cx+56,180),(cx+60,230)],fill=m)
    elif style=='str':
        for j in range(9):d.rectangle((0,j*90+20,W,j*90+56),fill=m)
    im=im.filter(ImageFilter.GaussianBlur(1.2));noise(im,3).save(f'o_{name}.png')
B=[('must','#d99a1c','#fff0cf','#a8480f','v'),('rust','#c2491d','#ffe6c8','#7d230c','scal'),('cream','#f1e4cc','#fffaf0','#d99a1c','dots'),('teal','#1f8a86','#e9f6e6','#0c4f55','v'),('brown','#8a5630','#f2dcb8','#5a3115','scal'),('white','#f7f3ea','#ffffff','#2a62b8','folk'),('pink','#ef8f8a','#fff0ea','#b8343f','folk'),('grey','#9aa0a8','#f0f0ee','#565c68','v'),('green','#6f9a3a','#f4f3cf','#35581c','dots'),('red','#c8202c','#fff0dc','#7a0d18','v'),('strp','#f4ead6','#f4ead6','#e2632c','str'),('black','#2b2b33','#f5e6cf','#c98a1e','scal')]
for b in B:body(*b)
# wallpaper: midnight blue with gold twigs and little moons, tile .5 m
N=900;im=Image.new('RGB',(N,N),hx('#12275c'));d=ImageDraw.Draw(im);g=hx('#b98a3a');l=hx('#1d3a80')
for X,Y in((225,225),(675,675)):
    for dx in(-N,0,N):
        for dy in(-N,0,N):
            x,y=X+dx,Y+dy;d.line([(x-150,y+40),(x-40,y+6),(x+60,y+12),(x+160,y-34)],fill=g,width=9,joint='curve')
            for k in range(7):
                u=k/6;px=x-130+270*u;py=y+34-60*u+8*math.sin(u*6);s=-1 if k%2 else 1;d.ellipse((px-16,py+s*36-26,px+16,py+s*36+26),fill=g if k%3 else l)
for X,Y in((675,225),(225,675)):
    d.ellipse((X-46,Y-46,X+46,Y+46),fill=l);d.ellipse((X-20,Y-54,X+64,Y+30),fill=hx('#12275c'))
    for a,b in((-110,-70),(110,60),(70,-110),(-80,100)):d.ellipse((X+a-7,Y+b-7,X+a+7,Y+b+7),fill=g)
noise(im,3).save('wp.png')
# wood: walnut for the table, oak planks for the floor
gr=np.asarray(Image.open('grain.png').convert('L').resize((1200,1200)),'f4')/255
def planks(name,c,n=6,lo=.72,var=.18,gap=5):
    W=1200;a=np.zeros((W,W,3),'f4');w=W//n;X=np.arange(w)[None,:].repeat(W,0).astype('f4');Y=np.arange(W)[:,None].repeat(w,1).astype('f4')
    for i in range(n):
        wob=cv2.GaussianBlur(rr.normal(size=(W,w)).astype('f4'),(0,0),sigmaX=w/5,sigmaY=150);wob/=wob.std();fine=cv2.GaussianBlur(rr.normal(size=(W,w)).astype('f4'),(0,0),sigmaX=.9,sigmaY=38);fine/=fine.std();pore=cv2.GaussianBlur(rr.normal(size=(W,w)).astype('f4'),(0,0),sigmaX=.7,sigmaY=9);pore/=pore.std()
        k=1+.13*np.sin(X/w*26+wob*3.2)+.055*fine-.06*np.clip(pore-1.3,0,2);q=np.array(hx(c),'f4')*(1-var/2+var*rr.random());a[:,i*w:i*w+w]=q*k[...,None];a[:,i*w:i*w+gap]*=.55
    Image.fromarray(np.clip(a,0,255).astype('u1')).save(name+'.png')
planks('walnut','#8a4f2a',4,.62,.14,3);planks('planks','#c9935c',7)
# the cards
def owlet(d,x,y,s,c):
    d.ellipse((x-34*s,y-44*s,x+34*s,y+46*s),outline=c,width=int(5*s))
    for k in(-1,1):d.ellipse((x+k*15*s-13*s,y-24*s,x+k*15*s+13*s,y+2*s),outline=c,width=int(5*s));d.ellipse((x+k*15*s-4*s,y-15*s,x+k*15*s+4*s,y-7*s),fill=c);d.line([(x+k*30*s,y-34*s),(x+k*32*s,y-60*s),(x+k*12*s,y-44*s)],fill=c,width=int(5*s),joint='curve');d.line([(x+k*12*s,y+46*s),(x+k*12*s,y+58*s)],fill=c,width=int(5*s))
    d.polygon([(x-6*s,y+2*s),(x+6*s,y+2*s),(x,y+14*s)],fill=c)
def card(name,lines,sign,ow=True,W=1000,H=700,sz=150,c='#1c3a8c',bord='#d99a1c'):
    im=Image.new('RGB',(W,H),hx('#fffaf0'));d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,W-26,H-26),22,outline=hx(bord),width=9);n=len(lines);y0=H*.40-(n-1)*sz*.43
    for i,q in enumerate(lines):
        f=CV(sz)
        while f.getlength(q)>W-130:f=CV(f.size-4)
        d.text((W/2,y0+i*sz*.86),q,font=f,fill=hx(c),anchor='mm',stroke_width=3,stroke_fill=hx(c))
    d.text((W/2+(40 if ow else 0),H-105),sign,font=CV(104),fill=hx('#b8343f'),anchor='mm',stroke_width=2,stroke_fill=hx('#b8343f'))
    if ow:owlet(d,130,H-130,1.25,hx('#8a5630'))
    noise(im,2).save(name+'.png')
card('cd_jan',['Saw this and','thought of you!'],'Auntie Jean x')
card('cd_feb',['Not your colour?','Try this one!'],'Auntie Jean x')
card('cd_apr',['Maybe a','useful one?'],'Auntie Jean x')
card('cd_jul',['Or a','clever one?'],'Auntie Jean x')
card('cd_oct',['THIS one,','surely?'],'Auntie Jean x',sz=170)
card('cd_xm',['Sorry, love.',"I can't find","one you like."],'Auntie Jean x',False,sz=165)
# parcel label
im=Image.new('RGB',(600,380),hx('#fffdf6'));d=ImageDraw.Draw(im);d.rectangle((0,0,600,70),fill=hx('#c8202c'));d.text((300,36),'FRAGILE',font=PF(50),fill='#fff',anchor='mm');owlet(d,110,220,1.5,hx('#1c3a8c'));d.text((380,170),'To my',font=CV(80),fill=hx('#1c3a8c'),anchor='mm',stroke_width=2);d.text((380,255),'favourite niece',font=CV(74),fill=hx('#1c3a8c'),anchor='mm',stroke_width=2);im.save('label.png')
# clock dial
im=Image.new('RGB',(800,800),hx('#fff6e0'));d=ImageDraw.Draw(im);d.ellipse((16,16,784,784),outline=hx('#8a5630'),width=22)
for h in range(12):
    a=h*math.pi/6;d.text((400+290*math.sin(a),400-290*math.cos(a)),str(h or 12),font=FR(120),fill=hx('#3a2110'),anchor='mm')
im.save('dial.png')
# the street behind the front door in October
W,H=900,1600;yy=np.linspace(0,1,H)[:,None,None];a=np.array(hx('#9cc8ee'),'f4')*(1-yy)+np.array(hx('#ffe6c0'),'f4')*yy;im=Image.fromarray(np.broadcast_to(a,(H,W,3)).astype('u1').copy());d=ImageDraw.Draw(im)
for x,c in((40,'#c9714a'),(330,'#e8d3a8'),(620,'#7fa3b8')):d.rectangle((x,640,x+270,1180),fill=hx(c));d.polygon([(x-20,640),(x+135,520),(x+290,640)],fill=hx('#6b4a42'));[d.rectangle((x+u,v,x+u+60,v+90),fill=hx('#fff4cf')) for u in(40,170) for v in(700,880)];d.rectangle((x+105,1030,x+170,1180),fill=hx('#2e6b6b'))
d.rectangle((0,1180,W,1290),fill=hx('#b9b0a6'));d.rectangle((0,1290,W,H),fill=hx('#8f8a88'))
for i in range(900):x,y=rr.normal((140 if i%2 else 800),120),rr.normal(470,120);r=rr.integers(10,30);d.ellipse((x-r,y-r,x+r,y+r),fill=hx(('#e8892a','#d9571d','#f2b53a','#b8401a')[rr.integers(0,4)]))
for i in range(160):x,y=rr.integers(0,W),rr.integers(1190,H);d.ellipse((x-12,y-6,x+12,y+6),fill=hx(('#e8892a','#d9571d','#f2b53a')[rr.integers(0,3)]))
for x in(140,800):d.rectangle((x-16,560,x+16,1200),fill=hx('#5a3c28'))
im.filter(ImageFilter.GaussianBlur(7)).save('street.png')
# knitted blanket for the phone: cream cable
im=Image.new('RGB',(600,600),hx('#e9b23a'));h=np.zeros((600,600),'f4');q=np.arange(600);X,Yy=np.meshgrid(q,q);u=(X%30)/30;v=((Yy+np.abs(u-.5)*40)%24)/24;s=np.sin(np.pi*np.clip(np.abs(u-.5)*2,0,1))*np.sin(np.pi*v);a=np.array(hx('#d8442c'),'f4')*(.55+.6*s[...,None]);Image.fromarray(np.clip(a,0,255).astype('u1')).save('knit.png');Image.fromarray((s*255).clip(0,255).astype('u1')).save('knit_h.png')
