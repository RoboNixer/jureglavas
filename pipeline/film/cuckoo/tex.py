exec(open('/home/claude/jureglavas/pipeline/film/sleeve/tex.py').read().split('# --- stripes: 11.5')[0])
PF=lambda s,b=9:ImageFont.truetype('pf900.ttf' if b==9 else 'pf700.ttf',s)
# scarf stripes (tall picture, colour changes along the length)
def stripes(name,cols,n=64):
    a=np.zeros((n*8,8,3),'u1')
    for i in range(n):a[i*8:(i+1)*8]=hx(cols[i%len(cols)])
    Image.fromarray(a).save(name)
stripes('st_scarf.png',['#ffb300','#ffb300','#1a49c8','#1a49c8']);stripes('st_hat.png',['#1a49c8','#1a49c8','#1a49c8','#ffb300'],16);stripes('st_sock.png',['#e0182c','#e0182c','#fff4e0','#e0182c','#e0182c','#fff4e0'],24)
# wallpaper: pistachio with folk sprigs, one tile = .30 x .30 m, half drop
T=1500;im=Image.new('RGB',(T,T),hx('#a9d18e'));d=ImageDraw.Draw(im)
def leaf(x,y,a,l,w,c):
    P=[];n=22
    for k in range(n+1):u=k/n;P.append((u,w*math.sin(math.pi*u)**.8))
    pts=[(u*l,s*q*l) for s,Q in((1,P),(-1,P[::-1])) for u,q in Q];ca,sa=math.cos(a),math.sin(a);d.polygon([((x+p*ca-q*sa),(y+p*sa+q*ca)) for p,q in pts],fill=hx(c))
def sprig(x,y,f):
    pts=[(x+f*26*math.sin(k/20*2.6),y-k/20*430) for k in range(21)];d.line([p for p in pts],fill=hx('#3f7f4a'),width=11,joint='curve')
    for k in(3,6,9,12,15):
        px,py=pts[k];l=128-3*k
        for s in(-1,1):leaf(px,py,-math.pi/2+s*1.05,l,.24,'#4f9455' if (k+s)%2 else '#6fae5c')
    fx,fy=pts[20]
    for k in range(8):a=k*math.pi/4;leaf(fx+14*math.cos(a),fy+14*math.sin(a),a,82,.34,'#f4694c')
    d.ellipse((fx-30,fy-30,fx+30,fy+30),fill=hx('#ffd35a'))
    for s,yy_ in((-1,150),(1,215)):
        bx,by=x+s*150,y-yy_
        for k in range(5):a=k*2*math.pi/5+.3;leaf(bx+8*math.cos(a),by+8*math.sin(a),a,40,.42,'#fff3da')
        d.ellipse((bx-13,by-13,bx+13,by+13),fill=hx('#ffb93c'))
for ox in(-T,0,T):
    for oy in(-T,0,T):sprig(375+ox,960+oy,1);sprig(1125+ox,960+750+oy,-1)
im=im.filter(ImageFilter.GaussianBlur(1.6));a=np.asarray(im,'f4')+np.random.default_rng(1).normal(size=(T,T,1))*3;Image.fromarray(np.clip(a,0,255).astype('u1')).save('wall.png')
# dial: cream roman numerals + minute ring on transparent
D=1200;im=Image.new('RGBA',(D,D));d=ImageDraw.Draw(im);c=hx('#fff0d0')
for k,s in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
    l=Image.new('RGBA',(300,300));ImageDraw.Draw(l).text((150,150),s,font=PF(136 if len(s)<4 else 112),fill=(*c,255),anchor='mm');a=k*math.pi/6;l=l.rotate(-k*30,resample=3);im.alpha_composite(l,(int(D/2+430*math.sin(a)-150),int(D/2-430*math.cos(a)-150)))
for k in range(60):
    a=k*math.pi/30;r1,r0=560,(530 if k%5 else 516);d.line((D/2+r0*math.sin(a),D/2-r0*math.cos(a),D/2+r1*math.sin(a),D/2-r1*math.cos(a)),fill=(*c,255),width=6 if k%5 else 14)
im.save('dial.png')
# day block pages
for n_,c,s in(('sun','#d81f2e','SUNDAY'),('mon','#17325e','MONDAY')):
    im=paper(1100,1000,'#fffaf0',3,3);d=ImageDraw.Draw(im);d.rectangle((0,0,1100,250),fill=hx(c))
    for x in(280,820):d.ellipse((x-34,60,x+34,128),fill=hx('#2a2320'))
    f=fit(PF,s,960,300);d.text((550,600),s,font=f,fill=hx(c),anchor='mm');d.line((190,790,910,790),fill=hx(c),width=8);im.save(f'cal_{n_}.png')
# table runner: cream linen with red and blue cross stitch
im=paper(2400,900,'#fff6e2',6,4);d=ImageDraw.Draw(im)
def xs(x,y,c,s=15):d.line((x,y,x+s,y+s),fill=hx(c),width=5);d.line((x+s,y,x,y+s),fill=hx(c),width=5)
H_=["....x....","...xxx...","..xxxxx..",".xxx.xxx.","xxx...xxx",".xxx.xxx.","..xxxxx..","...xxx...","....x...."]
for i in range(12):
    for r,row in enumerate(H_):
        for q,ch in enumerate(row):
            if ch=='x':
                for y0 in(640,):xs(20+i*200+q*18,y0+r*18,'#d8263a' if i%2 else '#2456c4')
for x in range(0,2400,18):
    for y in(590,835):xs(x,y,'#d8263a')
im.save('runner.png')
im=Image.new('RGBA',(700,292));d=ImageDraw.Draw(im);d.text((350,146),'BIRD',font=AB(230),fill=(255,244,224,255),anchor='mm')
m=(np.indices((292,700)).sum(0)//7%2)*40;a=np.asarray(im).copy();a[...,:3]=np.clip(a[...,:3].astype(int)-m[...,None],0,255);Image.fromarray(a).save('st_name.png')

# painted folk flourishes for the clock case
def heart(d,x,y,s,c):d.polygon([(x+s*16*math.sin(a)**3/16,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in np.linspace(0,2*math.pi,60)],fill=hx(c))
def flo(x,y,s,c):
    for k in range(6):a=k*math.pi/3;leaf(x+6*s*math.cos(a),y+6*s*math.sin(a),a,40*s,.42,c)
    d.ellipse((x-13*s,y-13*s,x+13*s,y+13*s),fill=hx('#ffd35a'))
im=Image.new('RGBA',(1488,1200));d=ImageDraw.Draw(im)
for sx in(0,1):
    for sy in(0,1):
        X=lambda x:x if not sx else 1488-x
        Y=lambda y:y if not sy else 1200-y
        for k in range(7):x0,y0=70+k*52,70+4*math.sin(k);leaf(X(x0+20),Y(y0+14),(.6 if not sx else math.pi-.6)*(1 if not sy else -1),58,.30,'#8fc06a' if k%2 else '#d8efb0')
        for k in range(5):leaf(X(76),Y(150+k*56),(1.0 if not sx else math.pi-1.0)*(1 if not sy else -1),58,.30,'#8fc06a' if k%2 else '#d8efb0')
        flo(X(120),Y(120),1.9,'#ff6a4a');flo(X(300),Y(150),1.1,'#fff0d2');flo(X(140),Y(300),1.1,'#fff0d2');heart(d,X(215),Y(225),38,'#ff4a3a')
im.save('folk.png')
im=Image.new('RGBA',(1600,600));d=ImageDraw.Draw(im)
for s in(-1,1):
    for k in range(5):leaf(800+s*(300+k*64),480-8*k,(-.7 if s>0 else math.pi+.7),66-6*k,.3,'#8fc06a' if k%2 else '#d8efb0');leaf(800+s*(300+k*64),480-8*k,(.7 if s>0 else math.pi-.7),66-6*k,.3,'#d8efb0' if k%2 else '#8fc06a')
    flo(800+s*285,400,1.7,'#ff6a4a');flo(800+s*285,270,1.0,'#fff0d2');heart(d,800+s*420,380,30,'#ffd35a')
im.save('folk2.png')
