import json
TL=json.load(open('timeline.json'));L={l['tag']:l['t0'] for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']-.25;c=L['h3']-.25;f=L['m1']-.3;g=L['m2']-.3;r=L['r1']-.35;z=L['cta']-.3
H=dict(kind="lampride",capY=1462,cy=960,rs=.66,ry=1610,yx=370,fx=705)
X(t0=0,cut=0,**dict(H,k="TUESDAY · 18:10",time="NO LIGHT. ONE LAMP.",ang=[-5,2,3,0],mood=dict(f=[[0,'dead']],y=[[0,'nerv']]),
 say=[dict(t="I've got you, mate. 🙂",at=.5,x=420,y=600,tail="r",fs=44)],
 focus=[[0,640,1000,1.35],[1.8,560,1080,1.22],[3.6,520,1140,1.05],[b,540,1100,1.0]]))
X(t0=b,**dict(H,k="TUESDAY · 18:11",time="CABLE: 2 KM",ang=[4,1,-2,1],mood=dict(f=[[0,'dead']],y=[[0,'nerv']]),
 focus=[[0,600,1250,1.25],[1.0,600,1150,1.45],[c-b,550,1050,2.2]]))
X(t0=c,kind="lock",date="Sunday, 27 December",time="21:40",gap=1.0,capY=1462,items=[["📝","#f5b400","Notes · 22 Nov","charge bike light!! 🔦","5w ago"]],tag="A NOTE NEVER PINGS.",tagAt=1.6,tagCol="#b3261e",tagY=1345,tagX=200)
X(t0=f,kind="chat",cap=0,ang=[-14,8,-5,5],head=dict(k="SUNDAY · ONE VOICE NOTE",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Every Sunday at 8pm, remind me: charge the bike light 🔦",at=.6,tm="21:41"),dict(me=0,text="Got it! ✅<br>Every Sunday · 20:00 🔁<br>🔦 Charge the bike light",at=4.6,tm="21:41")])
X(t0=g,kind="chat",cap=0,ang=[12,-6,4,-4],head=dict(k="NEXT SUNDAY · 20:00 · IN THE BATH",h="Snooze it.",s="It comes back in 10 minutes",at=.1),
 msgs=[dict(me=0,text="⏰ Charge the bike light 🔦",at=.3,tm="20:00"),dict(me=1,text="snooze 🛁",at=2.0,tm="20:00"),dict(me=0,text="⏰ Charge the bike light 🔦",at=3.6,tm="20:10"),dict(me=1,text="plugged in ✅🔌",at=5.0,tm="20:11")])
X(t0=r,**dict(H,ok=1,k="TUESDAY · 18:10",time="LIGHTS: 2 ✓",stampOut=2.2,ang=[4,1,-3,0],mood=dict(f=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Look at you! 💡",at=.8,x=430,y=640,tail="r",fs=48)],focus=[[0,560,1120,1.3],[1.2,540,1100,1.12],[z-r,540,1080,1.0]]))
X(t0=z,kind="end",leak=1,ps="P.S. The lamp misses the ride. 💡",psAt=1.2)
X(**dict(H,t0=2000,mood=dict(f=[[0,'dead']],y=[[0,'nerv']]),focus=[[0,560,1150,1.12]]))
json.dump(dict(theme="neon",cover=dict(k="DEAD BIKE LIGHT · SINCE NOVEMBER",h="Your flatmate brought<br><em>the living-room lamp.</em>",size=84,y=250,t=2000.6,shade=1,shadeCol='20,10,50'),
 caps={'h1':"Your flatmate's holding\n*the living-room lamp.*",'h2':"Still *plugged in*\nat home.",'h3':"A note *never pings.*\nSo: “later.”",'m2':"20:00 ping. *Snooze.*\n20:10: it's back.",'r1':"*Two lights.*\nLamp's back home.",'cta':"Text *Memopai*\non WhatsApp."},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
