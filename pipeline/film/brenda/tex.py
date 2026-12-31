from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,glob
exec(open('knit.py').read().split('H=')[0].split('# ---')[0]) if 0 else None
FB=glob.glob('/usr/share/fonts/**/*.*tf',recursive=True);IN=lambda s,w='Black':ImageFont.truetype([p for p in FB if 'Inter' in p and w in p and 'Italic' not in p and 'Display' not in p][0],s)
PM=lambda s:ImageFont.truetype('permanent-marker.ttf',s);PH=lambda s:ImageFont.truetype('patrick-hand.ttf',s);HA=lambda s:ImageFont.truetype('homemade-apple.ttf',s)
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
def mid(d,x,y,t,f,c):d.text((x,y),t,font=f,fill=c,anchor='mm')
# sign on the bench: painted board
g=np.asarray(Image.open('grain.png').convert('L').resize((1200,460)),'f4')/255
im=Image.fromarray(np.clip(np.array(hx('#fff3d6'))*(.80+.25*g[...,None]),0,255).astype('u1'));d=ImageDraw.Draw(im);d.rectangle((14,14,1186,446),outline=hx('#c8342c'),width=12)
mid(d,600,150,'RESERVED',IN(190),hx('#c8342c'));mid(d,600,345,'1 January, sunrise. Me & Tom',PM(76),hx('#26365e'));im.save('sign.png')
# ear tag
im=Image.new('RGB',(600,420),hx('#ffd21f'));d=ImageDraw.Draw(im);d.ellipse((275,28,325,78),fill=hx('#8a6a00'));mid(d,300,250,'BRENDA',IN(138),hx('#1c1c1c'));im.save('eartag.png')
# note on the flask
im=paper(700,440,'#fffaf0');d=ImageDraw.Draw(im);CV=ImageFont.truetype('caveat.ttf',210);d.text((350,130),'Tomorrow,',font=CV,fill=hx('#20305c'),anchor='mm',stroke_width=3,stroke_fill=hx('#20305c'));d.text((370,310),'love. x',font=CV,fill=hx('#20305c'),anchor='mm',stroke_width=3,stroke_fill=hx('#20305c'));im.save('note.png')
# mug tape with a name (three of them)
for n,t,c in(('mug_me','ME','#d42a55'),('mug_tom','TOM','#0d5f86'),('mug_br','BRENDA','#1d1d1d')):
    im=paper(700,260,'#fff6d8',3);d=ImageDraw.Draw(im);mid(d,350,130,t,PM(190 if len(t)<5 else 150),hx(c));im.save(n+'.png')
# tartan for the flask
n=720;w=np.zeros((n,n,3),'f4')+np.array(hx('#c21f2e'),'f4')
def band(c0,wd,c,a):
    for ax in(0,1):
        k=np.zeros(n,'f4');k[(np.arange(n)+n-c0)%n<wd]=1;m=(k[:,None] if ax else k[None,:])*a;w[:]=w*(1-m[...,None])+np.array(hx(c),'f4')*m[...,None]
for o in(0,360):band(o+40,96,'#12345e',.62);band(o+150,14,'#ffd45e',.8);band(o+226,60,'#0f5a4a',.55);band(o+300,10,'#ffffff',.75)
tw=((np.add.outer(np.arange(n),np.arange(n))//3)%2)*10-5;Image.fromarray(np.clip(w+tw[...,None],0,255).astype('u1')).save('tartan.png')
# alarm clock face, no hands
im=Image.new('RGB',(800,800),hx('#fff8e6'));d=ImageDraw.Draw(im)
for i in range(60):
    a=i*math.pi/30;r=372;k=34 if i%5==0 else 14;d.line((400+r*math.sin(a),400-r*math.cos(a),400+(r-k)*math.sin(a),400-(r-k)*math.cos(a)),fill=hx('#222222'),width=9 if i%5==0 else 4)
for i in range(1,13):a=i*math.pi/6;mid(d,400+278*math.sin(a),400-278*math.cos(a),str(i),IN(92),hx('#1c1c1c'))
im.save('face.png')
# digital clock: 6:00 PM
SEG={'0':'abcdef','6':'acdefg','1':'bc','5':'acdfg','7':'abc','9':'abcdfg','2':'abged','8':'abcdefg'}
def seg(d,x,y,w,h,c,s,t=26):
    P=dict(a=((x+t,y),(x+w-t,y)),g=((x+t,y+h/2),(x+w-t,y+h/2)),d=((x+t,y+h),(x+w-t,y+h)),f=((x,y+t),(x,y+h/2-t)),b=((x+w,y+t),(x+w,y+h/2-t)),e=((x,y+h/2+t),(x,y+h-t)),c=((x+w,y+h/2+t),(x+w,y+h-t)))
    for k,(p,q) in P.items():
        if k in s:d.line((*p,*q),fill=c,width=t)
im=Image.new('RGB',(1000,420),(6,4,8));d=ImageDraw.Draw(im);R=hx('#ff3b2a')
seg(d,56,80,130,260,R,SEG['6']);d.ellipse((230,130,262,162),fill=R);d.ellipse((230,250,262,282),fill=R);seg(d,306,80,130,260,R,SEG['0']);seg(d,488,80,130,260,R,SEG['0'])
mid(d,815,212,'PM',IN(205),hx('#ffcf3a'));gl=im.filter(ImageFilter.GaussianBlur(16));im=Image.fromarray(np.clip(np.asarray(im,'f4')+np.asarray(gl,'f4')*.7,0,255).astype('u1'));im.save('digi.png')
# gingham duvet
n=400;a=np.zeros((n,n,3),'f4')+np.array(hx('#fffaf0'),'f4')
for ax in(0,1):k=(np.arange(n)%200<100)*.42;m=(k[:,None] if ax else k[None,:]);a=a*(1-m[...,None])+np.array(hx('#ff6f61'),'f4')*m[...,None]
Image.fromarray(a.astype('u1')).save('duvet.png')
# lilac wallpaper with little suns
n=600;im=Image.new('RGB',(n,n),hx('#c3b2ee'));d=ImageDraw.Draw(im)
for x,y in((150,150),(450,450)):
    d.ellipse((x-34,y-34,x+34,y+34),fill=hx('#fff0c2'))
    for i in range(12):q=i*math.pi/6;d.line((x+46*math.cos(q),y+46*math.sin(q),x+66*math.cos(q),y+66*math.sin(q)),fill=hx('#fff0c2'),width=9)
im.save('wallp.png')

n=480;a=np.zeros((n,n,3),'f4')+np.array(hx('#ffffff'),'f4');k=(np.arange(n)%80<34);a[:,k]=np.array(hx('#5b8fe0'));Image.fromarray(a.astype('u1')).save('stripe.png')
