from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random,math,subprocess
random.seed(4);HF=[l.split(':')[0] for l in subprocess.check_output(['fc-list']).decode().split('\n') if 'Caveat' in l or 'Comic' in l]
print(HF[:3]);f=lambda s:ImageFont.truetype(HF[0],s)
for nm,c in(('TOM','#2f63a8'),('ANNA','#c4335c'),('LILY','#2b8a58')):
    im=Image.new('RGB',(900,482),'#fffaf0');d=ImageDraw.Draw(im);d.rectangle((22,22,877,459),outline=c,width=9);s=270
    while d.textlength(nm.title(),font=f(s))>640:s-=6
    d.text((450,205),nm.title(),font=f(s),fill='#2a2430',anchor='mm',stroke_width=5,stroke_fill='#2a2430');hx,hy=450,400
    d.ellipse((hx-34,hy-34,hx,hy),fill=c);d.ellipse((hx,hy-34,hx+34,hy),fill=c);d.polygon([(hx-32,hy-10),(hx+32,hy-10),(hx,hy+32)],fill=c);im.save(f'name_{nm}.png')
W,H=1500,1100;im=Image.new('RGB',(W,H),'#fbf6ea');d=ImageDraw.Draw(im)
def cr(p,c,w=13):
    for _ in range(4):d.line([(x+random.gauss(0,3),y+random.gauss(0,3)) for x,y in p],fill=c,width=w//2+random.randint(0,3),joint='curve')
def circ(x,y,r,c,w=13):cr([(x+r*math.cos(a/12*6.283),y+r*math.sin(a/12*6.283)) for a in range(14)],c,w)
for y in range(985,1085,14):cr([(20,y),(400,y+random.randint(-9,9)),(1000,y),(1480,y+6)],'#5aa845',12)
circ(1360,150,70,'#f2b21b');[cr([(1360+92*math.cos(a),150+92*math.sin(a)),(1360+132*math.cos(a),150+132*math.sin(a))],'#f2b21b') for a in [i*.7 for i in range(9)]]
def per(x,y,r,h,col,hair,dress,hl):
    circ(x,y,r,'#d2694a');b=y+r
    if dress:cr([(x,b),(x-h*.24,b+h*.72),(x+h*.24,b+h*.72),(x,b)],col);[cr([(x-h*.22+i*h*.44/12,b+h*.70),(x,b+10)],col) for i in range(13)]
    else:cr([(x,b),(x,b+h*.66)],col,int(r*.95))
    for s in(-1,1):
        cr([(x+s*r*.35,b+h*.70),(x+s*r*.4,b+h)],'#333');d.ellipse((x+s*r*.35-9,y-22,x+s*r*.35+9,y-2),fill='#222')
    cr([(x-r*.42,y+r*.25),(x,y+r*.55),(x+r*.42,y+r*.25)],'#b3202c',10);cr([(x-r*.9,y-r*.4),(x,y-r*1.05),(x+r*.9,y-r*.4)],hair,int(r*.32))
    if hl:[cr([(x+s*r,y-10),(x+s*r*1.2,y+r*1.1)],hair,18) for s in(-1,1)]
per(250,600,70,300,'#3f7fc4','#4a2f1a',0,0);per(600,520,88,370,'#d6336c','#b9b3b3',1,0);per(950,600,72,300,'#3fae74','#7a4a2a',1,1);per(1250,640,66,270,'#f28a2e','#c9702a',1,1)
for a,b_ in(((285,720),(545,690)),((655,690),(915,720)),((985,725),(1220,745))):cr([a,((a[0]+b_[0])/2,a[1]+50),b_],'#d2694a',13)
def heart(x,y,r):cr([(x,y+r),(x-r,y),(x-r*.6,y-r*.6),(x,y-r*.1),(x+r*.6,y-r*.6),(x+r,y),(x,y+r)],'#e0325f',16)
heart(780,440,38);heart(425,450,30);heart(1105,500,30)
for i,(t,c) in enumerate((('HAPPY','#e0325f'),('71','#3f7fc4'),('MUM','#2b8a58'))):d.text(((60,590,830)[i],70),t,font=f(150),fill=c,stroke_width=4,stroke_fill=c)
im.filter(ImageFilter.GaussianBlur(1)).save('draw2.png')
