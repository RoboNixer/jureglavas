from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf');PH=T_('patrick-hand.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));rr=np.random.default_rng(4)
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def mid(d,x,y,s,f,c):d.text((x,y),s,font=f,fill=hx(c) if isinstance(c,str) else c,anchor='mm')
def fit(f,t,w,s):
    while f(s).getlength(t)>w:s-=2
    return f(s)
# deckchair canvas: stripes across u
for n,a,b,c in(('canv_b','#1467c8','#fff4dc','#0c4a9a'),('canv_r','#e5322c','#fff4dc','#b51f20')):
    im=Image.new('RGB',(560,900),hx(b));d=ImageDraw.Draw(im)
    for i in range(7):
        if i%2==0:d.rectangle((i*80,0,i*80+79,900),fill=hx(a));d.rectangle((i*80+8,0,i*80+13,900),fill=hx(c));d.rectangle((i*80+66,0,i*80+71,900),fill=hx(c))
    noise(im,6,3).save(n+'.png')
# newspaper: right half = front page with a big headline, left half = back page
def ladder(d,x,y,w,h,c,lw=9):
    d.line((x,y+h,x+w*.18,y),fill=c,width=lw);d.line((x+w,y+h,x+w*.82,y),fill=c,width=lw)
    for i in range(6):
        u=(i+.6)/6.4;d.line((x+w*.18*u,y+h*(1-u),x+w-w*.18*u,y+h*(1-u)),fill=c,width=lw-2)
def page(name,title,lines,kind):
    W,H=900,1180;im=Image.new('RGB',(W,H),hx('#efe7d6'));d=ImageDraw.Draw(im);k=hx('#1b1a1c');r=np.random.default_rng(hash(name)%99)
    if kind=='front':
        mid(d,W/2,78,'THE ROOF TIMES',fit(PF,'THE ROOF TIMES',W-90,120),k);d.line((40,146,W-40,146),fill=k,width=5);d.line((40,156,W-40,156),fill=k,width=2);y=180
        for q in lines:f=fit(PF,q,W-90,230);b=f.getbbox(q);d.text(((W-f.getlength(q))/2,y-b[1]),q,font=f,fill=k);y+=b[3]-b[1]+34
        y+=10;d.rectangle((45,y,520,min(H-60,y+420)),fill=hx('#c9bfae'));ladder(d,190,y+40,180,330,hx('#8a8172'),14);f=PF(150);d.text((385,y+110),'?',font=f,fill=k);X=(560,W-45);Y=y
    else:
        mid(d,W/2,80,title,fit(PF,title,W-90,110),k);d.line((40,140,W-40,140),fill=k,width=4);n=9;s=58;x0,y0=(W-n*s)/2,190
        for i in range(n):
            for j in range(n):d.rectangle((x0+i*s,y0+j*s,x0+i*s+s,y0+j*s+s),fill=k if r.random()<.24 else hx('#fbf6ea'),outline=k,width=3)
        X=(45,W-45);Y=y0+n*s+40
    cw=(X[1]-X[0]-30)//2 if kind!='front' else X[1]-X[0]
    for c in range(2 if kind!='front' else 1):
        y=Y
        while y<H-50:d.line((X[0]+c*(cw+30),y,X[0]+c*(cw+30)+cw*(1 if r.random()>.2 else r.uniform(.4,.9)),y),fill=hx('#77706a'),width=8);y+=22
    if kind=='front':
        y=min(H-60,Y+420)+24
        while y<H-40:d.line((45,y,520,y),fill=hx('#77706a'),width=8);y+=22
    noise(im,5,5).save(name+'.png')
page('news_win','',['LADDER:','STILL NO','NEWS'],'front');page('news_back','PUZZLES','','back');page('news_apr','',['BACK IN','FIVE','MINUTES'],'front')
# label on the ladder, tag on the chair, stake in the gutter, telly
im=Image.new('RGB',(900,190),hx('#fff7e2'));mid(ImageDraw.Draw(im),450,92,"GRANDAD'S",fit(PM,"GRANDAD'S",820,170),'#1b2f6e');noise(im,4).save('lab.png')
im=Image.new('RGB',(620,420),hx('#fff3d6'));d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,603,403),30,outline=hx('#d8294a'),width=8);mid(d,310,128,'for',PM(100),'#1b2f6e');mid(d,310,262,'ROSIE x',fit(PM,'ROSIE x',520,190),'#d8294a');noise(im,4).save('tag.png')
im=Image.new('RGB',(560,300),hx('#ffffff'));mid(ImageDraw.Draw(im),280,150,'TOMS',fit(PM,'TOMS',500,200),'#2a7a34');noise(im,3).save('stake.png')
im=Image.new('RGB',(960,720),hx('#1b62c9'));d=ImageDraw.Draw(im)
for i in range(720):d.line((0,i,960,i),fill=tuple(int(a+(b-a)*i/720) for a,b in zip(hx('#123a9a'),hx('#3aa0f0'))))
d.polygon([(200,520),(480,250),(760,520)],fill=hx('#ff7a3a'));d.rectangle((260,520,700,720),fill=hx('#ffd9c0'));[d.ellipse((x-46,y-34,x+46,y+34),fill=hx('#ffffff')) for x,y in((560,150),(620,120),(680,150),(620,165))]
for x,y in((560,230),(620,250),(680,225),(590,290),(655,300)):d.ellipse((x-9,y-9,x+9,y+9),fill=(255,255,255))
d.rounded_rectangle((40,40,430,150),26,fill=hx('#ffd23a'));mid(d,235,95,'WEATHER',fit(IN,'WEATHER',330,90),'#10224a');mid(d,480,640,'ROOFS: 4°',fit(IN,'ROOFS: 4°',560,120),'#10224a');im.save('tv.png')
# plaster, meadow
im=Image.new('RGB',(900,900),hx('#f79ab8'));noise(im,5,8).save('plas.png')
