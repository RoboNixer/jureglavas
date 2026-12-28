import json,os,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
J=json.load(open('time.json'));T=J['T'];C=J['CUT'];END=J['END']+.6;W,H=1080,1920
import glob
def F(sz,w='ExtraBold'):
    f=[p for p in glob.glob('/usr/share/fonts/**/Inter*',recursive=True)];v=[p for p in f if w in p and 'Italic' not in p and 'Display' not in p]
    return ImageFont.truetype((v or f)[0],sz)
EMO=ImageFont.truetype(glob.glob('/usr/share/fonts/**/NotoColorEmoji.ttf',recursive=True)[0],109)
def emo(ch,sz):
    im=Image.new('RGBA',(140,140));ImageDraw.Draw(im).text((0,0),ch,font=EMO,embedded_color=True);return im.crop(im.getbbox()).resize((sz,sz),Image.LANCZOS)
CAP=[('b',[('Who texts you...',.0,.36),('every night at eight?',.36,1.05)]),('c',[('Rose... please.',0,.52),("Don't read that.",.52,1.08)]),('e',[('You need a reminder...',0,.52),('to love me?',.52,1.12)]),
('f',[('No...',0,.22),('I never forget',.22,.6),('that I love you.',.6,1.08)]),('g',[('I just forget...',0,.52),('to say it.',.52,1.25)]),('h',[('There.',0,.3),('Now I have one too.',.3,1.05)]),('n',[('Say it tonight.',0,.34)])]
def text(im,s,y,sz,fill='#fff'):
    f=F(sz);d=ImageDraw.Draw(im);w=d.textlength(s,font=f)
    while w>860:sz-=3;f=F(sz);w=d.textlength(s,font=f)
    l=Image.new('L',im.size,0);ImageDraw.Draw(l).text(((W-w)/2,y+5),s,font=f,fill=190,stroke_width=9,stroke_fill=190);l=l.filter(ImageFilter.GaussianBlur(9));im.paste((18,8,6),(0,0),l)
    ImageDraw.Draw(im).text(((W-w)/2,y),s,font=f,fill=fill,stroke_width=4,stroke_fill='#1c100c')
masc=Image.open('mascot.png').convert('RGBA');masc=masc.crop(masc.getbbox());masc.thumbnail((190,190),Image.LANCZOS)
ease=lambda u:1-(1-min(1,max(0,u)))**3
def frame(k,src):
    t=k/12;im=src.resize((W,int(W*src.height/src.width)),Image.LANCZOS).crop((0,0,W,H)).filter(ImageFilter.UnsharpMask(2,55,2)).convert('RGB')
    if t<2.35:
        s='she found the messages';f=F(46,'Bold');d=ImageDraw.Draw(im);w=d.textlength(s,font=f);x=(W-w-66)/2;d.rounded_rectangle((x-30,318,x+w+66+26,404),24,fill='#fff');d.text((x,332),s,font=f,fill='#111');e=emo('😳',52);im.paste(e,(int(x+w+14),334),e)
    nt=T['n'][0]
    for kk,parts in CAP:
        a,b=T[kk]
        for s,u,v in parts:
            if a+(b-a)*u<=t+1e-6<a+(b-a)*v:text(im,s,1425,80 if kk!='n' else 104)
    ks=C[7]+1.0
    for i in range(6):                         # little hearts after the kiss
        r=t-ks-i*.13
        if 0<r<1.5:
            e=emo('❤️',int(34+16*(i%3)));al=e.getchannel('A').point(lambda q:int(q*min(1,(1.5-r)*2)));im.paste(e,(int(500+(i%3-1)*75+26*np.sin(r*5+i)),int(690-r*230-i*8)),al)
    r=t-(nt+(T['n'][1]-nt)*.36)
    if r>=0:
        p=ease(r/.45);g=Image.new('L',(1,H));g.putdata([int(255*p*.94*min(1,max(0,(y-1010)/420))) for y in range(H)]);im.paste((34,12,14),(0,0),g.resize((W,H)))
        lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay);f=F(104);tw=d.textlength('Memopai',font=f);x=(W-tw-190-22)/2;lay.alpha_composite(masc,(int(x),1190+int((190-masc.height)/2)));d.text((x+212,1222),'Memopai',font=f,fill='#fff')
        f=F(46,'Bold');s='Reminders in your WhatsApp';d.text(((W-d.textlength(s,font=f))/2,1402),s,font=f,fill='#ffe6c9')
        f=F(48);s='memopai.com';w=d.textlength(s,font=f);d.rounded_rectangle(((W-w)/2-44,1490,(W+w)/2+44,1584),47,fill='#fff');d.text(((W-w)/2,1507),s,font=f,fill='#2a0f12')
        lay.putalpha(lay.getchannel('A').point(lambda q:int(q*p)));im.paste(lay,(0,int((1-p)*40)),lay)
    return im
if len(sys.argv)>1:
    for q in sys.argv[1].split(','):
        k=int(float(q)*12);p=f'fr/{k:04d}.jpg'
        if not os.path.exists(p):p=sorted(glob.glob('fr/*.jpg'))[-1]
        frame(k,Image.open(p)).resize((540,960)).save(f'c_{k:04d}.jpg')
    sys.exit()
os.makedirs('out',exist_ok=True);n=int(END*12);last=len(glob.glob('fr/*.jpg'))-1
for k in range(n):frame(k,Image.open(f'fr/{min(k,last):04d}.jpg')).save(f'out/{k:04d}.jpg',quality=95)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','12','-i','out/%04d.jpg','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-r','24','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest','final.mp4'],check=True)
