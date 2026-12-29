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
def note(fn,lines,bg,w=900,h=900,ink='#1d2a55',border=None):
    im=paper(w,h,bg);d=ImageDraw.Draw(im)
    if border:d.rounded_rectangle((26,26,w-26,h-26),34,outline=C(border),width=12)
    for tx,y,s,c in lines:
        f=hw(s)
        while f.getlength(tx)>w-190:s-=4;f=hw(s)
        d.text(((w-f.getlength(tx))/2,y),tx,font=f,fill=C(c or ink),stroke_width=max(2,s//70),stroke_fill=C(c or ink))
    im.save(fn)
note('sign1.png',[('NOT FOR SALE!',30,250,'#a00018'),('Waiting for',285,205,None),('Ella',430,300,None)],'#fdf3dc',1000,800,border='#a00018')
note('sign2.png',[('GONE',60,330,'#a00018'),('DANCING!',360,300,'#a00018')],'#fdf3dc',1000,800,border='#a00018')
note('sign3.png',[('Still waiting for',50,215,None),('TOM',225,360,'#a00018'),('since 2019',555,170,None)],'#fdf3dc',1000,800,border='#a00018')
note('shut.png',[("WE'RE SHUT",40,270,'#fff4dc'),('back 4 January',300,190,'#ffd36a')],'#6a1238',1000,560,border='#ffd36a')
note('gnote.png',[('Make it',60,300,None),('dance!',320,340,None),('x Gran',660,200,'#a00018')],'#fffaf0',1000,920)
note('gnote2.png',[('It danced',60,270,None),('till three!',310,270,None),('x Gran',620,200,'#a00018')],'#fffaf0',1000,880)
# repair ticket
im=paper(1000,620,'#ffe9a8',5);d=ImageDraw.Draw(im);d.text((60,40),'ELLA',font=F(120,'ExtraBold'),fill=C('#2a1a2a'));d.text((60,185),'gold dress: strap',font=hw(140),fill=C('#1d2a55'),stroke_width=2,stroke_fill=C('#1d2a55'));d.line((50,175,950,175),fill=C('#2a1a2a'),width=5);d.line((50,350,950,350),fill=C('#2a1a2a'),width=5)
l=Image.new('L',(900,240),0);e=ImageDraw.Draw(l);e.rounded_rectangle((10,10,890,230),26,outline=255,width=14);f=F(96,'Black');t='READY 30 DEC';e.text(((900-f.getlength(t))/2,28),t,font=f,fill=255);f=F(76,'Black');t='2023';e.text(((900-f.getlength(t))/2,132),t,font=f,fill=255)
g=np.asarray(Image.fromarray((rng.random((60,225))*255).astype('u1')).resize((900,240),3),'f4')/255;l=Image.fromarray((np.asarray(l)*np.clip((g-.12)/.22,.25,1)).astype('u1')).rotate(5,expand=True,resample=3);im.paste(C('#a00018'),(40,325),l);im.save('ticket.png')
# gold lettering for the glass
f=ImageFont.truetype([p for p in glob.glob('/usr/share/fonts/**/*',recursive=True) if ('Playfair' in p or 'DejaVuSerif-Bold' in p or 'LiberationSerif-Bold.' in p) and p.endswith(('ttf','otf'))][0],210)
print(f.path);W=1700;im=Image.new('RGBA',(W,330),(0,0,0,0));d=ImageDraw.Draw(im);t='DRESSMAKER';s=16;w=sum(f.getlength(c)+s for c in t)-s;x=(W-w)/2
for c in t:d.text((x,20),c,font=f,fill=(255,214,120,255));x+=f.getlength(c)+s
im.save('letter.png')
# parquet
n=1600;im=Image.new('RGB',(n,n));d=ImageDraw.Draw(im)
for i in range(16):
    for j in range(5):
        x=(j*400+(i%2)*200)-200;b=rng.uniform(.82,1.12);c=tuple(int(v*b) for v in(150,88,44));d.rectangle((x,i*100,x+398,i*100+98),fill=c)
a=np.asarray(im,'f4');gr=np.asarray(Image.fromarray(rng.random((n//3,n//60)).astype('f4').T).resize((n,n),3)) if 0 else np.asarray(Image.fromarray(rng.random((n//4,24)).astype('f4')).resize((n,n),3));a=a*(.80+.36*gr[...,None]);a[::100]*=.4;Image.fromarray(np.clip(a,0,255).astype('u1')).save('parq.png')
# wallpaper: dark green with a small gold deco fan
n=800;im=Image.new('RGB',(n,n),C('#a8702c'));d=ImageDraw.Draw(im)
for i in range(-1,6):
    for j in range(-1,5):
        x=j*200+(100 if i%2 else 0);y=i*160
        for r in(92,70,48,26):d.arc((x-r,y-r,x+r,y+r),180,360,fill=C('#dcb566'),width=5)
im.save('wallp.png')
