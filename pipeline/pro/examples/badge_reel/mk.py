import json
TL=json.load(open('timeline.json'));L={l['tag']:l['t0'] for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']-.25;c=L['h3']-.2;d=L['h4']-.25;f=L['m1']-.3;g=L['m2']-.3;r=L['r1']-.35;z=L['cta']-.3
H=dict(kind="lobby",capY=1462,cy=960)
A=dict(H,stick=[[0,0],[1.3,1]],k="MONDAY 4 JAN · 08:59",time="NO BADGE",ang=[-5,2,3,0],
 mood=dict(y=[[0,'nerv'],[2.4,'sideR']],r=[[0,'cheese'],[2.0,'dead']]),arms=dict(r=[[0,'sticker'],[1.4,'rest']],y=[[0,'pat']]),
 say=[dict(t="Welcome back, visitor. 🙂",at=.5,x=430,y=560,tail="r",fs=44)],
 focus=[[0,560,1150,1.35],[1.3,420,1200,1.45],[2.6,560,1100,1.12],[b,540,1080,1.02]])
X(t0=0,cut=0,**A)
X(t0=b,**dict(H,stick=[[0,1],[.7,2]],k="TUESDAY · 09:01",time="VISITOR #2",ang=[6,1,-3,1],mood=dict(y=[[0,'dead']],r=[[0,'cheese']]),arms=dict(r=[[0,'sticker'],[.8,'rest']],y=[[0,'shrug']]),
 focus=[[0,470,1180,1.4],[c-b,500,1120,1.18]]))
X(t0=c,**dict(H,stick=[[0,3]],k="WEDNESDAY · 08:58",time="SHE KNOWS YOU",ang=[-4,0,3,2],mood=dict(y=[[0,'wow'],[1.0,'nerv']],r=[[0,'cheese']]),arms=dict(r=[[0,'mug']],y=[[0,'pat']]),
 say=[dict(t="The usual? 🙂",at=.35,x=520,y=600,tail="r",fs=50)],focus=[[0,580,1000,1.25],[d-c,540,1060,1.06]]))
X(t0=d,**dict(H,stick=[[0,5]],frame=1,k="FRIDAY · 09:00",time="FRAMED. ★",ang=[4,1,-4,0],mood=dict(y=[[0,'cheese']],r=[[0,'cheese']]),arms=dict(r=[[0,'cam']],y=[[0,'up']]),
 flash=[1.0],say=[dict(t="Smile! 📸",at=.3,out=1.7,x=560,y=560,tail="r",fs=46)],focus=[[0,565,800,1.55],[1.1,620,1000,1.2],[f-d,540,1060,1.0]]))
X(t0=f,kind="chat",cap=0,desk=1,clock="21:40",day="SUNDAY 3 JAN · 21:40",ang=[-14,8,-5,5],head=dict(k="SUNDAY NIGHT · ONE VOICE NOTE",h="Say it once.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Every weekday at 7:30, remind me: badge 🪪",at=.5,tm="21:40"),dict(me=0,text="Got it! ✅<br>Mon–Fri · 07:30 🔁<br>🪪 Badge",at=3.3,tm="21:40")])
X(t0=g,kind="lock",date="Monday, 11 January",time="07:30",gap=1.3,capY=1462,items=[["🪪","#25d366","WhatsApp · Memopai","Badge 🪪","07:30"]],tag="07:31 · BADGE IN BAG ✓",tagAt=1.3,tagCol="#0f8f80",tagY=1345,tagX=200)
X(t0=r,**dict(H,ok=1,stick=[[0,0]],k="MONDAY 11 JAN · 08:58",time="STAFF ✓",stampOut=1.9,ang=[4,1,-3,0],mood=dict(y=[[0,'cheese']],r=[[0,'dead']]),arms=dict(r=[[0,'rest']],y=[[0,'up']]),
 say=[dict(t="Oh. Morning. 😐",at=.9,x=520,y=600,tail="r",fs=48)],focus=[[0,330,1150,1.4],[.9,480,1100,1.15],[z-r,540,1050,1.0]]))
X(t0=z,kind="end",leak=1,ps="P.S. She kept the photo. 🖼️",psAt=1.2)
X(**dict(H,t0=2000,stick=[[0,5]],frame=1,mood=dict(y=[[0,'nerv']],r=[[0,'cheese']]),arms=dict(r=[[0,'rest']],y=[[0,'pat']]),focus=[[0,560,1080,1.06]]))
X(**dict(H,t0=3000,ok=1,stick=[[0,0]],mood=dict(y=[[0,'cheese']],r=[[0,'dead']]),arms=dict(r=[[0,'rest']],y=[[0,'up']]),focus=[[0,540,1060,1.04]]))
X(**dict(H,t0=4000,stick=[[0,3]],mood=dict(y=[[0,'wow']],r=[[0,'cheese']]),arms=dict(r=[[0,'mug']],y=[[0,'pat']]),focus=[[0,560,1020,1.12]]))
json.dump(dict(theme="lanyard",cover=dict(k="FIRST WEEK BACK AT WORK",h="Forgot your badge<br>every day?<br><em>Visitor of the Week.</em>",size=84,y=250,t=2000.6,shade=1,shadeCol='60,18,10'),
 caps={'h1':"First week back.\nYou forget *your badge.*",'h2':"Tuesday: *sticker #2.*",'h3':"Wednesday: *no name needed.*",'h4':"Friday: *Visitor of the Week.*",'m2':"07:30. *Ping.*\nBadge in your bag.",'r1':"*Beep.*\nStaff again.",'cta':"Text *Memopai*\non WhatsApp."},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
