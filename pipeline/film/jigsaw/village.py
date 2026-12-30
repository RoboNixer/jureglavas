# Dad's jigsaw: a snowy village on New Year's Eve, 13 x 18 pieces of 160 px. village.jpg (painted, asleep), lights.npz (what lights up and where)
import numpy as np,math,random,cv2
from PIL import Image,ImageDraw,ImageFilter
exec(open('paint.py').read().split('def dover()')[0])
W,H=2080,2880;CX,CY=1040,1200
im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);R=random.Random(4)
def gr(y0,y1,c0,c1):
    for y in range(y0,y1):u=(y-y0)/(y1-y0);d.line((0,y,W,y),fill=tuple(int(a+(b-a)*u) for a,b in zip(hx(c0),hx(c1))))
gr(0,520,'#14256e','#2f4fae');gr(520,1000,'#2f4fae','#8f7fd0');gr(1000,1420,'#8f7fd0','#ffb59a');gr(1420,H,'#ffb59a','#ffffff')
WIN=[];LAMP=[]      # (x0,y0,x1,y1) windows, (x,y,r,colour) lamps and tree lights
for _ in range(150):x,y=R.randrange(W),R.randrange(900);s=R.choice((3,4,5,8));d.ellipse((x-s,y-s,x+s,y+s),fill='#fff6d8')
d.ellipse((330,250,560,480),fill='#fff3cf');d.ellipse((395,225,600,440),fill='#2a469f')
def hill(y,a,p,c,k=260):d.polygon([(x,y+a*math.sin(x/k+p)+a*.4*math.sin(x/90+p*2)) for x in range(0,W+20,20)]+[(W,H),(0,H)],fill=c)
def fir(x,y,s,c='#1f5a50',sn='#eaf4ff'):
    d.rectangle((x-s*.05,y-s*.1,x+s*.05,y+s*.06),fill='#4a2f22')
    for k in range(4):
        w=s*(.36-.075*k);b=y-s*(.05+.22*k);t=b-s*.36;d.polygon([(x-w,b),(x+w,b),(x,t)],fill=c);d.polygon([(x,t),(x-w*.62,b-s*.10),(x-w*.30,b-s*.13),(x-w*.12,b-s*.05),(x+w*.10,b-s*.14)],fill=sn)
hill(1240,70,.4,'#a9b4ea');
for i in range(26):fir(R.randrange(W),1290+R.randrange(-30,40),R.randrange(90,150),'#4a6aa6','#dfe8ff')
hill(1400,60,2.1,'#cfd9fb',330)
for i in range(16):x=R.choice((R.randrange(0,650),R.randrange(1450,W)));fir(x,1470+R.randrange(-20,40),R.randrange(150,230),'#2c5f7c')
hill(1560,40,4.0,'#eef3ff',300)
def snowroof(x0,x1,y,h,c='#ffffff',ov=26):
    d.polygon([(x0-ov,y),(x1+ov,y),((x0+x1)/2+(x1-x0)*.18,y-h),((x0+x1)/2-(x1-x0)*.18,y-h)],fill=c)
    for q in range(int((x1-x0+2*ov)//44)):X=x0-ov+22+q*44;l=R.randrange(10,34);d.ellipse((X-22,y-20,X+22,y+l),fill=c)
def house(x0,y1,w,h,c,rows,cols,rh,door=None,shut='#ffffff'):
    y0=y1-h;d.rectangle((x0,y0,x0+w,y1),fill=c);d.rectangle((x0+w*.86,y0,x0+w,y1),fill=tuple(int(q*.82) for q in hx(c)))
    cx=x0+w*.76;d.rectangle((cx,y0-rh-52,cx+48,y0-rh*.35),fill='#9a4a3a');d.rectangle((cx-8,y0-rh-70,cx+56,y0-rh-46),fill='#ffffff');snowroof(x0,x0+w,y0,rh)
    ww=w/(cols+.6);hh=h/(rows+.35)
    for r in range(rows):
        for q in range(cols):
            a=x0+ww*(q+.52);b=y0+hh*(r+.32);e=(a,b,a+ww*.56,b+hh*.60)
            if door==q and r==rows-1:
                e=(a,b,a+ww*.60,y1);d.rectangle(e,fill='#7a2230');d.ellipse((a+ww*.13,b+16,a+ww*.47,b+16+ww*.34),outline='#2f8a4a',width=14);continue
            d.rectangle((e[0]-9,e[1]-9,e[2]+9,e[3]+9),fill=shut);d.rectangle(e,fill='#26335f');d.line(((e[0]+e[2])/2,e[1],(e[0]+e[2])/2,e[3]),fill=shut,width=7);d.line((e[0],(e[1]+e[3])/2,e[2],(e[1]+e[3])/2),fill=shut,width=7);d.ellipse((e[0]-16,e[3]-4,e[2]+16,e[3]+24),fill='#ffffff');WIN.append(e)
house(40,1880,300,360,'#f3b93c',3,3,170);house(1730,1890,310,380,'#e8604c',3,3,170)
house(330,1930,330,450,'#e4574f',3,3,190,1);house(1400,1935,340,440,'#46a89a',3,3,190,1)
# church: nave behind, tower in the middle, the clock at (CX,CY)
d.rectangle((1040,1500,1420,1950),fill='#e9ddc8');d.rectangle((1360,1500,1420,1950),fill='#cbbca6');snowroof(1040,1420,1500,150)
for q in range(3):
    x=1175+q*80;e=(x,1630,x+46,1810);d.rounded_rectangle((e[0]-10,e[1]-10,e[2]+10,e[3]+10),30,fill='#ffffff');d.rounded_rectangle(e,24,fill='#26335f');WIN.append(e)
d.rectangle((885,1040,1195,1960),fill='#f7ecd6');d.rectangle((1130,1040,1195,1960),fill='#dccbb0')
for y in range(1080,1950,74):
    for s in(0,1):x=885 if s==0 else 1195;d.rectangle((x-14,y,x+14,y+38),fill='#cdbb9e')
d.polygon([(850,1040),(1230,1040),(1040,470)],fill='#c8433a');d.polygon([(1130,1040),(1230,1040),(1040,470)],fill='#9f2f2c');d.polygon([(850,1040),(935,1040),(1040,470)],fill='#ffffff')
for q in range(9):X=865+q*44;d.ellipse((X-24,1020,X+24,1040+R.randrange(22,46)),fill='#ffffff')
d.line((1040,400,1040,480),fill='#e0b040',width=14);d.polygon([(1040+(62 if q%2==0 else 26)*math.sin(q*math.pi/5),376-(62 if q%2==0 else 26)*math.cos(q*math.pi/5)) for q in range(10)],fill='#ffd24a')
d.ellipse((CX-104,CY-104,CX+104,CY+104),fill='#c79a3a');d.ellipse((CX-88,CY-88,CX+88,CY+88),fill='#fffaf0')
e=(995,1400,1085,1580);d.rounded_rectangle((e[0]-12,e[1]-12,e[2]+12,e[3]+12),52,fill='#ffffff');d.rounded_rectangle(e,44,fill='#26335f');[d.line((995,y,1085,y),fill='#8f7f68',width=8) for y in range(1450,1580,34)];WIN.append(e)
d.rounded_rectangle((955,1730,1125,1970),80,fill='#ffffff');d.rounded_rectangle((972,1748,1108,1970),66,fill='#8a4a2a');d.line((1040,1748,1040,1970),fill='#5a2c18',width=8);d.ellipse((985,1800,1035,1850),outline='#2f8a4a',width=13);d.ellipse((1045,1800,1095,1850),outline='#2f8a4a',width=13)
hill(2010,24,1.0,'#f6f9ff',340)
# big tree on the square, lamp posts, frozen pond with skaters, sledge, snowman
fir(610,2330,560,'#1e6a4c')
for k in range(44):
    v=R.random();y=2280-430*v;x=610+(R.random()*2-1)*(185*(1-v)+10);LAMP.append((x,y,15,R.choice(('#ffd23c','#ff5f6b','#7fd6ff','#ff9fe0','#ffffff'))));d.ellipse((x-11,y-11,x+11,y+11),fill=R.choice(('#c98a20','#a83a42','#5a86b0')))
def star(x,y,r,c):d.polygon([(x+(r if k%2==0 else r*.42)*math.sin(k*math.pi/5),y-(r if k%2==0 else r*.42)*math.cos(k*math.pi/5)) for k in range(10)],fill=c)
star(610,1800,48,'#e0b040');LAMP.append((610,1800,44,'#ffe27a'))
for x,y,s in((330,2190,1.0),(1290,2150,.95),(1790,2250,1.1),(880,2120,.8)):
    d.line((x,y,x,y-250*s),fill='#2a2f4a',width=int(16*s));d.polygon([(x-30*s,y-330*s),(x+30*s,y-330*s),(x+22*s,y-250*s),(x-22*s,y-250*s)],fill='#c9b27a');d.polygon([(x-40*s,y-328*s),(x+40*s,y-328*s),(x,y-366*s)],fill='#2a2f4a');d.ellipse((x-36*s,y-352*s,x+36*s,y-322*s),fill='#ffffff');LAMP.append((x,y-290*s,34*s,'#ffc65a'));d.ellipse((x-44*s,y-14*s,x+44*s,y+18*s),fill='#ffffff')
d.ellipse((960,2250,1980,2620),fill='#ffffff');d.ellipse((1000,2275,1945,2590),fill='#8fc6ea');d.ellipse((1100,2300,1700,2450),fill='#b7dff5')
for x,y,r in((1250,2480,120),(1600,2420,150),(1450,2540,90)):d.arc((x-r,y-r*.35,x+r,y+r*.35),10,300,fill='#f0fbff',width=7)
def man(x,y,s,c,h,sk=1,f=1):
    d.line((x-10*s,y-40*s,x-30*s*f,y),fill='#2a2f4a',width=int(13*s));d.line((x+8*s,y-40*s,x+34*s*f,y-14*s),fill='#2a2f4a',width=int(13*s));d.rounded_rectangle((x-26*s,y-112*s,x+26*s,y-34*s),20*s,fill=c);d.line((x-20*s,y-96*s,x-62*s*f,y-84*s),fill=c,width=int(16*s));d.line((x+20*s,y-96*s,x+60*s*f,y-112*s),fill=c,width=int(16*s));d.ellipse((x-20*s,y-152*s,x+20*s,y-112*s),fill='#f2c39a');d.pieslice((x-23*s,y-160*s,x+23*s,y-114*s),180,360,fill=h);d.ellipse((x-9*s,y-172*s,x+9*s,y-154*s),fill='#ffffff');d.rectangle((x-24*s,y-116*s,x+24*s,y-104*s),fill=h)
man(1230,2470,1.0,'#e8433f','#ffd23c');man(1420,2400,.9,'#ffc021','#c8342c',f=-1);man(1690,2500,1.1,'#7a4ad0','#ff7fa8');man(1560,2360,.75,'#19a06a','#ffffff',f=-1);man(860,2250,.8,'#3a6ae0','#e8433f')
for x,y,r in((250,2600,96),(250,2470,72),(250,2370,50)):d.ellipse((x-r,y-r,x+r,y+r),fill='#ffffff',outline='#c9d8f5',width=7)
[d.ellipse((x-8,y-8,x+8,y+8),fill='#20263e') for x,y in((234,2358),(268,2358),(250,2450),(250,2490),(250,2560))];d.polygon([(250,2370),(318,2384),(250,2392)],fill='#ff8a2a');d.rectangle((196,2408,304,2434),fill='#e8433f');d.rectangle((210,2300,290,2330),fill='#20263e');d.rectangle((184,2324,316,2338),fill='#20263e')
hill(2740,26,2.6,'#ffffff',280)
fir(1880,2860,520,'#1e6a5a');fir(90,2880,420,'#1e6a5a');fir(1700,2890,300,'#23745f');fir(420,2890,260,'#23745f')
for _ in range(260):x,y=R.randrange(W),R.randrange(H);s=R.choice((3,4,6));d.ellipse((x-s,y-s,x+s,y+s),fill='#ffffff')
flat=im;im.save('village_flat.jpg',quality=92)
C=repaint(im,'village_p',layers=((34,120,1.0),(16,64,.95),(8,36,.8),(5,22,.8)),ground='#8ea0dc',jit=6)
C=C*.55+np.asarray(flat,'f4')*.45                         # keep the drawing crisp
# the clock is drawn sharp, it's the hero
im=Image.fromarray(np.clip(C,0,255).astype('u1')).resize((W*2,H*2),1);d=ImageDraw.Draw(im);k=2;cx,cy=CX*k,CY*k
d.ellipse((cx-150,cy-150,cx+150,cy+150),fill='#d2a035');d.ellipse((cx-128,cy-128,cx+128,cy+128),fill='#fffdf6')
for h in range(12):
    a=h*math.pi/6;r0=88 if h%3==0 else 100;d.line((cx+r0*math.sin(a),cy-r0*math.cos(a),cx+116*math.sin(a),cy-116*math.cos(a)),fill='#141c44',width=20 if h%3==0 else 11)
d.line((cx,cy+20,cx,cy-62),fill='#141c44',width=24);d.line((cx,cy+20,cx,cy-98),fill='#c8202c',width=11);d.ellipse((cx-20,cy-20,cx+20,cy+20),fill='#141c44')
im=im.resize((W,H),1);x=np.asarray(im,'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*1.35,0,1)**1.18;Image.fromarray((x*255).astype('u1')).save('village.jpg',quality=95)
import json;json.dump(dict(win=WIN,lamp=LAMP),open('lights.json','w'))
