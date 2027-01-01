# tortoise shell, labels, notes, thermometer, food packs, tiles
import numpy as np,cv2,math,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));A3=lambda c:np.array(hx(c),'f4')/255
FT=lambda p,s:ImageFont.truetype(p,s)
def noise(n,k,seed):return cv2.resize(np.random.default_rng(seed).normal(size=(k,k)).astype('f4'),(n,n),interpolation=cv2.INTER_CUBIC)
def paper(w,h,c,g=4,seed=1):
    r=np.random.default_rng(seed);n=r.normal(size=(h,w))*g+cv2.resize(r.normal(size=(h//40+2,w//40+2)).astype('f4'),(w,h),interpolation=2)*g*.8;return Image.fromarray(np.clip(np.array(hx(c))+n[...,None],0,255).astype('u1'))
# ------- shell: polar map. centre = top of the dome, edge = rim, y up = tail
n=2048;yy,xx=np.mgrid[0:n,0:n].astype('f4');X=(xx+.5)/n*2-1;Y=1-(yy+.5)/n*2;wx=X+.006*noise(n,30,1);wy=Y+.006*noise(n,30,2);v=np.hypot(wx,wy);a=np.arctan2(wy,wx)
C=[(0,-.69,.9),(0,-.37,1),(0,-.02,1),(0,.34,1),(0,.68,.9)]+[(s*x,y,1) for s in(-1,1) for x,y in((.46,-.55),(.60,-.20),(.60,.18),(.46,.54))]
D=np.stack([np.hypot((wx-cx)*(1.0 if cx else .92),(wy-cy)*1.12)/w for cx,cy,w in C]);o=np.argsort(D,0);d1=np.take_along_axis(D,o[:1],0)[0];d2=np.take_along_axis(D,o[1:2],0)[0];idx=o[0]
VM=.845;e1=np.minimum((d2-d1)/2,(VM-v)*1.0);q=np.clip(e1/.155,0,1)   # q 0 = seam, 1 = middle of the scute
k=(a/(2*np.pi)*24)%1;e2=np.minimum(np.minimum(k,1-k)*2*np.pi/24*v,np.minimum(v-VM,1.02-v));qm=np.clip(e2/.060,0,1)
inn=v<VM;Q=np.where(inn,q,qm);E_=np.where(inn,e1,e2);rag=Q+.10*noise(n,60,3)*.5+.05*noise(n,160,4)
rings=.5+.5*np.sin(Q*2*np.pi*7+.8*noise(n,40,5))
yel=A3('#e9b84c');ol=A3('#c98a2c');dk=A3('#2c1a0c')
sm=lambda x,a_,b_:(lambda u:u*u*(3-2*u))(np.clip((x-a_)/(b_-a_),0,1))
im=ol+(yel-ol)*sm(rag,.15,.75)[...,None]
band=1-sm(rag,.16,.34);core=sm(rag,.86,1.0)*inn   # dark edge, dark heart
ray=np.clip(noise(n,46,8)*.9-.35,0,1)*.75*sm(Q,.1,.4)
m=np.clip(band+core*.8+ray,0,1)[...,None];im=im*(1-m)+dk*m;im*=(.80+.24*rings)[...,None]*(1+.06*noise(n,9,9))[...,None];seam=sm(E_,0,.011)[...,None];im=im*(.30+.70*seam)
Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save('shell.png')
h=.62*np.clip(Q,0,1)**.55+.05*rings*(Q<.97)+.33*sm(E_,0,.014)+.015*noise(n,300,7);Image.fromarray((np.clip(h,0,1)*255).astype('u1')).save('shell_h.png');np.save('shell_h.npy',cv2.GaussianBlur((.62*np.clip(Q,0,1)**.55+.38*sm(E_,0,.03)).astype('f4'),(0,0),5)[::4,::4])
# ------- Gran's writing on the box front (w .25 x h .082), and her note
def txt(d,xy,s,f,c,an='mm',sw=0):d.text(xy,s,font=f,fill=hx(c),anchor=an,stroke_width=sw,stroke_fill=hx(c))
W,H=1600,525;im=paper(W,H,'#d9a566',7);r=np.random.default_rng(3);a=np.asarray(im,'f4');a*=(1+.03*np.sin(np.arange(W)*2*np.pi/22))[None,:,None];im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im)
txt(d,(560,215),'CLIVE',FT('permanent-marker.ttf',330),'#2a1408');txt(d,(560,435),'(not food!)',FT('permanent-marker.ttf',125),'#c2182b');im.save('box.png')
W=900;im=paper(W,W,'#ff8fbf',4);d=ImageDraw.Draw(im)
txt(d,(450,160),'Wake him up',FT('permanent-marker.ttf',128),'#2b1030');txt(d,(450,440),'1 MARCH!',FT('permanent-marker.ttf',160),'#2b1030');d.line([(95,565),(430,552),(810,570)],fill=hx('#c2182b'),width=17);txt(d,(480,730),'love, Gran x',FT('homemade-apple.ttf',104),'#2b1030');im.save('note.png')
# ------- thermometer dial
n=900;im=Image.new('RGB',(n,n),hx('#fbf8ee'));d=ImageDraw.Draw(im);R=n/2
d.pieslice((70,70,n-70,n-70),180+30,180+75,fill=hx('#58c0f0'));d.pieslice((70,70,n-70,n-70),180+75,180+180,fill=hx('#ffd0c0'));d.ellipse((170,170,n-170,n-170),fill=hx('#fbf8ee'))
for k in range(0,31):
    t=math.radians(180+k*6);c,s=math.cos(t),math.sin(t);L=70 if k%5==0 else 36;d.line((R+c*(R-75),R+s*(R-75),R+c*(R-75-L),R+s*(R-75-L)),fill=hx('#20242c'),width=9 if k%5==0 else 5)
    if k%5==0:txt(d,(R+c*(R-205),R+s*(R-205)),str(k-5),FT('fredoka.ttf',80),'#20242c')
txt(d,(R,R+150),'°C',FT('fredoka.ttf',120),'#20242c');txt(d,(R,R+265),'PERFECT',FT('fredoka.ttf',74),'#1a86c8');im.save('dial.png')   # -5 .. 25, needle at 5 = 180+60 deg
# ------- tins and packs (wrap round: u 0..1)
def wrap(name,c,c2,t1,t2,ct,pic=None):
    W,H=1800,760;im=paper(W,H,c,3);d=ImageDraw.Draw(im);d.rectangle((0,0,W,70),fill=hx(c2));d.rectangle((0,H-70,W,H),fill=hx(c2))
    for cx in(450,1350):
        d.ellipse((cx-330,130,cx+330,H-130),fill=hx(c2));txt(d,(cx,330),t1,FT('abril.ttf',170),ct);txt(d,(cx,490),t2,FT('fredoka.ttf',70),ct)
    im.save(name)
wrap('beans.png','#18a0a8','#ff7a1a','Beans','in a lot of sauce','#fff6e0');wrap('soup.png','#e4243c','#fff2da','Soup','tomato, mostly','#b01428');wrap('peas.png','#2f9e44','#ffe14a','Peas','small ones','#1b5e2a')
W,H=700,1000;im=paper(W,H,'#f4fbff',2);d=ImageDraw.Draw(im);d.rectangle((0,640,W,H),fill=hx('#1f6fe0'));d.ellipse((-120,540,360,800),fill=hx('#1f6fe0'));d.ellipse((300,560,860,800),fill=hx('#1f6fe0'));txt(d,(350,290),'Milk',FT('abril.ttf',270),'#1f4fb8');txt(d,(350,820),'from cows',FT('fredoka.ttf',110),'#ffffff');im.save('milk.png')
W,H=900,300;im=paper(W,H,'#ffe48a',3);d=ImageDraw.Draw(im);d.rectangle((0,0,W,44),fill=hx('#c81e3a'));d.rectangle((0,H-44,W,H),fill=hx('#c81e3a'));txt(d,(450,150),'BUTTER',FT('abril.ttf',170),'#c81e3a');im.save('butter.png')
W,H=900,500;im=paper(W,H,'#ffb02e',3);d=ImageDraw.Draw(im);d.ellipse((120,60,780,440),fill=hx('#fff6e0'));txt(d,(450,210),'Cheese',FT('abril.ttf',170),'#d1481c');txt(d,(450,345),'mild opinions',FT('fredoka.ttf',66),'#d1481c');im.save('cheese.png')
# ------- jam lids gingham, kitchen tiles, tea towel
def ging(name,c,c2,n=640,k=8):
    g=np.zeros((n,n),'f4');s=n//k;q=((np.arange(n)//(s//2))%2).astype('f4');g=(q[None]+q[:,None])/2;t=A3(c)*(1-g[...,None])+A3(c2)*g[...,None];t=t+np.random.default_rng(1).normal(size=(n,n,1))*.02+((np.add.outer(np.arange(n),np.arange(n))//3)%2)[...,None]*.02;Image.fromarray((np.clip(t,0,1)*255).astype('u1')).save(name)
ging('ging.png','#fff6e8','#e2203c');ging('towel.png','#fffaf0','#1f9fb0')
n=1024;im=np.zeros((n,n,3),'f4');h=np.zeros((n,n),'f4');r=np.random.default_rng(2);s=n//4
for i in range(4):
    for j in range(4):
        c=A3('#ffd45a')*(1+r.normal()*.035);Yq,Xq=np.mgrid[0:s,0:s]/s;e=np.minimum(np.minimum(Xq,1-Xq),np.minimum(Yq,1-Yq));k=np.clip((e-.018)/.03,0,1)[...,None];im[i*s:i*s+s,j*s:j*s+s]=A3('#fffaf0')*(1-k)+c*k;h[i*s:i*s+s,j*s:j*s+s]=k[...,0]*(1+.02*noise(s,6,i*4+j))
Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save('tiles.png');Image.fromarray((np.clip(h*.9,0,1)*255).astype('u1')).save('tiles_h.png')
# ------- fridge door: a child's drawing and a calendar leaf
W,H=700,860;im=paper(W,H,'#fffdf4',3);d=ImageDraw.Draw(im);d.rectangle((0,0,W,190),fill=hx('#e2203c'));txt(d,(350,95),'JANUARY',FT('fredoka.ttf',120),'#ffffff')
for k in range(31):
    c=(k+4)%7;rw=(k+4)//7;x=85+c*88;y=270+rw*102;txt(d,(x,y),str(k+1),FT('fredoka.ttf',52),'#c0182c' if c==6 else '#333a48')
im.save('cal.png')
W,H=800,620;im=paper(W,H,'#fffdf6',3);d=ImageDraw.Draw(im);d.chord((170,170,620,640),180,360,fill=hx('#4caf50'),outline=hx('#1f6b2a'),width=10)
for x,y in((300,300),(400,250),(500,310),(360,370),(460,370)):d.ellipse((x-34,y-28,x+34,y+28),outline=hx('#1f6b2a'),width=9)
d.ellipse((590,300,720,420),fill=hx('#a5d65a'),outline=hx('#1f6b2a'),width=9);d.ellipse((665,335,682,352),fill=(20,20,20));d.arc((650,350,705,395),20,160,fill=(20,20,20),width=7)
for x in(230,520):d.rounded_rectangle((x,400,x+70,500),20,fill=hx('#a5d65a'),outline=hx('#1f6b2a'),width=9)
txt(d,(400,565),'CLIVE',FT('permanent-marker.ttf',100),'#e2203c');im.save('draw.png')
# ------- saturate for AgX
for p in('box','note','beans','soup','peas','milk','butter','cheese','ging','towel','tiles','cal','draw','dial','shell'):
    x=np.asarray(Image.open(p+'.png').convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);Image.fromarray((np.clip(l+(x-l)*1.3,0,1)*255).astype('u1')).save('x_'+p+'.png')
S=Image.new('RGB',(1600,800))
for i,p in enumerate(('shell','box','note','dial','beans','milk','butter','cheese')):S.paste(Image.open(p+'.png').convert('RGB').resize((400,400)),(i%4*400,i//4*400))
S.save('tsheet.jpg')
