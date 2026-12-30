from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,math,json,glob
P=lambda w,s:ImageFont.truetype(f'pf{w}.ttf',s);C=lambda s:ImageFont.truetype('caveat.ttf',s)
fl=glob.glob('/usr/share/fonts/**/Inter*',recursive=True)
def I_(s,w='ExtraBold'):return ImageFont.truetype([p for p in fl if w in p and 'Italic' not in p and 'Display' not in p][0],s)
R=np.random.default_rng(2)
def paper(w,h,c,k=5):
    a=np.ones((h,w,3),'f4')*np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4');n=cv2.GaussianBlur(R.normal(size=(h,w)).astype('f4'),(0,0),1.4)*k*2;return Image.fromarray(np.clip(a+n[...,None],0,255).astype('u1'))
def ct(d,W,y,s,f,c,**k):d.text(((W-d.textlength(s,font=f))/2,y),s,font=f,fill=c,**k)
G='#5fb02e'
# museum label
im=paper(1040,800,'#fdfaf2',3);d=ImageDraw.Draw(im);d.text((70,40),'Frog Green',font=P('900',176),fill='#17150f');d.text((76,270),'by Mum, 2026',font=P('700i',96),fill='#17150f');d.text((76,398),'Paint on wall',font=P('700',84),fill='#4a463c');d.line((76,545,964,545),fill='#17150f',width=6);d.text((72,570),'Unfinished',font=P('900',150),fill='#d3261c');im.save('label.png')
im=paper(1040,800,'#fdfaf2',3);d=ImageDraw.Draw(im);d.text((70,40),'Old Wall',font=P('900',196),fill='#17150f');d.text((76,290),'White, before 2026',font=P('700i',96),fill='#17150f');d.text((76,415),'Last one we have',font=P('700',84),fill='#4a463c');d.line((76,545,964,545),fill='#17150f',width=6);d.text((72,575),'Very rare!',font=P('900',150),fill='#d3261c');im.save('old.png')
# sign on the post
im=paper(840,1140,'#8d1420',3);d=ImageDraw.Draw(im);d.rectangle((34,34,806,1106),outline='#f3d489',width=9)
c='#fdf0cf';ct(d,840,80,'The',P('700i',110),c);ct(d,840,205,'Green',P('900',212),c);ct(d,840,430,'Square',P('900',212),c);d.line((180,725,660,725),fill='#f3d489',width=7);ct(d,840,760,'Open 10 to 4',P('700',100),c);ct(d,840,890,'Closed at',P('700i',86),c);ct(d,840,985,'nap time',P('700i',86),c);im.save('sign.png')
# ticket
im=paper(1300,640,'#ffb52e',4);d=ImageDraw.Draw(im);d.rectangle((40,40,1260,600),outline='#8d1420',width=9);d.line((925,60,925,580),fill='#8d1420',width=6)
for y in range(60,580,34):d.rectangle((915,y+17,935,y+34),fill='#ffb52e')
d.text((84,60),'ADMIT ONE',font=P('900',134),fill='#8d1420');d.text((88,232),'to see: one square',font=P('700i',84),fill='#5a1016');d.text((92,335),'Grandma',font=C(215),fill='#163a9c');d.text((965,130),'£2',font=P('900',230),fill='#8d1420');ct2='no';d.text((985,420),'no',font=P('700i',72),fill='#5a1016');d.text((985,492),'refunds',font=P('700i',72),fill='#5a1016')
m=Image.new('L',im.size,255);q=ImageDraw.Draw(m)
for y in(0,640):q.ellipse((925-26,y-26,925+26,y+26),fill=0)
im.putalpha(m);im.save('ticket.png')
# coin face
im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im);p=[(256+250*math.cos(2*math.pi*(k+.5)/12),256+250*math.sin(2*math.pi*(k+.5)/12)) for k in range(12)];d.polygon(p,fill='#d8a63a');d.ellipse((70,70,442,442),fill='#d9d9d6');f=P('900',220);w=d.textlength('£1',font=f);d.text((256-w/2,100),'£1',font=f,fill='#77777a');im.save('coin.png')
# tin label with our own little frog
def frog(d,x,y,s,c='#ffffff',e='#17330a'):
    for k in(-1,1):d.ellipse((x+k*s*.52-s*.34,y-s*.95,x+k*s*.52+s*.34,y-s*.27),fill=c);d.ellipse((x+k*s*.52-s*.17,y-s*.80,x+k*s*.52+s*.13,y-s*.46),fill=e)
    d.ellipse((x-s,y-s*.62,x+s,y+s*.72),fill=c);d.arc((x-s*.62,y-s*.35,x+s*.62,y+s*.42),25,155,fill=e,width=int(s*.09))
im=paper(2400,700,'#fbf7ea',3);d=ImageDraw.Draw(im);d.rectangle((0,0,2400,90),fill=G);d.rectangle((0,610,2400,700),fill=G)
for x in(600,1800):
    d.ellipse((x-520,150,x-110,560),fill=G);frog(d,x-315,365,120);d.text((x-80,130),'Frog',font=I_(200),fill='#17330a');d.text((x-80,330),'Green',font=I_(200),fill=G)
im.save('tin.png')
# postcards
im=paper(900,640,'#ffffff',2);d=ImageDraw.Draw(im);d.rectangle((285,70,615,400),fill=G);ct(d,900,430,'Wish you were here',P('700i',92),'#17150f');im.save('postcard.png')
im=paper(900,360,'#f7e6b8',4);d=ImageDraw.Draw(im);d.rectangle((24,24,876,336),outline='#8d1420',width=8);ct(d,900,78,'Gift Shop',P('900',160),'#8d1420');im.save('gift.png')
# paint chart strip
im=paper(500,1100,'#ffffff',2);d=ImageDraw.Draw(im)
for i,(c,n) in enumerate((('#bfe08a','Pond'),('#5fb02e','Frog'),('#1f6b2c','Fern'))):d.rectangle((40,40+i*350,460,290+i*350),fill=c);d.text((44,290+i*350),n,font=I_(52,'Bold'),fill='#222')
ImageDraw.Draw(im).ellipse((20,372,480,700),outline='#d3261c',width=14);im.save('chart.png')
# ---- shadows: baby from the front, holding the rail | grandma with her handbag
import importlib.util
src=open('/home/claude/jureglavas/pipeline/film/kevin/sil9.py').read().split('\ndef boy')[0];exec(src)
def baby():
    c=Cv(2,2);H=.74
    c.el(0,.585,.130,.122);c.el(0,.535,.118,.095);[c.el(s*.128,.555,.022,.030) for s in(-1,1)]                                   # big round head, ears
    c.limb([(-.005,.695),(.030,.745),(.065,.740),(.060,.712)],[.016,.014,.011,.004]);c.limb([(-.010,.700),(-.030,.735),(-.055,.730)],[.012,.009,.003])   # one curl
    c.limb([(0,.46),(0,.44)],[.050,.075]);c.limb([(0,.40),(0,.30),(0,.17)],[.086,.098,.108]);[c.limb([(s*.055,.16),(s*.070,.04)],[.060,.045]) for s in(-1,1)]
    c.limb([(-.070,.405),(-.140,.36),(-.150,.315)],[.036,.031,.026]);c.el(-.150,.305,.032,.025);return c.out()
def arm():   # pivot = shoulder (0,0), points up
    c=Cv(1,1.0);z=.30;c.limb([(0,z),(.030,z+.075),(.048,z+.150)],[.036,.031,.026]);c.el(.052,z+.180,.030,.034)
    for a in(-.62,-.28,.05,.38):c.limb([(.052+.018*math.sin(a),z+.200),(.052+.056*math.sin(a),z+.186+.056*math.cos(a))],[.0095,.0075])
    c.limb([(.040,z+.178),(.012,z+.196)],[.010,.0075]);return [[[x,q-z] for x,q in r] for r in c.out()]
def gran():
    c=Cv();H=1.58;hf=.150;hh=hf*H;z=H-.5*hh;x=-.42*hh;sh=H-1.28*hh;b=x+.03*H;head(c,x,z,hh,'bun');c.limb([(x+.06*hh,H-.85*hh),(b,sh)],[.17*hh,.20*hh])
    c.limb([(b+.012*H,sh-.02*H),(b+.004*H,.68*H),(b+.006*H,.58*H)],[.064*H,.070*H,.070*H]);c.poly((b-.066*H,.62*H),(b+.074*H,.62*H),(b+.104*H,.26*H),(b-.094*H,.26*H))
    for q,f in((.022*H,0),(-.030*H,-.020*H)):c.limb([(b+q,.28*H),(b+q+f,.05*H)],[.030*H,.020*H]);X=b+q+f;c.limb([(X+.012*H,.022*H),(X-.080*H,.014*H)],[.022*H,.014*H])
    c.limb([(b,sh-.03*H),(b-.030*H,.62*H),(b-.110*H,.565*H)],[.034*H,.029*H,.021*H]);a=b-.115*H
    c.limb([(a-.030*H,.47*H),(a-.022*H,.55*H),(a,.572*H),(a+.022*H,.55*H),(a+.030*H,.47*H)],[.006*H]*5);c.poly((a-.050*H,.475*H),(a+.050*H,.475*H),(a+.068*H,.375*H),(a-.068*H,.375*H));return c.out()
json.dump({'baby':baby(),'arm':arm(),'gran':gran()},open('sil.json','w'))
W=Image.new('RGB',(1300,700),'#fff');d=ImageDraw.Draw(W);S=json.load(open('sil.json'))
for k,ox,s in(('baby',250,700),('arm',560,700),('gran',950,400)):
    for q in S[k]:d.polygon([(ox+x*s,660-z*s) for x,z in q],fill='#222')
W.save('sil.jpg')
T=[Image.open(n).convert('RGBA') for n in('label.png','old.png','sign.png','ticket.png','tin.png','postcard.png','gift.png','chart.png','coin.png')];W2=Image.new('RGB',(1500,1050),'#999')
for i,t in enumerate(T):t.thumbnail((480,340));W2.paste(t,(i%3*500,i//3*350),t)
W2.save('tx.jpg')
