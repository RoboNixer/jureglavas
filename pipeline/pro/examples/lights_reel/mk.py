import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.32)
A=dict(kind="lightstreet",mode="dark",capY=1462,cy=960,k="YOUR STREET · TUESDAY",time="18:30",stampOut=b-.2,
 mood=dict(y=[[0,'nerv'],[3.4,'sideL'],[4.8,'nerv']]),
 say=[dict(t="Don't worry, we've got torches! 🔦",at=3.3,out=b-.3,x=250,y=560,tail="r",fs=46)],
 ang=[0,16,0,3],focus=[[0,540,380,.7],[2.4,540,860,.92],[b,540,1030,1.08]])
X(t0=0,cut=0,**A)
c=D('m1',.32)
X(t0=b,kind="cart",cap=0,bg="#101a44",glow="rgba(255,200,80,.25)",ang=[26,14,10,6],roll=[4,0],
 head=dict(k="THE LIGHTS · STILL IN YOUR BASKET",h="",s="Every night: ‘I’ll order them tonight.’",at=0),count=[0,38,.6," DAYS"],
 item=dict(emo="💡",name="Outdoor lights",sub="200 bulbs · multicolour",price="€24.99",added="Added 14 Nov"),tag="NOT ORDERED",tagAt=2.3)
d=D('m2',.32)
X(t0=c,kind="chat",cap=0,bulbs=1,clock="21:14",day="THIS TIME",ang=[-18,10,-6,6],head=dict(k="TEXT IT LIKE A FRIEND",h="One text. Done.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Saturday at 10, remind me: order the outside lights 💡",at=.4,tm="21:14"),dict(me=0,text="Got it! ✅ Saturday · 10:00<br>💡 Order the outside lights",at=1.9,tm="21:14")])
e=D('r1',.32)
X(t0=d,kind="lightstreet",mode="hang",bag=1,capY=1462,cy=960,hangAt=1.2,hangDur=1.9,pings=[dict(time="10:00",t="💡 Order the outside lights",at=.1,out=1.7,y=300)],
 mood=dict(y=[[0,'cheese']]),ang=[-4,4,4,0],focus=[[0,700,760,1.3],[1.4,640,800,1.15],[e-d,560,860,1.02]])
f=D('cta',.32)
X(t0=e,kind="lightstreet",mode="lit",litAt=.5,capY=1462,cy=960,k="SATURDAY NIGHT",time="18:30 ✓",stampOut=1.9,
 mood=dict(y=[[0,'nerv'],[.7,'cheese']]),say=[dict(t="Woah!! ✨",at=1.1,out=f-e-.1,x=560,y=600,tail="r",fs=58)],
 ang=[0,3,0,14],focus=[[0,540,1030,1.08],[1.2,540,980,1.0],[f-e,540,620,.76]])
X(t0=f,kind="end",leak=1,ps="P.S. The neighbours kept the torches. 🔦",psAt=1.4)
for i,s in enumerate(sc): s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(A);cv.update(t0=2000,t1=2010,say=[],k=None,time=None,stampOut=None,mood=dict(y=[[0,'nerv']]),focus=[[0,540,1000,1.02]],ang=[0,4,0,4]);X(**cv)
json.dump(dict(theme="street",cover=dict(k="EVERY HOUSE IS LIT UP",h="Except yours.<br><em>Hence the torches.</em>",size=104,y=280,t=2000.9),
 caps=dict(h1="Every house is lit up.\n*Except yours.*",h2="Still in your basket.\n*Since November.*",m2="Saturday, 10:00. *Ping.*\nLights: ordered.",r1="Saturday night.\n*The brightest house.*",cta="Still saying ‘tonight’?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
