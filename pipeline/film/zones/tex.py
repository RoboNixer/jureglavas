from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
T_=lambda f:(lambda s:ImageFont.truetype(f,s));PF=T_('pf900.ttf');FR=T_('fredoka.ttf');AB=T_('abril.ttf');CV=T_('caveat.ttf');PH=T_('patrick-hand.ttf');PM=T_('permanent-marker.ttf')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def noise(im,g=4,seed=1):
    r=np.random.default_rng(seed);a=np.asarray(im.convert('RGB'),'f4');h,w=a.shape[:2];n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
# ---- wallpapers (one tile = .44 m)
N=880
im=Image.new('RGB',(N,N),hx('#4b2a6b'));d=ImageDraw.Draw(im)   # hall: aubergine with a pale ogee and a gold dot
for i in range(2):
    for j in range(2):
        cx,cy=220+440*i,220+440*j
        for s,c,w in((1,'#7a4fa0',10),(.72,'#f0b84a',5)):
            P=[(cx+math.copysign(abs(math.sin(a))**1.5,math.sin(a))*150*s,cy-math.cos(a)*205*s) for a in np.linspace(0,2*math.pi,80)];d.line(P,fill=hx(c),width=w,joint='curve')
        d.ellipse((cx-20,cy-20,cx+20,cy+20),fill=hx('#f0b84a'));[d.ellipse((cx+220-14,cy+k*220-14,cx+220+14,cy+k*220+14),fill=hx('#c86aa0')) for k in(0,)]
noise(im,3).save('wp_hall.png')
im=Image.new('RGB',(N,N),hx('#f2a51c'));d=ImageDraw.Draw(im)   # living room: ochre, seventies drops
for i in range(4):
    for j in range(4):
        x,y=110+220*i,110+220*j;k=(i+j)%2;a=(0,180)[k]
        for q,c in((92,'#ffd77a'),(66,'#e0662a'),(40,'#fff0c8'),(18,'#2a7f86')):d.pieslice((x-q,y-q,x+q,y+q),a,a+180,fill=hx(c))
noise(im,3).save('wp_liv.png')
im=Image.new('RGB',(N,N),hx('#f58fb0'));d=ImageDraw.Draw(im)   # bedroom: pink with white stars and moons
rr=np.random.default_rng(4)
def star(d,x,y,r,c,n=5,a0=0):d.polygon([(x+(r if k%2==0 else r*.45)*math.sin(a0+k*math.pi/n),y-(r if k%2==0 else r*.45)*math.cos(a0+k*math.pi/n)) for k in range(2*n)],fill=c)
for i in range(4):
    for j in range(4):
        x,y=110+220*i+(110 if j%2 else 0),110+220*j
        for xx in(x,x-N):
            if (i+j)%3==0:d.ellipse((xx-40,y-40,xx+40,y+40),fill=hx('#fff3d0'));d.ellipse((xx-20,y-50,xx+56,y+30),fill=hx('#f58fb0'))
            else:star(d,xx,y,34,hx('#fff3d0'),5,.2*i)
noise(im,3).save('wp_bed.png')
im=Image.new('RGB',(800,800),hx('#f7ecd6'));d=ImageDraw.Draw(im)   # kitchen wall tiles
for i in range(4):
    for j in range(4):q=int(rr.integers(-6,6));c=tuple(np.clip(np.array(hx('#fbf1dc'))+q,0,255));d.rounded_rectangle((i*200+5,j*200+5,i*200+195,j*200+195),12,fill=tuple(int(v) for v in c))
for i in range(4):d.line((i*200,0,i*200,800),fill=hx('#cdbb9a'),width=7);d.line((0,i*200,800,i*200),fill=hx('#cdbb9a'),width=7)
im.save('tile.png')
im=Image.new('RGB',(800,800),hx('#f6ead4'));d=ImageDraw.Draw(im);[d.rectangle((i*400,j*400,i*400+400,j*400+400),fill=hx('#1d2733')) for i in range(2) for j in range(2) if (i+j)%2];noise(im,3).save('chk.png')
im=Image.new('RGB',(900,900),hx('#17909a'));d=ImageDraw.Draw(im)   # vet tiles
for i in range(6):
    for j in range(12):x=i*150+(75 if j%2 else 0);[d.rounded_rectangle((xx+4,j*75+4,xx+146,j*75+71),6,fill=tuple(int(v) for v in np.clip(np.array(hx('#36b8b4'))+int(rr.integers(-8,8)),0,255))) for xx in(x,x-900)]
im.save('vtile.png')
# ---- rugs, quilt, blanket
im=Image.new('RGB',(1200,500),hx('#c7304a'));d=ImageDraw.Draw(im)
for k,c in enumerate(('#ffe2b0','#c7304a','#f0b84a','#2b2350','#c7304a')):d.rounded_rectangle((24+k*26,24+k*26,1176-k*26,476-k*26),30,outline=hx(c),width=14)
for i in range(6):star(d,250+i*140,250,52,hx('#ffe2b0') if i%2 else hx('#f0b84a'),8)
noise(im,8).save('rug1.png')
im=Image.new('RGB',(1200,500),hx('#1f6f78'));d=ImageDraw.Draw(im)
for i in range(15):d.polygon([(i*100-60,500),(i*100-10,500),(i*100+90,0),(i*100+40,0)],fill=hx(('#f4e6c4','#e0662a','#f2a51c')[i%3]))
noise(im,8).save('rug2.png')
im=Image.new('RGB',(900,900),hx('#3a59c8'));d=ImageDraw.Draw(im)
for i in range(3):
    for j in range(3):
        x,y=150+300*i,150+300*j;k=(i+j)%3;d.rectangle((i*300+8,j*300+8,i*300+292,j*300+292),fill=hx(('#3a59c8','#fff3d0','#ffc23a')[k]));star(d,x,y,92,hx(('#fff3d0','#f04f7a','#3a59c8')[k]),8)
noise(im,5).save('quilt.png')
def bone(d,x,y,L,a,c):
    u=(math.cos(a),math.sin(a));v=(-u[1],u[0]);p=lambda s,t:(x+u[0]*s+v[0]*t,y+u[1]*s+v[1]*t);d.line([p(-L,0),p(L,0)],fill=c,width=int(L*.55))
    for s in(-1,1):
        for t in(-1,1):q=p(s*L*1.05,t*L*.34);r=L*.38;d.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=c)
im=Image.new('RGB',(900,900),hx('#16324f'));d=ImageDraw.Draw(im)
for i in range(3):
    for j in range(3):x,y=150+300*i+(150 if j%2 else 0),150+300*j;[bone(d,xx,y,58,(.5,-.4,.15)[(i+j)%3],hx('#ffe9c0')) for xx in(x,x-900)]
noise(im,6).save('bones.png')
# ---- dials
def dial(name,bg,ink,rim,f,nums=True,word=None,sz=150,acc='#e0303a'):
    S_=1000;im=Image.new('RGB',(S_,S_),hx(bg));d=ImageDraw.Draw(im);c=S_/2;d.ellipse((18,18,S_-18,S_-18),outline=hx(rim),width=14)
    for k in range(60):
        a=k*math.pi/30;r1=462;r0=430 if k%5 else 405;d.line((c+r0*math.sin(a),c-r0*math.cos(a),c+r1*math.sin(a),c-r1*math.cos(a)),fill=hx(ink),width=6 if k%5 else 14)
    if nums:
        for k in range(1,13):a=k*math.pi/6;d.text((c+325*math.sin(a),c-325*math.cos(a)),str(k) if nums is True else nums[k-1],font=f(sz),fill=hx(acc if k==6 else ink),anchor='mm')
    if word:d.text((c,c+150),word,font=f(54),fill=hx(ink),anchor='mm')
    im.save(name)
dial('dial_h.png','#fbf3df','#231a2c','#b98a3c',PF,True,None,150)
dial('dial_l.png','#fff4da','#1d4b52','#1d4b52',FR,True,None,165,'#e0662a')
dial('dial_b.png','#fffdf2','#20274a','#20274a',FR,True,None,175)
# ---- oven display
def led(name,tx,sz=250,c='#ff6a1a'):
    im=Image.new('RGB',(900,344),(8,5,6));d=ImageDraw.Draw(im);f=IN(sz,'Bold');l=Image.new('L',im.size,0);ImageDraw.Draw(l).text((450,172),tx,font=f,fill=255,anchor='mm');g=l.filter(ImageFilter.GaussianBlur(18));a=np.asarray(im,'f4')+np.asarray(g,'f4')[...,None]/255*np.array(hx(c))*.55;a=a*(1-np.asarray(l,'f4')[...,None]/255)+np.array(hx(c))*np.asarray(l,'f4')[...,None]/255*1.0
    Image.fromarray(np.clip(a,0,255).astype('u1')).save(name)
for n,t,s in(('o19','7:00',310),('o18','6:00',310),('opz','PIZZA',260),('ohp','HELP',290),('oer','Err',290),('oeg','EGG',300),('o00','?:??',310),('off','',200)):led(n+'.png',t,s)
im=Image.new('RGB',(700,700),(30,8,4));a=np.zeros((700,700,3),'f4');y,x=np.mgrid[0:700,0:700];g=np.exp(-(((x-350)/330)**2+((y-90)/380)**2));a+=g[...,None]*np.array(hx('#ffb04a'))*1.15+np.array((40,12,5));im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)   # inside of the oven: a pie on a rack
for k in range(15):d.line((k*50,455,k*50,470),fill=(70,40,25),width=5)
d.rectangle((0,462,700,472),fill=(95,60,35));d.ellipse((140,360,560,500),fill=hx('#8a4a1a'));d.ellipse((150,330,550,440),fill=hx('#e8a448'));[d.line((230+k*60,345+abs(k-2)*6,200+k*72,425-abs(k-2)*4),fill=hx('#a65a1c'),width=7) for k in range(5)];im.filter(ImageFilter.GaussianBlur(2)).save('ovin.png')
# ---- bowls: NORMAN goes round
for n,bg,c in(('k','#e8402f','#fff6df'),('h','#ffc22a','#3a1a50'),('l','#2f6fe0','#fff6df'),('b','#35c0a0','#fff6df')):
    im=Image.new('RGB',(2400,260),hx(bg));d=ImageDraw.Draw(im)
    for k in range(3):
        x=400+800*k-(sum(d.textlength(q,font=FR(146)) for q in 'NORMAN')+50)/2
        for ch in 'NORMAN':w_=d.textlength(ch,font=FR(146));d.text((x+w_/2,124),ch,font=FR(146),fill=hx(c),anchor='mm',stroke_width=2,stroke_fill=hx(c));x+=w_+10
    im.save(f'bowl_{n}.png')
# ---- the vet: poster, form, display
im=Image.new('RGB',(900,1200),hx('#fff6e2'));d=ImageDraw.Draw(im);d.rectangle((0,0,900,190),fill=hx('#e8402f'));d.text((450,98),'IS YOUR DOG...',font=AB(104),fill=hx('#fff6e2'),anchor='mm')
def dax(d,x,y,s,f,c):   # little drawing of a sausage dog, f = how round
    b=lambda a,b_,c_,d_:(x+a*s,y+b_*s,x+c_*s,y+d_*s);d.rounded_rectangle(b(-120,-42-22*f,110,30+18*f),int((34+18*f)*s),fill=c);d.ellipse(b(95,-100,175,-30),fill=c);d.rounded_rectangle(b(140,-78,235,-42),int(17*s),fill=c);d.ellipse(b(222,-80,242,-60),fill=(25,15,15));d.polygon([(x+105*s,y-20*s),(x+70*s,y-20*s),(x+110*s,y-80*s),(x+140*s,y-50*s)],fill=c);d.rounded_rectangle(b(92,-85,122,-10),int(14*s),fill=hx('#7a3312'));d.line((x-112*s,y-20*s,x-190*s,y-80*s),fill=c,width=int(13*s));[d.rounded_rectangle(b(q,10,q+24,62),int(9*s),fill=c) for q in(-105,-72,55,85)];d.ellipse(b(148,-84,157,-75),fill=(20,10,10))
for k,(t,f) in enumerate((('a sausage?',0),('a big sausage?',.9),('a sofa?',2.1))):y=340+k*275;dax(d,420,y,1.18,f,hx('#c4661f'));d.text((450,y+118),t,font=FR(72),fill=hx('#1d2733'),anchor='mm')
im.save('poster.png')
im=Image.new('RGB',(900,1200),hx('#ffffff'));d=ImageDraw.Draw(im);d.rectangle((0,0,900,150),fill=hx('#17909a'));d.text((450,76),'PATIENT: NORMAN',font=IN(74),fill='#fff',anchor='mm')
for k,(q,a) in enumerate((('Species','dog (long)'),('Exercise','walks to his bowl'),('Dinners a day','1   1   1'))):y=230+k*270;d.text((60,y),q,font=IN(60,'Bold'),fill=hx('#1d2733'));d.line((60,y+205,840,y+205),fill=hx('#99aabb'),width=4);d.text((90,y+85),a,font=CV(120 if k<2 else 150),fill=hx('#1a3fb0' if k<2 else '#d01f2f'))
im.save('form.png')
def lcd(n,t):im=Image.new('RGB',(700,300),hx('#b9d8a8'));d=ImageDraw.Draw(im);d.text((350,150),t,font=IN(190,'Bold'),fill=hx('#16261a'),anchor='mm');im.save(n)
lcd('kg0.png','8.4 kg');lcd('kg1.png','11.7 kg');lcd('kg2.png','14.9 kg')
# ---- the oven manual: one endless strip
im=Image.new('RGB',(600,2400),hx('#fbf7ea'));d=ImageDraw.Draw(im)
for k in range(6):
    y=k*400;d.line((0,y,600,y),fill=hx('#c9c0a8'),width=5);d.text((40,y+30),('CLOCK','CLOCK (2)','STILL CLOCK','IF LOST','SEE PAGE 1','SORRY')[k],font=IN(66),fill=hx('#e8402f'));
    for j in range(5):d.rounded_rectangle((40,y+130+j*36,40+int(rr.integers(300,520)),y+146+j*36),8,fill=hx('#8a93a0'))
    d.text((560,y+375),f'p. {17+k*19}',font=IN(38,'Bold'),fill=hx('#1d2733'),anchor='rs')
    d.ellipse((420,y+255,520,y+355),outline=hx('#1d2733'),width=7);d.line((470,y+305,470,y+268),fill=hx('#1d2733'),width=7);d.line((470,y+305,500,y+318),fill=hx('#1d2733'),width=7)
im.save('manual.png')
# ---- knitting (stitches) from sleeve/tex.py idea: V-shaped stitches, shade + height
n=128;y,x=np.mgrid[0:n,0:n]/n;h=np.zeros((n,n));
for s in(-1,1):
    for k in(-1,0,1):cx=.5+s*.22;yy=(y+k-.5)*1.0;u=(x-cx)-s*(-(yy))*.42*-1;h=np.maximum(h,np.clip(1-(u/.20)**2-(yy/.72)**2,0,1)**.6)
Image.fromarray((h*255).astype('u1')).save('knit_h.png');Image.fromarray(((.38+.62*h)*255).astype('u1')).convert('RGB').save('knit_s.png')
im=Image.new('RGB',(600,600),hx('#fff07a'));d=ImageDraw.Draw(im);d.rectangle((0,0,600,90),fill=hx('#f6e25e'))
for k,(s,z) in enumerate((("It's RIGHT",128),('in summer!',128))):d.text((300,225+k*140),s,font=PH(z),fill=hx('#1a2f8a'),anchor='mm')
d.ellipse((268,470,332,534),outline=hx('#1a2f8a'),width=8);[d.line((300+46*math.cos(a),502+46*math.sin(a),300+68*math.cos(a),502+68*math.sin(a)),fill=hx('#1a2f8a'),width=8) for a in [k*math.pi/4 for k in range(8)]];im.save('note.png')
a=np.asarray(Image.open('portrait.jpg').convert('RGB'),'f4')/255;h,w=a.shape[:2];a=a[int(h*.12):int(h*.80),int(w*.10):int(w*.98)];a=np.clip(a*1.75,0,1)**.95;Image.fromarray((a*255).astype('u1')).save('portrait2.jpg',quality=94)
print('tex ok')
