import json
TL=json.load(open('timeline.json'));L={l['tag']:l['t0'] for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']-.25;c=L['h3']-.2;d=L['h4']-.2;p=L['p1']-.3;f=L['m1']-.3;g=L['m2']-.3;r=L['r1']-.35;z=L['cta']-.3
H=dict(kind="hallway",capY=1462,cy=960)
A=dict(H,light='torch',k="MONDAY · 18:40",time="NO HALL LIGHT",walk=[.2,3.6,540,1250,.6,470,1640,1.05],ang=[-5,2,3,0],mood=dict(y=[[0,'nerv'],[3.0,'sideR']]),focus=[[0,560,1050,1.3],[b,520,1040,1.0]])
X(t0=0,cut=0,**A)
X(t0=b,**dict(H,light='fridge',k="TUESDAY · 18:40",time="FRIDGE LIGHT",walk=[0,1.9,660,1470,.8,450,1470,.8],ang=[6,1,-3,1],mood=dict(y=[[0,'nerv']]),focus=[[0,560,960,1.12],[c-b,480,1000,1.2]]))
X(t0=c,**dict(H,light='cake',k="WEDNESDAY · 18:40",time="CANDLE LIGHT",walk=[0,2.2,540,1260,.62,540,1580,.96],ang=[-3,0,2,2],mood=dict(y=[[0,'wow'],[1.4,'nerv']]),focus=[[0,540,860,1.35],[d-c,540,1000,1.05]]))
X(t0=d,**dict(H,light='tree',you=0,dev=[560,1620,1.0],k="THURSDAY · 18:41",time="DEV LIGHT",ang=[4,1,-4,0],mood=dict(d=[[0,'dead']]),focus=[[0,560,880,1.42],[p-d,560,1000,1.1]],say=[dict(t="We live in a cave now. 😐",at=.9,x=200,y=560,tail="r",fs=50)]))
X(t0=p,**dict(H,light='torch',walk=[-1,1,330,1660,1.05,330,1660,1.05],flick=[.5,1.1,1.7,2.3],k="THURSDAY · 18:41",time="SHOP: SHUT",ang=[3,1,-2,0],mood=dict(y=[[0,'sideL'],[1.4,'dead']]),focus=[[0,470,1000,1.2],[f-p,520,1040,1.05]],tag="CLICK. NOTHING. 🔦",tagAt=.6,tagY=520,tagX=200))
X(t0=f,kind="chat",cap=0,doormat=1,clock="18:41",day="THURSDAY · 18:41",ang=[-14,8,-5,5],head=dict(k="SAY IT ONCE · RIGHT THERE",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Remind me tomorrow at 17:30: buy a light bulb 💡",at=.45,tm="18:41"),dict(me=0,text="Got it! ✅<br>Tomorrow · 17:30<br>💡 Buy a light bulb",at=2.7,tm="18:41")])
X(t0=g,kind="lock",date="Friday, 15 January",time="17:30",gap=1.3,capY=1462,items=[["💡","#25d366","WhatsApp · Memopai","Buy a light bulb 💡","17:30"]],tag="17:42 · BULB BOUGHT ✓",tagAt=1.4,tagCol="#0f8f80",tagY=1345,tagX=200)
X(t0=r,**dict(H,light='on',clickAt=.45,walk=[-1,1,360,1660,1.0,360,1660,1.0],dev=[720,1630,.95],k="FRIDAY · 18:05",time="LIGHT ✓",stampOut=1.8,ang=[4,1,-3,0],mood=dict(y=[[0,'nerv'],[.5,'cheese']],d=[[0,'dead'],[.6,'cheese']]),focus=[[0,400,1000,1.3],[.6,520,980,1.1],[z-r,540,960,1.0]]))
X(t0=z,kind="end",leak=1,ps="P.S. Dev's keeping the lights. 🎄",psAt=1.2)
X(**dict(A,t0=2000,k=None,time=None,walk=[-1,1,470,1640,1.05,470,1640,1.05],mood=dict(y=[[0,'sideR']]),focus=[[0,540,1000,1.08]]))
X(**dict(H,t0=3000,light='on',clickAt=-1,walk=[-1,1,380,1660,1.0,380,1660,1.0],dev=[720,1630,.95],mood=dict(y=[[0,'cheese']],d=[[0,'cheese']]),focus=[[0,540,960,1.05]]))
X(**dict(H,t0=4000,light='tree',you=0,dev=[560,1620,1.0],mood=dict(d=[[0,'dead']]),focus=[[0,560,960,1.15]]))
json.dump(dict(theme="switch",cover=dict(k="MONDAY · 18:40",h="Hall light dead<br>since October?<br><em>Phone torch it is.</em>",size=84,y=250,t=2000.6),
 caps={'h1':"Dead since *October.*\nSo: *phone torch.*",'h2':"Tuesday: *the fridge.*",'h3':"Wednesday: *candles.*",'h4':"Thursday: *Dev.*",'p1':"You remember *here.*\nThe shop? *Shut.*",'m2':"17:30. *Ping.*\nYou buy the bulb.",'r1':"*Click.*\nA hallway again.",'cta':"Text *Memopai*\non WhatsApp."},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
