exec(open('/home/claude/jureglavas/pipeline/film/sleeve/tex.py').read().split('# --- stripes: 11.5')[0])
R=np.random.default_rng(4);PMK=lambda s:ImageFont.truetype('permanent-marker.ttf',s)
def noise(w,h,cx,cy,s):return cv2.resize(np.random.default_rng(s).normal(size=(cy,cx)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def save(a,n):Image.fromarray(np.clip(a,0,255).astype('u1')).save(n)
C=lambda c:np.array(hx(c),'f4')
def mix(a,b,k):k=np.clip(k,0,1)[...,None];return a*(1-k)+b*k
# --- blush hand-made wall tiles, 8 x 4 per picture (.8 x .2 m ... running bond)
W,H=2048,1024;tw,th=256,128;yy,xx=np.mgrid[0:H,0:W];row=yy//th;xo=(xx+(row%2)*tw//2)%W;c_=xo//tw;fx=(xo%tw)/tw;fy=(yy%th)/th
q=np.random.default_rng(3);sh=q.uniform(-1,1,(8,8));tx=q.uniform(-1,1,(8,8));ty=q.uniform(-1,1,(8,8))
a=np.zeros((H,W,3),'f4')+C('#f7a98f');a*=(1+.085*sh[row,c_]+.03*noise(W,H,60,30,2))[...,None];a=mix(a,C('#ffd0b8'),.35*(np.clip(tx[row,c_],0,1)))
ed=np.minimum(np.minimum(fx,1-fx)*tw,np.minimum(fy,1-fy)*th);gr=ed<4.5;a[gr]=C('#fff0e4');save(a,'tile.png')
h=np.clip(ed/13,0,1)**.5*150+ (fx-.5)*tx[row,c_]*46+(fy-.5)*ty[row,c_]*46+noise(W,H,40,20,5)*7;h[gr]=0;save(cv2.GaussianBlur(h.astype('f4'),(0,0),1.6)+30,'tile_h.png')
# --- terrazzo worktop
a=np.zeros((1400,2000,3),'f4')+C('#fbf0e2');im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im);r=random.Random(5)
for i in range(1500):
    x,y=r.randrange(2000),r.randrange(1400);s=r.choice((5,7,10,14,20));n=r.randrange(4,7);A0=r.uniform(0,6);d.polygon([(x+s*r.uniform(.6,1.2)*math.cos(A0+k*6.283/n),y+s*r.uniform(.6,1.2)*math.sin(A0+k*6.283/n)) for k in range(n)],fill=hx(r.choice(('#e58d72','#c9b49c','#8d4a6b','#e6c08a','#d9d0c4','#b06a8c'))))
im.filter(ImageFilter.GaussianBlur(.8)).save('terr.png')
# --- notes in Gran's hand
def hw(d,x,y,s,f,c,seed=0,anchor='mm'):d.text((x,y),s,font=f,fill=hx(c),anchor=anchor)
def note(name,lines,w,h,bg,c='#1b3f9e',sz=(200,),tilt=-2,tape=None):
    im=paper(w,h,bg,3,len(name)).convert('RGBA');l=Image.new('RGBA',(w,h));d=ImageDraw.Draw(l);y=h*.5-sum(sz[min(i,len(sz)-1)] for i in range(len(lines)))*.46+sz[0]*.42
    for i,s in enumerate(lines):
        z=sz[min(i,len(sz)-1)];f=fit(CV,s,w*.90,z);
        for ox,oy in((0,0),(5,0),(0,5),(5,5),(-4,0),(0,-4)):d.text((w/2+ox,y+oy),s,font=f,fill=hx(c),anchor='mm')
        y+=z*.92
    im.alpha_composite(l.rotate(tilt*-1,resample=3));im.convert('RGB').save(name)
note('n_jan.png',['Bring my','tub back, love!','x Gran'],1000,760,'#ffe27a',sz=(230,230,170))
note('n_jan2.png',['My tub?','x Gran'],1000,760,'#ffb3c8',sz=(330,190))
note('n_jan3.png',['TUB!!','x Gran'],1000,760,'#a8e6a0',sz=(400,190))
note('n_new.png',['BRAND','NEW!','x Gran'],760,900,'#fff6e2',c='#c01f3a',sz=(270,290,170),tilt=1)
note('n_fish.png',['The fish','is fine!','x Gran'],1000,820,'#fff3c4',sz=(280,280,180))
note('n_end.png',['Happy New Year!','Now bring','them back.','x Gran'],1200,1060,'#ffd95e',c='#0d1c5c',sz=(230,250,250,190))
for i,s in enumerate(['Stew','Crumble','Roasties','Lasagne','Pea soup','Gravy','Curry','Sprouts','Rice pud','Trifle','Goulash','Soup']):   # masking tape
    w,h=760,210;p=paper(w,h,'#f6e6bd',5,i);p=np.dstack([np.asarray(p),np.full((h,w),255,'u1')]);rr=np.random.default_rng(i)
    for y in range(h):p[y,:int(8+10*abs(math.sin(y*.21+i))+rr.uniform(0,5)),3]=0;p[y,w-int(8+10*abs(math.sin(y*.19+i*2))+rr.uniform(0,5)):,3]=0
    p=Image.fromarray(p);d=ImageDraw.Draw(p);f=fit(PMK,s,640,150);d.text((w/2,h/2-4),s,font=f,fill=hx('#1d2a55'),anchor='mm');p.save(f'tp{i}.png')
# --- old shelf paper: faded by the sun, still bright where the tubs stood (x across .64 m, y depth .32 m)
def shelfp(name,shapes,seed):
    w,h=2048,1024;yy,xx=np.mgrid[0:h,0:w];ch=(((xx//64)%2)+((yy//64)%2));br=np.where((ch==2)[...,None],C('#e8455a'),np.where((ch==1)[...,None],C('#f79aa2'),C('#fff4ea')));gr_=br@np.array([.3,.6,.1]);fa=(gr_[...,None]*.25+br*.18+C('#ead9bf')*.57)
    m=Image.new('L',(w,h),0);d=ImageDraw.Draw(m)
    for x,y,a,b,k in shapes:
        if k=='r':d.rounded_rectangle((x-a/2,y-b/2,x+a/2,y+b/2),36,fill=255)
        else:d.ellipse((x-a/2,y-b/2,x+a/2,y+b/2),fill=255)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(5)),'f4')/255;o=fa*(1-m[...,None])+br*m[...,None];o*=(1+.03*noise(w,h,60,30,seed))[...,None];save(o,name)
shelfp('sp0.png',[(330,560,430,330,'r'),(840,520,330,330,'c'),(1290,600,420,300,'r'),(1740,540,330,330,'c')],1)
shelfp('sp1.png',[(300,540,330,330,'c'),(760,560,440,300,'r'),(1690,540,440,330,'r')],2)
shelfp('sp2.png',[(380,560,480,340,'r'),(900,560,330,330,'r'),(1330,560,320,320,'c'),(1750,540,340,340,'r')],3)
# lace edge of the shelf paper: scallops with holes
w,h=2048,190;S4=2;m=Image.new('L',(w*S4,h*S4),0);d=ImageDraw.Draw(m);n=16;sw=w*S4/n;d.rectangle((0,0,w*S4,70*S4),fill=255)
for i in range(n):
    cx=(i+.5)*sw;d.ellipse((cx-sw/2,-20*S4+20*S4,cx+sw/2,160*S4),fill=255)
for i in range(n):
    cx=(i+.5)*sw
    for k in range(5):a=math.pi*(.12+.19*k);d.ellipse((cx+math.cos(a)*sw*.33-9*S4,75*S4+math.sin(a)*56*S4-9*S4,cx+math.cos(a)*sw*.33+9*S4,75*S4+math.sin(a)*56*S4+9*S4),fill=0)
    d.ellipse((cx-15*S4,66*S4,cx+15*S4,96*S4),fill=0)
al=np.asarray(m.resize((w,h),Image.LANCZOS));o=np.zeros((h,w,4),'u1');o[...,:3]=hx('#fff6e6');o[...,3]=al;yy=np.mgrid[0:h,0:w][0];o[(yy>22)&(yy<34),:3]=hx('#f0808c');Image.fromarray(o).save('lace.png')
# --- egg cup stripes, bottle stripes
def stripes(name,cols,n=64):
    a=np.zeros((n*8,8,3),'u1')
    for i in range(n):a[i*8:(i+1)*8]=hx(cols[i%len(cols)])
    Image.fromarray(a).save(name)
stripes('st_bot.png',['#0fa3b1']*4+['#fff4de']+['#ffc21f']*1+['#fff4de'],28)
# --- hall wallpaper: duck-egg with little white daisies
T=1200;im=Image.new('RGB',(T,T),hx('#8fcfc6'));d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4):
        x,y=150+i*300,150+j*300+(150 if i%2 else 0);y%=T
        for oy in(-T,0,T):
            d.line((x,y+oy+20,x-20,y+oy+95),fill=hx('#3f8f86'),width=8)
            for k in range(9):a=k*math.tau/9;d.ellipse((x+34*math.cos(a)-18,y+oy+34*math.sin(a)-18,x+34*math.cos(a)+18,y+oy+34*math.sin(a)+18),fill=hx('#fff8ec'))
            d.ellipse((x-19,y+oy-19,x+19,y+oy+19),fill=hx('#ffc52e'))
im.filter(ImageFilter.GaussianBlur(1.4)).save('hall.png')
# --- the street outside Gran's door: snow, soft
w,h=1000,1600;y=np.linspace(0,1,h);cs=[(0,'#8fc4f5'),(.45,'#d8ecff'),(.52,'#fff3e2'),(1,'#fff3e2')];a=np.stack([np.interp(y,[p for p,_ in cs],[hx(c)[i] for _,c in cs]) for i in range(3)],-1)[:,None].repeat(w,1).astype('u1');im=Image.fromarray(a);d=ImageDraw.Draw(im)
for x,s,c in((60,1.0,'#6f9a8a'),(930,1.1,'#5f8f82'),(260,.7,'#8fb3a8'),(760,.75,'#8fb3a8')):
    for k in range(4):zz=850-k*90*s;ww=(120-22*k)*s;d.polygon([(x-ww,zz),(x+ww,zz),(x,zz-190*s)],fill=hx(c));d.polygon([(x-ww*.5,zz-95*s),(x+ww*.5,zz-95*s),(x,zz-190*s)],fill=hx('#f6fbff'))
d.rectangle((330,560,700,850),fill=hx('#e8896f'));d.polygon([(300,570),(515,420),(730,570)],fill=hx('#f8fbff'))
for x in(390,560):d.rectangle((x,640,x+80,730),fill=hx('#ffd778'))
d.rectangle((0,840,w,h),fill=hx('#f3f8ff'));d.polygon([(420,840),(600,840),(900,h),(100,h)],fill=hx('#dfe9f6'))
im=im.filter(ImageFilter.GaussianBlur(9));save(np.asarray(im,'f4')*(1+.02*noise(w,h,30,40,3))[...,None],'street.png')
# door mat, floor tiles (bath)
im=paper(1200,700,'#b9834a',16,4);d=ImageDraw.Draw(im);d.rounded_rectangle((40,40,1160,660),30,outline=hx('#5b3416'),width=16);d.text((600,350),'HELLO LOVE',font=fit(AB,'HELLO LOVE',980,220),fill=hx('#4a2810'),anchor='mm');im.save('mat.png')

im=Image.new('RGB',(900,900));yy,xx=np.mgrid[0:900,0:900];ch=((xx//50)%2)+((yy//50)%2);save(np.where((ch==2)[...,None],C('#d8102c'),np.where((ch==1)[...,None],C('#f2808e'),C('#fff8f0'))),'ging.png')
w,h=760,370;p=np.dstack([np.asarray(paper(w,h,'#fff4dc',4,3)),np.full((h,w),255,'u1')]);p=Image.fromarray(p);d=ImageDraw.Draw(p);d.rectangle((14,14,w-14,h-14),outline=hx('#c8233a'),width=8);d.text((w/2,112),'Plum jam',font=CV(170),fill=hx('#7a2a55'),anchor='mm');d.line((90,130,670,96),fill=hx('#1d2a55'),width=16);d.text((w/2,262),'SOUP',font=PMK(170),fill=hx('#1d2a55'),anchor='mm');p.save('tpjam.png')
