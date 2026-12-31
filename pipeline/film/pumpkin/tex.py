exec(open('/home/claude/jureglavas/pipeline/film/sleeve/tex.py').read().split('# --- stripes: 11.5')[0])
R=np.random.default_rng(4);PMK=lambda s:ImageFont.truetype('permanent-marker.ttf',s);PH_=lambda s:ImageFont.truetype('patrick-hand.ttf',s)
def noise(w,h,cx,cy,s):return cv2.resize(np.random.default_rng(s).normal(size=(cy,cx)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def save(a,n):Image.fromarray(np.clip(a,0,255).astype('u1')).save(n)
def mix(a,b,k):k=np.clip(k,0,1)[...,None];return a*(1-k)+b*k
C=lambda c:np.array(hx(c),'f4')
# --- pumpkin skin: 18 uneven ribs (same formula as pumf in body15.py), crests bright, grooves deep, flecks and streaks
W,H=4096,1536;u=np.linspace(0,1,W)[None].repeat(H,0);v=np.linspace(0,1,H)[:,None].repeat(W,1)
phi=18*u+.32*np.sin(2*np.pi*3*u+1)+.22*np.sin(2*np.pi*5*u+2);g=np.abs(np.sin(np.pi*phi))**.55
def skin(name,groove,crest,hi,pale,gr=0):
    a=mix(np.zeros((H,W,3),'f4')+C(groove),C(crest),g*1.05);a=mix(a,C(hi),(np.clip(g-.75,0,1)*4)*(.35+.25*noise(W,H,90,8,3)));st=noise(W,H,900,7,5);a*=(1+.055*st)[...,None];a*=(1+.07*noise(W,H,40,16,6))[...,None];
    fl=noise(W,H,1000,380,7);a=mix(a,C(pale),np.clip(fl-1.9,0,1)*.9);w=noise(W,H,60,22,8);a=mix(a,C(pale),np.clip(w-1.6,0,1)*.35)
    if gr:a=mix(a,C('#6f8f2a'),np.clip((.16-v)/.14,0,1)*(.55+.3*(1-g)))
    save(a,name)
skin('skin.png','#b83c04','#ff7d12','#ffa032','#ffc983');skin('skin_s.png','#e07a10','#ffb52a','#ffd45a','#fff0b0',1)
hgt=.5+.18*noise(W,H,220,80,11)+.10*noise(W,H,900,330,12)+.12*(np.clip(noise(W,H,150,56,13)-1.3,0,2));save(hgt*170,'skin_h.png')
# inside: wet yellow flesh, soft ribs, a few long fibres
f=noise(W,H,420,14,21)+.7*noise(W,H,120,40,22);a=mix(np.zeros((H,W,3),'f4')+C('#c9500a'),C('#ff9d25'),.10+.85*g+.10*f);a=mix(a,C('#ffd069'),np.clip(f-1.2,0,1)*.45);save(a,'flesh.png');save(128+30*f+40*g,'flesh_h.png')
# --- skies (camera sees them far behind the garden)
def sky(n,cs,clouds=None,stars=0,seed=1,cc='#ffffff'):
    w,h=2400,1600;y=np.linspace(0,1,h);xs_=[p for p,_ in cs];a=np.stack([np.interp(y,xs_,[hx(c)[i] for _,c in cs]) for i in range(3)],-1)[:,None].repeat(w,1).astype('f4')
    if clouds:
        q=sum(noise(w,h,int(7*2**k),int(14*2**k),seed+k)*.55**k for k in range(5));k=np.clip((q-clouds)*1.3,0,1)*np.clip((y[:,None]-.12)*3,0,1);sh=np.clip(cv2.GaussianBlur(k,(0,0),18)-.2,0,1);a=mix(a,C(cc),k*(.96-.25*sh))
    if stars:
        r=np.random.default_rng(3);l=np.zeros((h,w),'f4')
        for i in range(stars):cv2.circle(l,(int(r.integers(w)),int(r.beta(1,1.6)*h*.8)),int(r.choice([1,1,1,2])),float(r.uniform(.4,1)),-1,cv2.LINE_AA)
        a=mix(a,C('#ffffff'),cv2.GaussianBlur(l,(0,0),.8)*1.2)
    save(a,n)
sky('sky_aug.png',[(0,'#1f86e8'),(.55,'#5cb6fa'),(1,'#cdeeff')],.45,seed=31)
sky('sky_oct.png',[(0,'#4f8fd8'),(.5,'#ffc98a'),(.8,'#ffb055'),(1,'#ffd9a0')],.55,seed=41,cc='#ffe9cf')
sky('sky_dusk.png',[(0,'#1c2a72'),(.40,'#5a49a8'),(.62,'#c2609c'),(.80,'#ff9a72'),(1,'#ffc890')],.8,220,51,'#ff9fae')
sky('sky_nite.png',[(0,'#070d30'),(.55,'#15225e'),(.85,'#2f3f8c'),(1,'#4a559e')],None,900)
# --- round window pictures: warm room, gingham curtains, kettle / two people
def win(n,who):
    s=900;a=np.zeros((s,s,3),'f4');yy,xx=np.mgrid[0:s,0:s]/s;a=mix(a+C('#ff9a2a'),C('#ffe9a8'),np.exp(-(((xx-.5)/.36)**2+((yy-.42)/.34)**2)));im=Image.fromarray(a.astype('u1'));d=ImageDraw.Draw(im);k=hx('#7a2e08')
    if who=='kettle':
        k=hx('#4a1a06');d.rounded_rectangle((250,430,600,740),90,fill=k);d.polygon([(560,640),(560,520),(735,380),(765,410)],fill=k);d.arc((290,250,560,560),180,360,fill=k,width=26);d.ellipse((400,392,450,442),fill=k);d.rectangle((60,738,860,790),fill=k)
    if who=='two':
        for x,h,hat in((330,330,1),(585,400,0)):
            d.ellipse((x-72,h,x+72,h+165),fill=k);d.rounded_rectangle((x-135,h+150,x+135,950),70,fill=k)
            if hat:d.pieslice((x-88,h-22,x+80,h+110),180,360,fill=k);d.rounded_rectangle((x-60,h+34,x+118,h+56),10,fill=k)
            else:d.ellipse((x-46,h-62,x+46,h+30),fill=k)
    cur=Image.new('RGB',(s,s));cd=ImageDraw.Draw(cur)
    for i in range(0,s,44):
        for j in range(0,s,44):
            q=(i//44%2)+(j//44%2);cd.rectangle((i,j,i+44,j+44),fill=hx(('#ffe9c4','#ef6a5a','#c4161c')[q]))
    m=Image.new('L',(s,s),0);md=ImageDraw.Draw(m)
    for sg in(0,1):
        P=[(0,0),(430,0)]+[(int(430-370*t**.6),int(640*t)) for t in np.linspace(0,1,24)]+[(0,720)];md.polygon([(p if not sg else (s-p[0],p[1])) for p in P],fill=255)
    fold=(.82+.18*np.sin(np.arange(s)/s*60))[None,:,None];cur=Image.fromarray((np.asarray(cur)*fold).astype('u1'));im.paste(cur,(0,0),m);im.filter(ImageFilter.GaussianBlur(1.5)).save(n)
win('w_kettle.png','kettle');win('w_plain.png','');win('w_two.png','two')
# --- name plate, plant label
im=Image.new('RGBA',(1200,420),(0,0,0,0));d=ImageDraw.Draw(im)
from PIL import ImageFont as IF
f=PMK(188)
for t,y in(('NEXT',108),('WEEKEND',300)):f=fit(PMK,t,1040,200);d.text((600,y),t,font=f,fill=(*hx('#0d2f6e'),255),anchor='mm')
im.save('plate.png')
im=paper(500,820,'#f1dfb6',6,9).convert('RGBA');d=ImageDraw.Draw(im);d.text((250,150),'MY',font=PMK(110),fill=hx('#17325e'),anchor='mm');d.text((250,290),'PUMPKIN',font=fit(PMK,'PUMPKIN',440,130),fill=hx('#17325e'),anchor='mm');im.save('label.png')
# checked rug, wood grain is grain.png
s=960;a=np.zeros((s,s,3),'f4')
for i in range(8):
    for j in range(8):a[i*120:i*120+120,j*120:j*120+120]=C(('#fff0d2','#e8503a','#b51a22')[(i%2)+(j%2)])
a*=(1+.06*noise(s,s,300,300,5))[...,None];save(a,'rug.png')
