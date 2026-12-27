import json
TL=json.load(open('timeline.json'));L={l['tag']:l['t0'] for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']-.25;c=L['h3']-.2;d=L['h4']-.25;f=L['m1']-.3;g=L['m2']-.3;r=L['r1']-.35;z=L['cta']-.3
H=dict(kind="hens",capY=1462,cy=960)
X(t0=0,cut=0,**dict(H,n=6,k="FRIDAY · 19:40",time="6 HENS. 1 SOFA.",ang=[-5,2,3,0],mood=dict(p=[[0,'dead']]),feath=16,
 say=[dict(t="They've got the remote now. 🙂",at=.5,x=250,y=560,tail="r",fs=44)],
 focus=[[0,600,1150,1.3],[1.6,470,1220,1.42],[3.2,560,1120,1.12],[b,540,1080,1.02]]))
X(t0=b,**dict(H,n=0,nAt=[[.35,1]],k="MONDAY · 19:40",time="HEN #1",ang=[6,1,-3,1],mood=dict(p=[[0,'wow'],[.9,'dead']]),
 focus=[[0,440,1400,1.3],[c-b,520,1250,1.12]]))
X(t0=c,**dict(H,n=1,nAt=[[.2,2],[.55,3],[.9,4]],k="WEDNESDAY · 19:40",time="SOFA: TAKEN",ang=[-4,0,3,2],mood=dict(p=[[0,'nerv']]),
 focus=[[0,560,1200,1.25],[d-c,560,1150,1.08]]))
X(t0=d,**dict(H,n=6,k="FRIDAY · 22:00",time="COOP: OPEN",ang=[3,1,-3,0],mood=dict(p=[[0,'dead']]),stampOut=3.2,
 focus=[[0,345,700,1.9],[2.0,345,690,2.25],[f-d,345,740,1.95]]))
X(t0=f,kind="chat",cap=0,straw=1,ang=[-14,8,-5,5],head=dict(k="SUNDAY · HANDS FULL · ONE VOICE NOTE",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Every day at 4:30pm, remind me: shut the hens in 🐔",at=.6,tm="15:12"),dict(me=0,text="Got it! ✅<br>Every day · 16:30 🔁<br>🐔 Shut the hens in",at=5.2,tm="15:12")])
X(t0=g,kind="lock",date="Monday, 28 December",time="16:30",gap=1.3,capY=1462,items=[["🐔","#25d366","WhatsApp · Memopai","Shut the hens in 🐔","16:30"]],tag="16:32 · YOU SHUT IT ✓",tagAt=1.3,tagCol="#b3261e",tagY=1345,tagX=200)
X(t0=r,**dict(H,ok=1,you=dict(hair='none',beard='#2a1a14'),k="MONDAY · 19:40",time="0 HENS ✓",stampOut=1.9,ang=[4,1,-3,0],mood=dict(p=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Ah. Peace. 😌",at=.8,x=420,y=640,tail="r",fs=48)],focus=[[0,560,1150,1.35],[1.0,520,1100,1.15],[z-r,540,1060,1.0]]))
X(t0=z,kind="end",leak=1,ps="P.S. One still wants the remote. 🐔",psAt=1.2)
X(**dict(H,t0=2000,n=6,mood=dict(p=[[0,'dead']]),focus=[[0,560,1100,1.08]]))
X(**dict(H,t0=3000,ok=1,you=dict(hair='none',beard='#2a1a14'),mood=dict(p=[[0,'cheese']],y=[[0,'cheese']]),focus=[[0,540,1080,1.04]]))
X(**dict(H,t0=4000,n=3,mood=dict(p=[[0,'nerv']]),focus=[[0,560,1120,1.1]]))
json.dump(dict(theme="coop",cover=dict(k="YOUR HENS · ALL WEEK",h="Coop open all week?<br><em>They moved in.</em>",size=88,y=250,t=2000.6,shade=1,shadeCol='70,20,12'),
 caps={'h1':"You forgot the hens all week.\nBy Friday? *They moved in.*",'h2':"Monday: *one on the rug.*",'h3':"Wednesday: *sofa taken.*",'h4':"*Ten at night.*\nIn the snow.",'m2':"16:30. *Ping.*\nYou shut the coop.",'r1':"*Same sofa.*\nJust the two of you.",'cta':"Text *Memopai*\non WhatsApp."},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
