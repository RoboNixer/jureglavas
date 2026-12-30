exec(open('texlib.py').read())
from PIL import ImageChops
K='#1c1a22'
# ---- cardboard house front, 40 x 42 cm, 4 px/mm, alpha = door + windows
W,H=1600,1680;im=card(W,H,3);d=ImageDraw.Draw(im)
def P(x,z):return(W/2+x*4000,H-z*4000)
DO=[P(-.052,0),P(-.052,.115)]+[P(-.052*math.cos(a),.115+.045*math.sin(a)) for a in np.linspace(0,math.pi,24)]+[P(.052,.115),P(.052,0)]
WN=[[P(x-.032,.095),P(x-.032,.160),P(x+.032,.160),P(x+.032,.095)] for x in(-.128,.128)]
for q,c in((DO,'#e8352c'),(WN[0],'#1f7ad0'),(WN[1],'#1f7ad0')):
    l,e=L_(W,H);wob(e,q if q is DO else q+q[:1],64);im=crayon(im,l,c,.25)
# flowers and grass along the bottom, felt-tip
l,e=L_(W,H);r=np.random.default_rng(4)
for x in np.linspace(20,W-20,95):
    if abs(x-W/2)>250:h_=r.uniform(60,190);wob(e,[(x,H),(x+r.normal()*18,H-h_)],15)
im=crayon(im,l,'#2e9a3a',.25)
for x,z,c in((-.165,.055,'#ffd21c'),(-.085,.050,'#ff5a9a'),(.080,.052,'#ff8a1c'),(.150,.060,'#ff5a9a')):
    l,e=L_(W,H);X,Y=P(x,z);[e.ellipse((X+34*math.cos(a)-24,Y+34*math.sin(a)-24,X+34*math.cos(a)+24,Y+34*math.sin(a)+24),fill=255) for a in np.linspace(0,6.28,7)[:-1]];im=crayon(im,l,c,.2)
    d=ImageDraw.Draw(im);d.ellipse((X-18,Y-18,X+18,Y+18),fill=C('#fff3b0'))
# round attic window
X,Y=P(0,.335);l,e=L_(W,H);e.ellipse((X-105,Y-105,X+105,Y+105),fill=255);e.ellipse((X-62,Y-62,X+62,Y+62),fill=0);im=crayon(im,l,'#ffd21c',.2)
al=Image.new('L',(W,H),0);a=ImageDraw.Draw(al);a.polygon([P(-.2,0),P(-.2,.275),P(0,.42),P(.2,.275),P(.2,0)],fill=255);a.polygon(DO,fill=0);[a.polygon(q,fill=0) for q in WN];a.ellipse((X-60,Y-60,X+60,Y+60),fill=0)
for x in(-.128,.128):a.line([P(x,.095),P(x,.160)],fill=255,width=26);a.line([P(x-.032,.128),P(x+.032,.128)],fill=255,width=26)
im.putalpha(al.filter(ImageFilter.GaussianBlur(1)));im.save('front.png')
dk=Image.new('RGB',(W,H),C('#8a6238'));dk.putalpha(al);dk.save('frontb.png')
c=card(1600,1200,5);c.save('card.png')
# roof: rows of green paper scallops
R=Image.new('RGB',(1600,1000),C('#1f8f5a'));d=ImageDraw.Draw(R)
for j in range(9,-1,-1):
    for i in range(-1,12):
        x=i*150+(75 if j%2 else 0);y=j*108;v=r.uniform(.82,1.12);c=tuple(int(min(255,q*v)) for q in C(('#2fae6c','#25a07a','#58bf58')[int(r.integers(3))]));d.rounded_rectangle((x+3,y-60,x+147,y+150),72,fill=c,outline=C('#0f5a38'),width=5)
R.save('roof.png')
def plank(fn,w,h,f,c='#fff6df',seed=1):
    n=noise(h,w,7);a=np.array(C(c),'f4')+(n[...,None]-.5)*9;im=Image.fromarray(np.clip(a,0,255).astype('u1'));im=f(im) or im;im.save(fn)
def s1(im):kid(im,'KEVIN',520,55,250,'#d8202c',44,1,6,900)
plank('sign.png',1040,360,s1)
def s2(im):kid(im,'KEVIN',500,50,150,'#d8202c',28,1,6,640);kid(im,'SINGS',500,245,170,K,30,1,9,760);kid(im,'FRIDAY!',500,470,190,'#1456c8',34,1,14,880)
plank('friday.png',1000,720,s2,'#fff0a8')
def sticky(fn,tx,c,s,a):
    im=Image.new('RGB',(600,600),C(c));f=hw(s);d=ImageDraw.Draw(im);l=Image.new('L',(600,600),0);e=ImageDraw.Draw(l);w=f.getlength(tx);e.text((300-w/2,300-s*.62),tx,font=f,fill=255,stroke_width=4);l=l.rotate(a,resample=Image.BICUBIC);im.paste(C('#1b2f8a'),(0,0),l);im.save(fn)
for i,(t,c,s,a) in enumerate((('battery!','#ffe14a',190,6),('battery','#ffe14a',200,-5),('BATTERY','#ff9ac0',170,4),('9V !!!','#9fe07a',230,8),('battery??','#ffe14a',165,-9))):sticky(f'st{i}.png',t,c,s,a)
# clock 03:00, battery pack (invented brand), child's drawing
def seg(d,x,y,s,ch,c):
    Q=dict(zip('0123456789',('abcdef','bc','abged','abgcd','fgbc','afgcd','afgedc','abc','abcdefg','abcfgd')))[ch];w=s*.5;t=s*.10;g=t*.7
    M=dict(a=((g,0),(w-g,0)),b=((w,g),(w,s/2-g)),c=((w,s/2+g),(w,s-g)),d=((g,s),(w-g,s)),e=((0,s/2+g),(0,s-g)),f=((0,g),(0,s/2-g)),g=((g,s/2),(w-g,s/2)))
    for k in Q:(a,b),(e,f)=M[k];d.line([(x+a,y+b),(x+e,y+f)],fill=c,width=int(t*1.4))
im=Image.new('RGB',(1100,460),(6,3,4));d=ImageDraw.Draw(im)
for i,ch in enumerate('0300'):seg(d,(120,360,660,900)[i],70,320,ch,(255,38,26))
for y in(160,300):d.ellipse((560,y-20,600,y+20),fill=(255,38,26))
im.save('clock.png')
im=Image.new('RGB',(800,1150),C('#0c6a5a'));d=ImageDraw.Draw(im);d.rectangle((0,0,800,330),fill=C('#ffd21c'));f=F(150);d.text((400-f.getlength('VOLTO')/2,45),'VOLTO',font=f,fill=C('#0c3a34'));f=F(74,'Bold');d.text((400-f.getlength('for alarms')/2,205),'for alarms',font=f,fill=C('#0c3a34'));d.rounded_rectangle((345,-40,455,30),30,fill=(240,240,240));im.save('pack.png')
im=Image.new('RGB',(530,900),C('#17181c'));d=ImageDraw.Draw(im);d.rectangle((0,0,530,330),fill=C('#e08a2c'));f=F(250);d.text((265-f.getlength('9V')/2,400),'9V',font=f,fill=C('#ffd21c'));f=F(92);d.text((265-f.getlength('VOLTO')/2,120),'VOLTO',font=f,fill=(20,20,24));im.save('batt.png')
w,h=1100,1400;im=Image.fromarray(np.clip(np.array(C('#fffdf4'),'f4')+(noise(h,w,6)[...,None]-.5)*6,0,255).astype('u1'))
l,d=L_(w,h);kid(l,'ME + KEVIN',550,80,160,255,28,1,21,960);im=crayon(im,l,'#d8202c',.35)
l,d=L_(w,h);d.ellipse((560,440,1000,880),outline=255,width=34);d.ellipse((740,620,820,700),fill=255);wob(d,[(620,470),(560,350),(470,330)],24);wob(d,[(900,450),(980,350),(1040,360)],24)
for s in(0,1,2):wob(d,[(590+s*20,700+s*70),(470+s*30,730+s*90),(430+s*40,860+s*90)],24)
im=crayon(im,l,'#1f9a3c',.35)
l,d=L_(w,h);d.ellipse((190,620,390,820),outline=255,width=30);wob(d,[(290,820),(290,1090)],34);wob(d,[(290,900),(430,820)],30);wob(d,[(290,900),(160,980)],30);wob(d,[(290,1090),(200,1290)],32);wob(d,[(290,1090),(390,1290)],32);im=crayon(im,l,'#1456c8',.35)
l,d=L_(w,h);[d.ellipse((x-14,y-14,x+14,y+14),fill=255) for x,y in((250,700),(330,700))];wob(d,[(235,745),(265,775),(315,775),(345,745)],16);im=crayon(im,l,K,.2);im.save('drawing.png')
