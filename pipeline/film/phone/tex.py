from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random,math
random.seed(4)
im=Image.new('RGB',(900,1100),'#fbf6ea');d=ImageDraw.Draw(im)
def cr(p,c,w=13):
    for _ in range(4):d.line([(x+random.gauss(0,3),y+random.gauss(0,3)) for x,y in p],fill=c,width=w//2+random.randint(0,3),joint='curve')
def circ(x,y,r,c,w=13):cr([(x+r*math.cos(a/12*6.283),y+r*math.sin(a/12*6.283)) for a in range(14)],c,w)
circ(130,140,70,'#f2b21b');[cr([(130+95*math.cos(a),140+95*math.sin(a)),(130+140*math.cos(a),140+140*math.sin(a))],'#f2b21b') for a in [i*.7 for i in range(9)]]
for y in range(960,1080,14):cr([(20,y),(300,y+random.randint(-9,9)),(600,y),(880,y+6)],'#5aa845',12)
circ(330,430,95,'#d2694a');cr([(330,525),(250,860),(420,860),(330,525)],'#d6336c');[cr([(250+i*9,850),(330,545)],'#d6336c') for i in range(19)];cr([(300,860),(300,955)],'#333');cr([(365,860),(365,955)],'#333')
for s in(-1,1):cr([(330+s*95,410),(330+s*120,520),(330+s*100,590)],'#7a4a2a',20)
cr([(240,390),(330,325),(420,390)],'#7a4a2a',30)
circ(620,600,72,'#d2694a');cr([(620,672),(620,850)],'#2f6fd0',70);cr([(595,850),(585,955)],'#333');cr([(645,850),(655,955)],'#333');cr([(560,560),(620,520),(685,560)],'#4a2f1a',26)
cr([(340,620),(440,720),(530,740),(615,710)],'#d2694a',12);cr([(630,710),(740,650)],'#d2694a')
for x,y,r in((330,430,95),(620,600,72)):
    for s in(-1,1):d.ellipse((x+s*r*.35-9,y-22,x+s*r*.35+9,y-2),fill='#222')
    cr([(x-r*.4,y+r*.3),(x,y+r*.55),(x+r*.4,y+r*.3)],'#b3202c',10)
f=ImageFont.truetype([l.split(':')[0] for l in __import__('subprocess').check_output(['fc-list']).decode().split('\n') if 'Comic' in l or 'Caveat' in l][0],170)
d.text((400,70),'MUM',font=f,fill='#d6336c');d.text((470,240),'+ ME',font=f,fill='#2f6fd0');im.filter(ImageFilter.GaussianBlur(1)).save('draw.png')
