import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.25;c=L['h3']['t0']-.2;d=c+1.9;f=L['m1']['t0']-.3;g=L['m2']['t0']-.3;r=L['r1']['t0']-.3;z=L['cta']['t0']-.3
SP=dict(kind="spin",capY=1462,cy=960,k="MONDAY · SPIN CLASS",mood=dict(y=[[0,'nerv']],i=[[0,'sideL']]))
A=dict(SP,fits=[[-1,'suit']],time="08:05",ang=[-5,2,3,0],focus=[[0,520,800,1.5],[1.5,500,900,1.22],[b,540,960,1.04]],say=[dict(t="Nice tie. 🙃",at=1.7,x=430,y=560,tail="r",fs=54)])
X(t0=0,cut=0,**A)
X(t0=b,**dict(SP,fits=[[-1,'suit']],time="08:05",ang=[6,1,-3,1],stampOut=99,mood=dict(y=[[0,'nerv'],[.9,'dead']],i=[[0,'sideL']]),focus=[[0,820,560,1.35],[1.0,700,760,1.1],[c-b,520,900,1.15]],tag="DRESS CODE ✗",tagAt=.6,tagY=600,tagX=150))
X(t0=c,**dict(SP,fits=[[-1,'xmas']],k="NEXT MONDAY",time="08:05",ang=[-4,0,-1,2],mood=dict(y=[[0,'nerv']],i=[[0,'wow']]),focus=[[0,500,820,1.42],[d-c,500,860,1.28]]))
X(t0=d,**dict(SP,fits=[[-1,'dino']],k="THE MONDAY AFTER",time="08:05",ang=[3,2,6,0],mood=dict(y=[[0,'dead']],i=[[0,'wow'],[.8,'dead']]),focus=[[0,470,780,1.55],[f-d,520,920,1.1]]))
X(t0=f,kind="chat",cap=0,clock="21:40",day="SUNDAY NIGHT · 21:40",ang=[-14,8,-5,5],head=dict(k="SAY IT ONCE · EVERY MONDAY",h="Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every Monday at 7, remind me: gym bag in the car 🎒",at=.45,tm="21:40"),dict(me=0,text="Got it! ✅<br>Every Monday · 07:00<br>🎒 Gym bag in the car",at=2.2,tm="21:40")])
X(t0=g,kind="lock",date="Monday, 4 January",time="07:00",gap=1.3,capY=1462,items=[["🎒","#25d366","WhatsApp · Memopai","Gym bag in the car 🎒","07:00"]],tag="07:01 · BAG IN THE CAR ✓",tagAt=1.6,tagCol="#0f8f80",tagY=1345,tagX=200)
X(t0=r,**dict(SP,ok=1,fits=[[-1,'kit']],k="NEXT MONDAY",time="08:05 · RIGHT KIT ✓",stampOut=2.0,ang=[4,1,-4,0],mood=dict(y=[[0,'cheese']],i=[[0,'cheese']]),focus=[[0,500,840,1.3],[z-r,540,960,1.02]]))
X(t0=z,kind="end",leak=1,ps="P.S. The suit's retired. 👔",psAt=1.2)
X(**dict(A,t0=2000,k=None,time=None,say=[],focus=[[0,540,900,1.12]]))
X(**dict(SP,t0=3000,ok=1,fits=[[-1,'kit']],k=None,time=None,mood=dict(y=[[0,'cheese']],i=[[0,'cheese']]),focus=[[0,540,900,1.12]]))
json.dump(dict(theme="neon",cover=dict(k="MONDAY · SPIN CLASS",h="Gym bag at home?<br><em>So: spin in your suit.</em>",size=88,y=250,t=2000.6,board=1),
 caps={'h1':"Forgot your *gym bag?*\nSpin in your *suit.*",'h2':"Everyone: *shorts.*\nYou: *a tie.*",'h3':"Next Monday: *the jumper.*\nThen: *a dinosaur.*",'m2':"07:00. *Ping.*\nYou grab the bag.",'r1':"Same class.\n*Actual shorts.*",'cta':"Text *Memopai*\non WhatsApp."},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
