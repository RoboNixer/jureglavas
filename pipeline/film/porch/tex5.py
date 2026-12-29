from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math,glob
rng=np.random.default_rng(5)
def hw(s,w=700):
    f=ImageFont.truetype('caveat.ttf',s);f.set_variation_by_axes([w]);return f
IN=[p for p in glob.glob('/usr/share/fonts/**/Inter*',recursive=True)]
def F(s,w='Bold'):return ImageFont.truetype([p for p in IN if w in p and 'Italic' not in p and 'Display' not in p][0],s)
C=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def paper(w,h,c,g=7):
    n=np.asarray(Image.fromarray(rng.random((h//6,w//6)).astype('f4')).resize((w,h),3))[...,None]*g*2-g+rng.normal(size=(h,w,1))*g*.4
    return Image.fromarray(np.clip(np.array(C(c),'f4')+n,0,255).astype('u1'))
def note(fn,lines,bg,w=900,h=900,ink='#1d2a55'):
    im=paper(w,h,bg);d=ImageDraw.Draw(im);sh=np.linspace(1,.93,h)[:,None,None]
    im=Image.fromarray((np.asarray(im,'f4')*sh).astype('u1'));d=ImageDraw.Draw(im)
    for tx,y,s,c in lines:
        f=hw(s)
        while f.getlength(tx)>w-90:s-=4;f=hw(s)
        d.text(((w-f.getlength(tx))/2+rng.integers(-8,8),y),tx,font=f,fill=C(c or ink),stroke_width=2,stroke_fill=C(c or ink))
    im.save(fn)
note('stick1.png',[('Text me',60,300,None),("when you're",300,235,None),('HOME!',500,300,'#c8202c'),],'#ffd83d')
note('stick2.png',[('Got your text!',50,240,None),('Slept like',300,240,None),('a baby. x Dad',545,235,'#b3142a')],'#ff8ab6')
note('label.png',[('SUNDAY SECONDS',30,230,None)],'#f1e6c4',1500,330)
# alarm clock face
n=900;im=paper(n,n,'#fbf5e4',4);d=ImageDraw.Draw(im);c=n/2
for i in range(60):
    a=i*math.pi/30;r1=c*.90;r2=c*(.80 if i%5==0 else .86);d.line([(c+r1*math.sin(a),c-r1*math.cos(a)),(c+r2*math.sin(a),c-r2*math.cos(a))],fill=C('#1b1d22'),width=14 if i%5==0 else 5)
for i in range(1,13):
    a=i*math.pi/6;f=F(120,'ExtraBold');tx=str(i);b=d.textbbox((0,0),tx,font=f);x,y=c+c*.62*math.sin(a),c-c*.62*math.cos(a);d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),tx,font=f,fill=C('#1b1d22'))
im.save('face.png')
# crossword
im=paper(1000,1300,'#eee7d6',6);d=ImageDraw.Draw(im);d.text((60,40),'SUNDAY CROSSWORD',font=F(84,'ExtraBold'),fill=(30,30,34));g=13;s=880/g
bl={(1,1),(1,3),(1,5),(1,7),(1,9),(1,11),(3,1),(3,3),(3,5),(3,9),(3,11),(5,1),(5,3),(5,7),(5,9),(5,11),(7,1),(7,3),(7,5),(7,9),(7,11),(9,1),(9,3),(9,7),(9,9),(9,11),(11,1),(11,3),(11,5),(11,7),(11,9),(11,11),(4,6),(8,6),(6,4),(6,8)}
for i in range(g):
    for j in range(g):
        x,y=60+j*s,190+i*s;d.rectangle((x,y,x+s,y+s),fill=(24,24,28) if (i,j) in bl else (250,246,236),outline=(24,24,28),width=3)
f=hw(74)
for w_,i,j,v in(('SUNDAY',2,0,0),('ROAST',4,0,0),('HOME',0,2,0),('PORCH',0,8,0),('LIGHT',6,9,0)):
    for k,ch in enumerate(w_):
        a,b=(i+k,j) if v else (i,j+k)
        if b<g and (a,b) not in bl:d.text((60+b*s+16,190+a*s-6),ch,font=f,fill=(30,50,130))
for k in range(6):d.rectangle((60,1100+k*28,60+rng.integers(500,880),1110+k*28),fill=(150,146,138))
im.save('cross.png')
