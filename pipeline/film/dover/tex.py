import json,math,numpy as np,cv2,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
CV=lambda s:ImageFont.truetype('caveat.ttf',s)
import glob
fl=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True)
def FT(n,s):return ImageFont.truetype([p for p in fl if n in p.replace(' ','')][0],s)
def paper(w,h,c,g=5,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array([int(c[i:i+2],16) for i in(1,3,5)])+n[...,None],0,255).astype('u1'))
def hand(d,x,y,s,f,fill='#1d2f6f',rot=0,anchor='la'):d.text((x,y),s,font=f,fill=fill,anchor=anchor,stroke_width=1,stroke_fill=fill)
# ---------------- the map on my wall: London -> Dover -> Calais -> Paris
T=json.load(open('np/package/land-10m.json'));sc,tr=T['transform']['scale'],T['transform']['translate'];A=[]
for a in T['arcs']:
    x=y=0;p=[]
    for dx,dy in a:x+=dx;y+=dy;p.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    A.append(p)
MW,MH=1600,2000;LO,LA=(-.95,3.35),(48.45,51.90)
merc=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))
def XY(lo,la):return((lo-LO[0])/(LO[1]-LO[0])*MW,(merc(LA[1])-merc(la))/(merc(LA[1])-merc(LA[0]))*MH)
def rings():
    for g in T['objects']['land']['geometries']:
        for poly in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            r=[]
            for i in poly[0]:s=A[i] if i>=0 else A[~i][::-1];r+=s if not r else s[1:]
            yield r
C=dict(LONDON=(-.12,51.50),DOVER=(1.31,51.13),CALAIS=(1.86,50.95),AMIENS=(2.30,49.89),PARIS=(2.35,48.86))
RT=[(-.12,51.50),(.20,51.43),(.52,51.38),(.80,51.33),(1.08,51.28),(1.31,51.13),(1.58,51.05),(1.86,50.95),(1.95,50.72),(1.83,50.45),(1.85,50.11),(2.30,49.89),(2.22,49.62),(2.08,49.42),(2.20,49.12),(2.35,48.86)]
if __name__=='__main__':
    im=paper(MW,MH,'#8fcfd8',4,2);d=ImageDraw.Draw(im);land=Image.new('L',(MW,MH),0);ld=ImageDraw.Draw(land)
    for r in rings():
        q=[XY(lo,max(-80,min(80,la))) for lo,la in r]
        if any(-9000<x<9000 and -9000<y<9000 for x,y in q):ld.polygon(q,fill=255)
    for k,c in((70,'#a5dade'),(38,'#bce6e4'),(14,'#d6f1ea')):im.paste(c,(0,0),land.filter(ImageFilter.GaussianBlur(k/2.2)).point(lambda v,k=k:255 if v>18 else 0))
    lp=paper(MW,MH,'#f6e7c1',5,3);n=np.random.default_rng(4);g=cv2.resize(n.random((26,20)).astype('f4'),(MW,MH),interpolation=2);la=np.asarray(lp,'f4');la=la+(np.array([198,216,150])-la)*np.clip((g-.45)*1.6,0,.75)[...,None];im.paste(Image.fromarray(np.clip(la,0,255).astype('u1')),(0,0),land)
    d=ImageDraw.Draw(im);e=land.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5));e.paste(0,(0,0,MW,6));im.paste('#5f8f94',(0,0),e.point(lambda v:200 if v>90 else 0))
    for i in range(1,6):d.line((i*MW/6,0,i*MW/6,MH),fill='#7fb0ae',width=2);d.line((0,i*MH/6,MW,i*MH/6),fill='#7fb0ae',width=2)
    q=[XY(*p) for p in RT]
    d.line(q[:6],fill='#c9584a',width=10,joint='curve');d.line(q[7:],fill='#c9584a',width=10,joint='curve')
    for i in range(12):
        a,b=q[5],q[7];u,v=i/12,(i+.5)/12;d.line((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v),fill='#c9584a',width=8)
    for k,(lo,l) in C.items():
        x,y=XY(lo,l);r=20 if k in('LONDON','PARIS') else 13;d.ellipse((x-r,y-r,x+r,y+r),fill='#fff',outline='#30363c',width=6);f=FT('ArchivoBlack',92 if k in('LONDON','PARIS') else 76 if k=='DOVER' else 34)
        dx,dy,an=dict(LONDON=(10,-40,'ls'),DOVER=(-30,120,'rm'),CALAIS=(34,34,'lm'),AMIENS=(34,0,'lm'),PARIS=(-46,30,'rm'))[k];d.text((x+dx,y+dy),k,font=f,fill='#30363c',anchor=an,stroke_width=5,stroke_fill='#f9efd2')
    d.text((260,900),'ENGLISH  CHANNEL',font=FT('Cardo-Italic' if any('Cardo-Italic' in p for p in fl) else 'DejaVuSerif',58),fill='#3f7f8d');d.text((640,1420),'FRANCE',font=FT('ArchivoBlack',64),fill='#c0a878');d.text((90,560),'ENGLAND',font=FT('ArchivoBlack',58),fill='#c0a878')
    a=np.asarray(im,'f4')   # folds
    for k in(1,2,3):
        x=k*MW//4;a[:,x-26:x]*=np.linspace(1,.90,26)[None,:,None];a[:,x:x+26]*=np.linspace(1.06,1,26)[None,:,None]
    for k in(1,2,3):
        y=k*MH//4;a[y-26:y]*=np.linspace(1,.90,26)[:,None,None];a[y:y+26]*=np.linspace(1.06,1,26)[:,None,None]
    im=Image.fromarray(np.clip(a,0,255).astype('u1'));W2=Image.new('RGB',(MW+120,MH+120),'#fbf6e8');W2.paste(im,(60,60));W2.save('map.jpg',quality=93)
    json.dump([[(x+60)/(MW+120)-.5,.5-(y+60)/(MH+120)] for x,y in q],open('route.json','w'))
    # flags for the pins
    for n_,c in(('DAD','#1c62c4'),('ME','#d7263d')):
        im=Image.new('RGB',(440 if n_=='DAD' else 340,220),c);d=ImageDraw.Draw(im);d.text((im.width/2,112),n_,font=FT('ArchivoBlack',150),fill='#fff',anchor='mm');im.save(f'flag_{n_.lower()}.png')
    # wooden signs
    for n_ in('DOVER','PARIS'):
        im=paper(1000,330,'#f4ead2',6,7);d=ImageDraw.Draw(im);r=random.Random(3)
        for i in range(60):y=r.uniform(0,330);d.line((0,y,1000,y+r.uniform(-9,9)),fill='#e2d3b2',width=r.randint(1,3))
        f=FT('PermanentMarker',210) if any('PermanentMarker' in p for p in fl) else CV(300)
        d.text((500,150),n_,font=f,fill='#1b3f77',anchor='mm',stroke_width=7,stroke_fill='#1b3f77');im.save(n_.lower()+'_sign.png')
    im=paper(900,620,'#fffdf4',4,9);d=ImageDraw.Draw(im);hand(d,450,200,'Reserved for',CV(170),anchor='mm');hand(d,450,410,'JESS',CV(300),'#d7263d',anchor='mm');im.save('reserved.png')
    # cassette label, tape
    im=paper(900,560,'#f7f1df',4,11);d=ImageDraw.Draw(im);d.rectangle((0,0,900,70),fill='#e2513b');d.rectangle((0,490,900,560),fill='#e2513b');hand(d,450,130,'THE SEA',CV(150),anchor='mm');hand(d,450,425,'(both sides)',CV(100),anchor='mm');d.rounded_rectangle((210,210,690,360),50,fill='#23242a');[d.ellipse((x-52,233,x+52,337),fill='#f3efe4') for x in(300,600)];im.save('tape.png')
    # postcards: front = my own film set (sea.jpg is rendered first), backs in Dad's handwriting
    def back(name,month,lines,stamp):
        im=paper(1480,1040,'#fbf3df',4,20+len(lines));d=ImageDraw.Draw(im);d.line((960,110,960,930),fill='#b9a98a',width=5)
        for i,l in enumerate(lines):hand(d,70,110+i*150,l,CV(170))
        for i in range(3):d.line((1010,560+i*130,1410,560+i*130),fill='#b9a98a',width=4)
        hand(d,1020,440,'Jess',CV(150));hand(d,1020,575,'her bedroom',CV(86))
        s=Image.open('dover.jpg').resize((300,290)).crop(stamp);s=s.resize((250,300));d.rectangle((1140,70,1420,400),fill='#fff');im.paste(s,(1155,85))
        l=Image.new('RGBA',im.size);q=ImageDraw.Draw(l);q.ellipse((950,90,1240,380),outline=(30,30,40,210),width=8);q.ellipse((985,125,1205,345),outline=(30,30,40,210),width=5);q.text((1095,205),'GARAGE',font=FT('ArchivoBlack',46),fill=(30,30,40,220),anchor='mm');q.text((1095,268),month,font=FT('ArchivoBlack',50),fill=(30,30,40,220),anchor='mm');im.paste(l,(0,0),l);im.save(name)
    back('pc_june.png','JUNE',['Good chips.','Lovely view.','Where are','you?  x Dad'],(10,30,130,190));back('pc_sept.png','SEPT',['A seagull stole','my sandwich.','Still here!','      x Dad'],(190,40,300,150))
    im=paper(1480,1040,'#fbf3df',4,31);d=ImageDraw.Draw(im);hand(d,740,300,'Your turn to',CV(290),anchor='mm');hand(d,740,560,'buy ice cream!',CV(290),anchor='mm');hand(d,980,840,'x Dad',CV(250),anchor='mm');im.save('pc_end.png')
    try:s=Image.open('sea.jpg')
    except Exception:s=Image.open('dover.jpg').crop((0,300,2070,1780))
    s=s.resize((1480,int(s.height*1480/s.width)));s=s.crop((0,(s.height-1040)//2,1480,(s.height-1040)//2+1040));d=ImageDraw.Draw(s);f=FT('Pacifico',120) if any('Pacifico' in p for p in fl) else CV(190)
    d.text((740,160),'Greetings from',font=CV(200),fill='#fff',anchor='mm',stroke_width=8,stroke_fill='#1b3f77');d.text((740,800),'DOVER',font=FT('ArchivoBlack',330),fill='#ffd23e',anchor='mm',stroke_width=16,stroke_fill='#c4302b');b=Image.new('RGB',(1480,1040),'#fbf6e8');b.paste(s.crop((40,40,1440,1000)),(40,40));b.save('pc_front.png')
    im=Image.new('RGB',(700,300),'#050506');d=ImageDraw.Draw(im);d.text((350,150),'23:00',font=FT('Anton',250) if 0 else FT('DejaVuSansMono-Bold',210),fill='#ff3b2e',anchor='mm');im.save('clock.png')
    for i,k in enumerate(('0.4','62.0','120.0')):
        im=Image.new('RGB',(520,300),'#dfe8cf');d=ImageDraw.Draw(im);d.text((260,120),k,font=FT('DejaVuSansMono-Bold',150),fill='#1d2a20',anchor='mm');d.text((260,238),'km',font=FT('DejaVuSansMono-Bold',70),fill='#1d2a20',anchor='mm');im.save(f'km{i}.png')
    # wood grain (grey, tinted in the set) + richer copies of the paintings for the set
    r=np.random.default_rng(6);n=cv2.resize(r.random((512,5)).astype('f4'),(1024,1024),interpolation=2)*.55+cv2.resize(r.random((170,3)).astype('f4'),(1024,1024),interpolation=2)*.8+cv2.resize(r.random((1024,40)).astype('f4'),(1024,1024),interpolation=2)*.35
    X,Y=np.meshgrid(np.arange(1024,dtype='f4'),np.arange(1024,dtype='f4'));n=cv2.remap(n,X,Y+14*np.sin(X/170)+7*np.sin(X/61+1),1,borderMode=2);n=(n-n.min())/(n.max()-n.min());Image.fromarray((120+n*135).astype('u1')).save('grain.png')
    for k in('dover','paris','rome'):
        a=np.asarray(Image.open(k+'.jpg'),'f4')/255;l=a.mean(2,keepdims=True);a=np.clip(l+(a-l)*(1.35 if k!='rome' else 1.3),0,1)**(1.45 if k=='dover' else 1.0 if k=='paris' else 1.4);Image.fromarray((a*255).astype('u1')).save(k+'_t.jpg',quality=93)
    a=np.asarray(Image.open('map.jpg'),'f4')/255;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.4,0,1)**1.5*255).astype('u1')).save('map_t.jpg',quality=93)
    # garments
    def stripes(n,cols,ws,ang=0):
        im=Image.new('RGB',(512,512));d=ImageDraw.Draw(im);y=0;i=0
        while y<512:d.rectangle((0,y,512,y+ws[i%len(ws)]),fill=cols[i%len(cols)]);y+=ws[i%len(ws)];i+=1
        im.save(n)
    stripes('g_stripe.png',['#f4efe2','#1f3f73'],[34,34]);stripes('g_deck.png',['#f7f2e4','#1f77c8'],[43,43])
    stripes('g_deck2.png',['#f7f2e4','#d8382f'],[43,43])
    im=Image.new('RGB',(512,512),'#c9372f');d=ImageDraw.Draw(im)
    for i in range(0,512,128):d.rectangle((i,0,i+50,512),fill='#8a1f22');d.rectangle((0,i,512,i+50),fill='#8a1f22')
    for i in range(0,512,128):
        for j in range(0,512,128):d.rectangle((i,j,i+50,j+50),fill='#4d1218')
        d.line((i+88,0,i+88,512),fill='#f0d28a',width=6);d.line((0,i+88,512,i+88),fill='#f0d28a',width=6)
    im.save('g_check.png')
    im=Image.new('RGB',(512,512),'#f7c6cf');d=ImageDraw.Draw(im)
    for i in range(6):
        for j in range(6):x,y=i*86+43*(j%2),j*86+30;[d.ellipse((x+15*math.cos(a)-10,y+15*math.sin(a)-10,x+15*math.cos(a)+10,y+15*math.sin(a)+10),fill='#fff') for a in [k*1.2566 for k in range(5)]];d.ellipse((x-8,y-8,x+8,y+8),fill='#f2b632')
    im.save('g_flower.png')
