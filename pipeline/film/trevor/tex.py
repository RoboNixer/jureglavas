from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
PM=lambda s:ImageFont.truetype('permanent-marker.ttf',s);PH=lambda s:ImageFont.truetype('patrick-hand.ttf',s);HA=lambda s:ImageFont.truetype('homemade-apple.ttf',s);PF=lambda s:ImageFont.truetype('pf900.ttf',s)
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
def mid(d,x,y,t,f,c,**k):d.text((x,y),t,font=f,fill=c,anchor='mm',**k)
# ---------- palm wallpaper (tiles)
N=1200;im=Image.new('RGB',(N,N),hx('#0c4535'));rg=np.random.default_rng(4)
def frond(d,x,y,a,L,c,cs,bend,n=17,wd=1.0):
    p=[];ang=a
    for k in range(n+1):p.append((x,y,ang));x+=L/n*math.cos(ang);y+=L/n*math.sin(ang);ang+=bend/n
    for i,(px,py,an) in enumerate(p[2:]):
        u=(i+2)/n;l=L*.40*math.sin(math.pi*min(1,.18+.80*u))**.8
        for s in(-1,1):
            b=an+s*(1.05-.45*u);tx,ty=px+l*math.cos(b),py+l*math.sin(b);w=L*.030*wd;nx,ny=-math.sin(b),math.cos(b);mx,my=px+l*.45*math.cos(b),py+l*.45*math.sin(b);d.polygon([(px,py),(mx+nx*w,my+ny*w),(tx,ty),(mx-nx*w,my-ny*w)],fill=c);d.line((px,py,tx,ty),fill=cs,width=2)
    d.line([(q[0],q[1]) for q in p],fill=cs,width=6)
def split(d,x,y,a,s,c,cs):   # a monstera-like leaf
    pts=[]
    for k in range(73):
        t=-math.pi+k*2*math.pi/72;r=s*(1-.50*abs(math.sin(t*4.5))**3*(abs(t)>.55))*(.82+.35*math.cos(t))*(1 if abs(t)<2.7 else .75);pts.append((x+r*math.cos(t+a),y+r*math.sin(t+a)))
    d.polygon(pts,fill=c);d.line((x-s*.45*math.cos(a),y-s*.45*math.sin(a),x+s*1.1*math.cos(a),y+s*1.1*math.sin(a)),fill=cs,width=6)
    for k in(-2,-1,1,2):q=a+k*.62;d.line((x,y,x+s*.72*math.cos(q),y+s*.72*math.sin(q)),fill=cs,width=4)
d=ImageDraw.Draw(im)
def wrap(f,x,y,*a,**k):
    for ox in(-N,0,N):
        for oy in(-N,0,N):f(d,x+ox,y+oy,*a,**k)
for i in range(16):wrap(frond,rg.uniform(0,N),rg.uniform(0,N),rg.uniform(0,6.28),rg.uniform(420,560),hx('#13583f'),hx('#0f4c38'),rg.uniform(-.8,.8))
for i,(x,y) in enumerate(((150,220),(620,90),(1000,420),(380,620),(820,800),(180,980),(1080,1080),(620,1150))):wrap(frond,x,y,(-1.9,-.9,-2.4,-1.2,-1.8,-.6,-2.5,-1.4)[i],520,hx(('#2a7f52','#1f7150','#35895a','#2a7f52')[i%4]),hx('#7fbf78'),(-.7,.7)[i%2])
for i,(x,y,s) in enumerate(((420,330,120),(960,140,110),(60,620,125),(660,520,105),(420,900,120),(1000,690,100))):wrap(split,x,y,(-.6,-2.2,-1.1,-.3,-2.0,-1.3)[i],s,hx(('#4c9c5c','#3b8d58')[i%2]),hx('#a7d38a'))
im=im.filter(ImageFilter.GaussianBlur(.8));g=paper(N,N,'#808080',3,2);im=Image.fromarray(np.clip(np.asarray(im,'f4')+np.asarray(g,'f4')-128,0,255).astype('u1'));im.save('palm.png')
# ---------- apricot wallpaper with little moons, bedroom
n=600;im=Image.new('RGB',(n,n),hx('#ffb27a'));d=ImageDraw.Draw(im)
for x,y in((150,150),(450,450)):
    d.ellipse((x-40,y-40,x+40,y+40),fill=hx('#ffe9c8'));d.ellipse((x-22,y-48,x+52,y+26),fill=hx('#ffb27a'))
for x,y in((450,150),(150,450)):d.polygon([(x+(20 if k%2==0 else 9)*math.sin(k*math.pi/5),y-(20 if k%2==0 else 9)*math.cos(k*math.pi/5)) for k in range(10)],fill=hx('#ffe9c8'))
im.save('moon.png')
# duvet: cream with thin blue grid
n=400;im=Image.new('RGB',(n,n),hx('#2f6fd0'));d=ImageDraw.Draw(im)
for k in(0,200):d.rectangle((k,0,k+26,n),fill=hx('#f4f1e6'));d.rectangle((0,k,n,k+26),fill=hx('#f4f1e6'))
im.save('duvet.png')
# ---------- Mrs Bell's note
im=paper(900,1100,'#fff4d6',4);d=ImageDraw.Draw(im)
for k in range(9):d.line((60,250+k*96,840,250+k*96),fill=hx('#cfe0ee'),width=4)
d.line((120,0,120,1100),fill=hx('#f0a0a0'),width=4);ink=hx('#26307c');CV=lambda s:ImageFont.truetype('caveat.ttf',s)
for y,t,s in((170,'Trevor',210),(375,'Breakfast!',170),(610,'7:15',270),(800,'every day,',165),(960,'thank you! x',150)):mid(d,485,y,t,CV(s),ink if t!='7:15' else hx('#d1263a'),stroke_width=4,stroke_fill=ink if t!='7:15' else hx('#d1263a'))
im.save('note.png')
# bowl ring label (wraps round), seed tin label
im=Image.new('RGB',(2400,420),hx('#ffd23a'));d=ImageDraw.Draw(im)
for q in(0,1200):mid(d,600+q,205,'TREVOR',IN(185),hx('#123c7a'))
im.save('bowl.png')
im=Image.new('RGB',(2000,900),hx('#e9432f'));d=ImageDraw.Draw(im);d.rectangle((0,40,2000,70),fill=hx('#fff1cf'));d.rectangle((0,830,2000,860),fill=hx('#fff1cf'))
for q in(0,1000):
    d.ellipse((q+90,110,q+910,790),fill=hx('#fff1cf'));mid(d,q+500,330,'PARROT',PF(130),hx('#14523d'));mid(d,q+500,520,'BREAKFAST',PF(88),hx('#e9432f'));mid(d,q+500,660,'seeds & fruit',PH(110),hx('#14523d'))
im.save('tin.png')
# botanical print: a pineapple in a frame
im=paper(800,1100,'#fbf1d8',4,5);d=ImageDraw.Draw(im)
for k in range(13):a=-math.pi/2+(k-6)*.21;L=330-abs(k-6)*22;x,y=400,470;d.polygon([(x-26,y),(x+L*.5*math.cos(a)-20,y+L*.55*math.sin(a)),(x+L*math.cos(a),y+L*math.sin(a)),(x+L*.5*math.cos(a)+20,y+L*.55*math.sin(a)),(x+26,y)],fill=hx(('#2f8a4e','#1f6f44')[k%2]))
d.ellipse((230,440,570,930),fill=hx('#f2a51f'))
for k in range(-9,10):
    for s in(-1,1):
        for v in range(0,60):
            pass
M=Image.new('L',(800,1100),0);ImageDraw.Draw(M).ellipse((230,440,570,930),fill=255);L_=Image.new('RGB',(800,1100),hx('#f2a51f'));e=ImageDraw.Draw(L_)
for k in range(-14,24):e.line((k*56,440,k*56+490,930),fill=hx('#b86a12'),width=8);e.line((k*56,930,k*56+490,440),fill=hx('#b86a12'),width=8)
im.paste(L_,(0,0),M);mid(d,400,1010,'Ananas',HA(60),hx('#4a3a28'));im.save('print.png')
# tablecloth: raspberry with white daisies
n=800;im=Image.new('RGB',(n,n),hx('#c2255c'));d=ImageDraw.Draw(im)
for x,y in((200,200),(600,600)):
    for k in range(9):a=k*2*math.pi/9;d.ellipse((x+62*math.cos(a)-34,y+62*math.sin(a)-34,x+62*math.cos(a)+34,y+62*math.sin(a)+34),fill=hx('#fff7ee'))
    d.ellipse((x-34,y-34,x+34,y+34),fill=hx('#ffc21f'))
for x,y in((600,200),(200,600)):d.ellipse((x-16,y-16,x+16,y+16),fill=hx('#ff8fb4'))
im.save('cloth.png')
# desk: a mouse mat at work
im=paper(700,300,'#ffe14f',3,8);d=ImageDraw.Draw(im);mid(d,350,150,'WORK',PM(150),hx('#222222'));im.save('work.png')
# feather: alpha not needed, shape is mesh; barbs as fine lines
h,w=512,128;yy,xx=np.mgrid[0:h,0:w].astype('f4');u=(xx-w/2)/(w/2);b=.5+.5*np.sin((yy*.9+abs(u)*46)*1.0);n=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(h,w)).astype('f4'),(0,0),2)*6
s=np.clip(.86+.14*b+.05*n-.18*np.exp(-(u/.05)**2)-.20*abs(u)**3,0,1)*np.clip(.62+.50*(1-yy/h)**.0*(yy/h*-1+1.0)**.35,0,1.05);Image.fromarray((np.clip(s,0,1)*255).astype('u1')).save('barb.png')
# party hat: stripes
im=Image.new('RGB',(1200,600),hx('#ffd23a'));d=ImageDraw.Draw(im)
for k in range(-6,16):d.polygon([(k*150,0),(k*150+75,0),(k*150+75+300,600),(k*150+300,600)],fill=hx('#7a3fe0'))
im.save('hat.png')

# brick wall cut through: .12 m wide x .60 m high
W,H=480,2400;im=Image.new('RGB',(W,H),hx('#c9bfae'));d=ImageDraw.Draw(im);r=np.random.default_rng(6);rh=H//8
for k in range(8):
    y=k*rh
    for (a,b) in(((-40,W+40),) if k%2==0 else ((-40,W//2-14),(W//2+14,W+40))):
        c=np.array(hx('#c4512f'))*r.uniform(.82,1.12);d.rounded_rectangle((a,y+14,b,y+rh-14),16,fill=tuple(int(min(255,q)) for q in c))
n=cv2.resize(r.normal(size=(H//10,W//10)).astype('f4'),(W,H),interpolation=2)*13+r.normal(size=(H,W))*9;im=Image.fromarray(np.clip(np.asarray(im,'f4')+n[...,None],0,255).astype('u1'));im.save('brick.png')
print('tex ok')
