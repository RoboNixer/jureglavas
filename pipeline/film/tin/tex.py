_s=open('/home/claude/jureglavas/pipeline/film/pumpkin/tex.py').read()
exec(_s[:_s.index('# --- pumpkin skin')])
i=_s.index('def sky(');exec(_s[i:_s.index("sky('sky_aug.png'")])
HA=lambda s:ImageFont.truetype('homemade-apple.ttf',s)
# --- soil: (x -2.4..2.4, z 0..-4.6): dark topsoil, warm brown, ochre clay, stones and flecks
W,H=2560,2454;z=np.linspace(0,4.6,H)[:,None].repeat(W,1);x=np.linspace(-2.4,2.4,W)[None].repeat(H,0)
wv=.05*noise(W,H,14,5,1)+.025*noise(W,H,50,18,2);zz=z+wv
P=[(0,'#2e1c12'),(.16,'#3b2416'),(.30,'#5b3820'),(.95,'#7a4a28'),(1.5,'#8a5229'),(2.3,'#9a5c2c'),(3.2,'#7c4524'),(4.6,'#5a311c')]
a=np.stack([np.interp(zz,[p for p,_ in P],[hx(c)[i] for _,c in P]) for i in range(3)],-1).astype('f4')
n1=noise(W,H,500,480,3);n2=noise(W,H,120,110,4);n3=noise(W,H,30,60,5);a*=(1+.10*n1+.10*n2+.05*n3)[...,None]
band=np.exp(-((zz-1.95-.06*n3)/.05)**2);a=mix(a,C('#c08a4c'),band*.55);band=np.exp(-((zz-2.75-.05*n3)/.035)**2);a=mix(a,C('#4a2a18'),band*.6)
g=noise(W,H,900,880,8);a=mix(a,C('#d9b98c'),np.clip(g-2.0,0,1)*.8);a=mix(a,C('#1c100a'),np.clip(-g-1.9,0,1)*.8)
save(a,'soil.png');h=.5+.12*n1+.10*n2+.09*noise(W,H,900,880,9)+.18*np.clip(noise(W,H,220,210,10)-1.2,0,1.5);save(h*190,'soil_h.png')
# --- tin lids (1360 x 960 = 34 x 24 cm)
def tartan(w,h,base,cs,s=170):
    a=np.zeros((h,w,3),'f4')+C(base);X=np.arange(w)%s/s;Y=np.arange(h)%s/s
    for c,p,q,k in cs:
        mx=((X>p)&(X<p+q))[None,:].astype('f4');my=((Y>p)&(Y<p+q))[:,None].astype('f4');a=mix(a,C(c),(mx+my)/2*k*np.ones((h,w)))
    tw=((np.add.outer(np.arange(h),np.arange(w))//3)%2)*.06+.97;return a*tw[...,None]
def lid(n,base,cs,panel,ink,l1,tape,rust,seed):
    w,h=1360,960;im=Image.fromarray(np.clip(tartan(w,h,base,cs),0,255).astype('u1'));d=ImageDraw.Draw(im)
    d.rounded_rectangle((26,26,w-26,h-26),70,outline=hx('#e2b34a'),width=16);d.rounded_rectangle((56,56,w-56,h-56),52,outline=hx('#e2b34a'),width=5)
    d.ellipse((190,120,w-190,h-330),fill=hx(panel),outline=hx('#e2b34a'),width=16);d.ellipse((222,152,w-222,h-362),outline=hx(ink),width=5)
    f=ImageFont.truetype('pf900.ttf',170);d.text((w/2,345),l1,font=f,fill=hx(ink),anchor='mm');d.text((w/2,475),'· 1 kg ·',font=ImageFont.truetype('pf700.ttf',58),fill=hx(ink),anchor='mm')
    t=paper(1010,220,'#f1e7c8',5,seed).convert('RGBA');q=ImageDraw.Draw(t);f=fit(PMK,tape,930,150);q.text((505,108),tape,font=f,fill=(25,25,40,255),anchor='mm')
    edge=np.random.default_rng(seed).integers(0,10,220);m=np.full((220,1010),238,'u1')
    for y in range(220):m[y,:edge[y]]=0;m[y,1010-edge[-y]:]=0
    t.putalpha(Image.fromarray(m));t=t.rotate(3 if seed%2 else -3,expand=True,resample=3);im.paste(t,((w-t.width)//2,650),t)
    a=np.asarray(im,'f4')
    if rust:
        yy,xx=np.mgrid[0:h,0:w];e=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy))/90;k=np.clip(.55*noise(w,h,60,42,seed)+.45*noise(w,h,220,150,seed+1)+1.25-e*1.25-.35,0,1);a=mix(a,C('#7a3412')*(1+.18*noise(w,h,400,300,seed+2))[...,None],k*.95);a=mix(a,C('#5b3a22'),np.clip(noise(w,h,90,60,seed+4)-1.3,0,1)*.7)
    save(a,n)
R1=[('#0f2f5c',.10,.34,.85),('#0b6a3c',.55,.22,.85),('#ffe08a',.27,.03,1),('#ffffff',.65,.025,1)]
lid('lid_old.png','#d3121a',R1,'#fff3d6','#8f0f14','Biscuits','OPEN IN 2026!',0,3);lid('lid_rust.png','#c21820',R1,'#f3e3c0','#7c1014','Biscuits','OPEN IN 2026!',1,3)
R2=[('#ffd23e',.10,.10,.9),('#ffffff',.30,.05,1),('#0a5cc4',.55,.28,.8),('#ff6f61',.46,.03,1)]
lid('lid_new.png','#19a7e0',R2,'#fffbe9','#0a4a9c','Biscuits','OPEN IN 2027',0,4)
save(tartan(1360,400,'#c21820',R1),'side_r.png');save(tartan(1360,400,'#19a7e0',R2),'side_b.png')
# --- the map (felt tip on squared paper, folded once)
rg_=random.Random(5)
def wob(d,pts,c,w,j=2.2):
    q=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(2,int(math.hypot(x1-x0,y1-y0)/14))
        for i in range(n):q.append((x0+(x1-x0)*i/n+rg_.gauss(0,j),y0+(y1-y0)*i/n+rg_.gauss(0,j)))
    q.append(pts[-1]);q=[tuple(np.mean(q[max(0,i-1):i+2],0)) for i in range(len(q))];d.line(q,fill=c,width=w,joint='curve')
    for p in(q[0],q[-1]):d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=c)
mw,mh=1100,1400;im=paper(mw,mh,'#fbf6e6',4,7);d=ImageDraw.Draw(im)
for q in range(0,mw,50):d.line((q,0,q,mh),fill=(190,212,232),width=2)
for q in range(0,mh,50):d.line((0,q,mw,q),fill=(190,212,232),width=2)
bk,rd_,gn,bl,br=(28,32,52),(222,20,28),(28,140,60),(20,86,200),(140,80,36)
d.text((mw/2,120),'WHERE THE TIN IS',font=fit(PMK,'WHERE THE TIN IS',930,130),fill=bk,anchor='mm');wob(d,[(120,200),(980,192)],bk,9)
wob(d,[(90,1130),(90,300),(1010,290),(1015,1130),(90,1130)],gn,12,3)
wob(d,[(160,560),(160,400),(300,320),(440,400),(440,560),(160,560)],bl,13);wob(d,[(270,560),(270,470),(330,470),(330,560)],bl,11);d.text((300,610),'us',font=PMK(70),fill=bl,anchor='mm')
for q in range(60):a_=rg_.uniform(0,6.28);r_=rg_.uniform(40,150);X_,Y_=760+r_*math.cos(a_)*1.15,500+r_*math.sin(a_)*.85;wob(d,[(X_-22,Y_),(X_,Y_-18),(X_+20,Y_+4)],gn,10,3)
wob(d,[(735,600),(728,760),(700,800)],br,20);wob(d,[(785,600),(792,760),(822,800)],br,20)
for X_,Y_ in((690,470),(800,430),(850,540),(740,540)):d.ellipse((X_-22,Y_-22,X_+22,Y_+22),fill=rd_)
for k in range(8):u=k/8;X_=310+(700-310)*u;Y_=680+260*math.sin(u*1.5);wob(d,[(X_,Y_),(X_+30,Y_+16)],bk,11,1)
wob(d,[(690,870),(850,1010)],rd_,34,3);wob(d,[(850,865),(695,1015)],rd_,34,3);d.text((400,1050),'THE TIN!',font=PMK(100),fill=rd_,anchor='mm')
d.text((mw/2,1265),"So we don't forget! x Tom",font=fit(PMK,"So we don't forget! x Tom",960,110),fill=bk,anchor='mm')
a=np.asarray(im,'f4');yy=np.arange(mh)[:,None];f_=np.exp(-((yy-mh/2)/7)**2)*.22+np.where(yy<mh/2,0,.045)*np.ones((mh,1));a=a*(1-f_[...,None]*1.0);save(a,'map.png')
# --- Tom's letter
lw,lh=1100,1400;im=paper(lw,lh,'#fffaf0',4,9);d=ImageDraw.Draw(im)
for q in range(330,lh,150):d.line((60,q,lw-60,q),fill=(170,200,228),width=3)
ik=(18,42,120)
for t_,y_,s_,x_ in(('Dear us,',250,120,110),('sorry about',545,146,110),('the lawn.',755,146,110),('x Tom',1080,130,560)):d.text((x_,y_),t_,font=fit(HA,t_,900,s_),fill=ik,anchor='lm',stroke_width=2,stroke_fill=ik)
im.save('letter.png')
def env(n,t1,t2,c):
    im=paper(1000,660,c,4,3);d=ImageDraw.Draw(im);d.line((0,0,500,330,1000,0),fill=(214,200,170),width=5);d.text((500,300),t1,font=fit(HA,t1,860,130),fill=ik,anchor='mm',stroke_width=2,stroke_fill=ik);d.text((500,480),t2,font=fit(HA,t2,800,92),fill=ik,anchor='mm',stroke_width=1,stroke_fill=ik);im.save(n)
env('env1.png','To me','in ten years','#fff6df');env('env2.png','To Tom','from Tom','#ffe3df')
# --- Gerald
s=np.zeros((900,700,3),'f4')+C('#a8a7a0');s*=(1+.07*noise(700,900,160,200,3)+.05*noise(700,900,30,40,4)+.05*noise(700,900,500,640,5))[...,None];im=Image.fromarray(np.clip(s,0,255).astype('u1'));d=ImageDraw.Draw(im)
for t_,y_,s_ in(('GERALD',340,150),('2011 - 2014',480,82),('A good hamster',610,84)):
    f=fit(lambda q:ImageFont.truetype('pf900.ttf',q),t_,580,s_);d.text((352,y_+4),t_,font=f,fill=(236,236,230),anchor='mm');d.text((350,y_),t_,font=f,fill=(52,52,50),anchor='mm')
im.save('stone.png')
im=paper(1200,520,'#e88a5a',5,4);d=ImageDraw.Draw(im);d.rounded_rectangle((250,110,950,410),20,fill=(255,248,232));d.text((600,262),'GERALD',font=fit(PMK,'GERALD',620,190),fill=(30,30,46),anchor='mm');im.save('shoebox.png')
# --- skies, quilt, wallpaper
sky('sky_jan.png',[(0,'#5fa8e6'),(.5,'#a8d4f6'),(.8,'#ffe3cf'),(1,'#ffd2b8')],.7,seed=31);sky('sky_oct.png',[(0,'#3f8fe0'),(.5,'#8cc6f4'),(.8,'#ffe0b0'),(1,'#ffd9a0')],.45,seed=41,cc='#fff3df');sky('sky_mar.png',[(0,'#8fb4d2'),(.6,'#c9dcea'),(1,'#eef1ee')],.1,seed=51,cc='#f2f4f6');sky('sky_dawn.png',[(0,'#3f7fd8'),(.45,'#8cbcf4'),(.70,'#ffc3b4'),(1,'#ffd58c')],.85,seed=61,cc='#ffd9d0')
g_=np.zeros((1600,1600,3),'f4')+C('#fff7ee');s_=200
q=(np.arange(1600)%s_<s_/2).astype('f4');k=(q[None]+q[:,None])/2;g_=mix(g_,C('#f0527a'),k*.95);g_*=(1+.04*noise(1600,1600,800,800,3))[...,None];save(g_,'gingham.png')
im=paper(900,560,'#f6efe0',4,2);im.save('pap.png')

im=Image.open('lid_rust.png').convert('RGB');a=np.asarray(im,'f4');b=np.asarray(Image.open('lid_old.png').convert('RGB'),'f4');a=a*.35+b*.65;l=a.mean(2,keepdims=True);save((l+(a-l)*1.35)*.98,'lid_sec.png')
