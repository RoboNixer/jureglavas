import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
H=lambda s,f='caveat.ttf':ImageFont.truetype(f,s)
rng=np.random.default_rng(3)
def sat(im,k=1.25,g=1.12):
    a=np.asarray(im.convert('RGB'),'f4')/255;l=a.mean(2,keepdims=True);return Image.fromarray((np.clip(l+(a-l)*k,0,1)**g*255).astype('u1'))
# wallpaper: apricot with little white clouds, 512 px = .56 m, tiles
def cloud(d,x,y,s,c):
    for dx,dy,r in((-.9,.1,.55),(-.2,-.25,.75),(.6,-.05,.62),(1.15,.2,.42)):d.ellipse((x+(dx-r)*s,y+(dy-r)*s,x+(dx+r)*s,y+(dy+r)*s),fill=c)
    d.rounded_rectangle((x-1.42*s,y+.1*s,x+1.55*s,y+.64*s),.27*s,fill=c)
W=1024;im=Image.new('RGB',(W,W),'#ff9d5c');d=ImageDraw.Draw(im)
for x,y,s in((250,260,86),(762,770,86)):
    for ox in(-W,0,W):
        for oy in(-W,0,W):cloud(d,x+ox,y+oy,s,'#fff3e2')
for x,y in((762,250),(250,760)):
    for k,(dx,dy) in enumerate(((-60,0),(0,46),(60,0))):
        X,Y=x+dx,y+dy;d.polygon([(X,Y-44),(X-19,Y),(X+19,Y)],fill='#ffd9b0');d.ellipse((X-20,Y-18,X+20,Y+22),fill='#ffd9b0')
im.save('wall.png')
# damp patch on the ceiling (alpha)
n=700;y,x=np.mgrid[0:n,0:n];r=np.hypot(x-n/2,y-n/2)/(n/2);a=np.arctan2(y-n/2,x-n/2);w=1+.10*np.sin(3*a+1)+.07*np.sin(5*a)+.04*np.sin(11*a+2);q=r/w;A=np.zeros((n,n))
for R,b,k in((.88,.018,.75),(.66,.015,.55),(.42,.02,.45)):A=np.maximum(A,k*np.exp(-((q-R)/b)**2))
A=np.maximum(A,.42*np.clip((.88-q)*6,0,1));A*=q<.95;Image.fromarray(np.dstack([np.full((n,n),c,'u1') for c in(150,92,40)]+[(A*255).astype('u1')])).filter(ImageFilter.GaussianBlur(1.5)).save('stain.png')
# weather forecast on the telly
im=Image.new('RGB',(960,720),'#1c8fe0');d=ImageDraw.Draw(im);d.rectangle((0,0,960,120),fill='#0b4fae');f=ImageFont.truetype('patrick-hand.ttf',84);d.text((480,58),'TODAY: DRY!',font=ImageFont.truetype('permanent-marker.ttf',92),fill='#fff',anchor='mm')
R=random.Random(2);pts=[(480+300*math.cos(t)*(1+.18*math.sin(3*t))+0,420+230*math.sin(t)*(1+.12*math.sin(5*t+1))) for t in np.linspace(0,6.28,70)];d.polygon(pts,fill='#4fbf52')
def sun(x,y,r):
    for k in range(12):a=k*math.pi/6;d.line((x+math.cos(a)*r*1.25,y+math.sin(a)*r*1.25,x+math.cos(a)*r*1.75,y+math.sin(a)*r*1.75),fill='#ffd21f',width=int(r*.24))
    d.ellipse((x-r,y-r,x+r,y+r),fill='#ffd21f')
sun(330,350,62);sun(620,330,62);sun(480,520,62);f=ImageFont.truetype('patrick-hand.ttf',78);im.save('tv.png')
# Pearl's cards
def paper(w,h,c):
    a=np.ones((h,w,3),'f4')*np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4');a+=np.kron(rng.normal(size=(h//4+1,w//4+1)),np.ones((4,4)))[:h,:w,None]*2.2;return Image.fromarray(np.clip(a,0,255).astype('u1'))
def card(name,lines,c='#fff6df',ink='#5a2a9c',edge='#ff7a3d',deco=None,w=1000,h=760):
    im=paper(w,h,c);d=ImageDraw.Draw(im);d.rounded_rectangle((26,26,w-26,h-26),30,outline=edge,width=9);y=h/2-sum(s for _,s in lines)*.92/2
    for tx,s in lines:
        f=H(s);f.set_variation_by_axes([700]) if hasattr(f,'set_variation_by_axes') and 'caveat' in f.path else None;d.text((w/2+rng.uniform(-6,6),y+s*.46),tx,font=f,fill=ink,anchor='mm',stroke_width=2,stroke_fill=ink);y+=s*.92
    if deco:deco(d,w,h)
    im.save(name)
def dcup(d,w,h):d.arc((w-230,h-210,w-90,h-70),0,180,fill='#ff5a4e',width=10);d.line((w-232,h-140,w-88,h-140),fill='#ff5a4e',width=10);d.arc((w-108,h-150,w-58,h-95),-90,90,fill='#ff5a4e',width=9);d.polygon([(w-160,h-250),(w-178,h-205),(w-142,h-205)],fill='#2f8fe0');d.ellipse((w-180,h-222,w-140,h-184),fill='#2f8fe0')
card('n_jan.png',[('Bit of a drip, dear!',130),("I've popped a teacup",120),('under it.',120),('x  Pearl',130)],deco=dcup)
card('n_oct.png',[("We've got",190),('a FROG!',230),('x  Pearl',140)])
card('n_dec.png',[("It's ever so quiet now,",116),('dear. The frog keeps',122),('looking at the ceiling.',118),('x  Pearl',130)],edge='#8fb3d9')
card('n_ny.png',[('Happy New Year!',148),("There's two of",165),('them now.',165),('x  Pearl',140)],edge='#ff4e7a')
def sticky(name,t,s,c='#ffe14a'):
    im=paper(600,600,c);d=ImageDraw.Draw(im);y=300-len(t)*s*.42
    for q in t:d.text((300,y+s*.42),q,font=ImageFont.truetype('permanent-marker.ttf',s),fill='#1d2f6f',anchor='mm');y+=s*.95
    im.save(name)
sticky('s1.png',['RING','PLUMBER'],100);sticky('s2.png',['RING','PLUMBER','!!'],100,'#ffb3d1');sticky('s3.png',['PLUMBER','!!!!!'],102,'#9be8ff')
sticky('fixed.png',['FIXED!','x'],150,'#ffffff')
# mosaic floor for the bathroom: white hexagons, some blue. tiles 12 x 14 rows
s=46;w3=s*math.sqrt(3);nx,ny=12,8;TW,TH=int(round(nx*w3)),int(ny*3*s);im=Image.new('RGB',(TW,TH),'#8a9aa6');hh=Image.new('L',(TW,TH),0);d=ImageDraw.Draw(im);e=ImageDraw.Draw(hh);R=random.Random(4)
for j in range(-1,ny*2+1):
    for i in range(-1,nx+1):
        jj,ii=j%(ny*2),i%nx;c='#1f5fd0' if (jj%4==0 and ii%3==0) else R.Random(jj*50+ii).choice(['#f8fbff','#eef4fa','#ffffff']) if hasattr(R,'Random') else ['#f8fbff','#eef4fa','#ffffff'][(jj*7+ii*3)%3]
        x=(i+.5*(j%2))*w3;y=j*1.5*s;P=[(x+(s-4)*math.sin(k*math.pi/3),y+(s-4)*math.cos(k*math.pi/3)) for k in range(6)];d.polygon(P,fill=c);e.polygon(P,fill=255)
im.save('hex.png');hh.filter(ImageFilter.GaussianBlur(3)).save('hex_h.png')
# bathroom wall: mint metro tiles
im=Image.new('RGB',(800,800),'#e8f4ee');hh=Image.new('L',(800,800),0);d=ImageDraw.Draw(im);e=ImageDraw.Draw(hh)
for j in range(8):
    for i in range(-1,5):
        x=i*200+(j%2)*100;k=random.Random(j*9+(i%4)).uniform(.92,1.05);c=tuple(int(min(255,v*k)) for v in(96,205,176));B=(x+5,j*100+5,x+195,j*100+95);d.rounded_rectangle(B,8,fill=c);e.rounded_rectangle(B,8,fill=255)
im.save('metro.png');hh.filter(ImageFilter.GaussianBlur(3)).save('metro_h.png')
# striped towel for the phone
im=Image.new('RGB',(900,900),'#fff4e0');d=ImageDraw.Draw(im)
for k in range(0,900,180):d.rectangle((k,0,k+84,900),fill='#ff6f91')
im.save('towel.png')
