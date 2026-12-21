import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.25;h=L['h3']['t0']-.12;d=L['m1']['t0']-.25;e=L['m2']['t0']-.3;f=L['r1']['t0']-.25;g=L['cta']['t0']-.3
A=dict(kind="funrun",mode="race",cut=0,capY=1452,cy=960,ang=[-4,2,4,0],k="IF YOU FORGET TO TRAIN",time="10K · SUN 14 MARCH",yp=[[0,560,1410,.78],[b,585,1400,.76]],
 gran=[[0,300,1150,.44],[1.6,285,1240,.56],[3.9,275,1490,.82],[b,270,1500,.84]],tort=[[0,880,1000,.2],[2.6,880,1130,.36],[b,890,1420,.68]],
 mood=dict(y=[[0,'nerv'],[2.9,'sideR'],[3.9,'dead']],g=[[0,'cheese']]),say=[dict(t="Morning, love! ☕",at=3.0,x=150,y=478,tail="l",fs=52)],
 focus=[[0,505,860,1.62],[1.5,500,880,1.54],[2.9,540,960,1.0],[b,540,960,1.05]])
X(t0=0,**A)
X(t0=b,kind="postcard54",capY=1470,cy=960,ang=[5,1,-5,1],outAt=1.5,yr=[1912,1967,2.75,.95],inAt=3.1,tapeAt=4.05,src="🏅 Guinness World Records",srcAt=3.2,focus=[[0,540,980,1.1],[h-b,540,960,.98]],
 tag="54 YEARS, 246 DAYS",tagAt=4.1,tagCol="#e8441a",tagY=640,tagX=430)
X(t0=h,kind="funrun",mode="race",capY=1452,cy=960,ang=[4,0,-3,0],yp=[[0,540,1440,.84],[2,540,1470,.88]],gran=[[0,-400,1000,.3]],vx=700,mood=dict(y=[[0,'wow'],[.7,'nerv']]),focus=[[0,540,800,1.35],[1.4,540,790,1.6]],
 k="TODAY · MON 21 DEC",time="12 weeks left")
X(t0=d,kind="chat",cap=0,lane=1,clock="18:05",day="TODAY · MONDAY 21 DECEMBER",ang=[-14,8,-5,5],head=dict(k="NO NEW APP",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every Tuesday at 18:00, remind me: go for a run 🏃",at=.35,tm="18:05"),dict(me=0,text="Got it! ✅<br>Every Tuesday · 18:00<br>🏃 Go for a run",at=1.5,tm="18:05"),
 dict(me=1,text="And every Sunday at 5: call Gran ❤️",at=2.35,tm="18:06")])
D=f-e;ts=[.35+i*(D-1.0)/11 for i in range(12)]
X(t0=e,kind="funrun",mode="train",capY=1452,cy=960,ang=[-4,1,4,0],yp=[[0,540,1430,.6],[D,540,1445,.7]],fit=[0,1,.3,D-.9],leaves=[[0,"Tuesday 1 of 12","EVERY TUESDAY · 18:00"]]+[[round(ts[i],2),f"Tuesday {i+1} of 12"] for i in range(1,12)],k="EVERY TUESDAY · 18:00",time="Tuesday 1 of 12",
 pings=[dict(t="Go for a run 🏃",time="18:00",at=.12,y=500)],mood=dict(y=[[0,'dead'],[.8,'nerv'],[1.6,'cheese']]),focus=[[0,540,980,1.12],[D,540,960,1.0]])
X(t0=f,kind="funrun",mode="win",capY=1452,cy=960,ang=[4,1,-4,0],v=.75,k="WITH Memopai",time="SUN 14 MARCH ✓",stampOut=1.7,archDur=2.0,breakAt=2.0,
 yp=[[0,740,1330,.68],[1.7,735,1370,.74],[g-f,740,1400,.78]],gran=[[0,340,1360,.72],[1.8,345,1460,.8],[g-f,345,1480,.81]],mood=dict(y=[[0,'cheese'],[2.7,'sideL']],g=[[0,'cheese']]),
 say=[dict(t="Tea? ☕",at=2.75,x=180,y=452,tail="l",fs=54)],focus=[[0,540,900,1.18],[1.8,540,960,1.0],[g-f,540,930,1.06]])
X(t0=g,kind="end",leak=1,ps="P.S. The 54-year record is safe.",psAt=1.4)
X(**dict(A,t0=2000,say=[],k=None,time=None,mood=dict(y=[[0,'dead']],g=[[0,'cheese']]),yp=[[0,650,1520,.76]],gran=[[0,320,1545,.82]],tort=[[0,905,1450,.5]],vx=700,focus=[[0,540,1000,1.04]]))
json.dump(dict(theme="bib",cover=dict(k="YOU FORGOT TO TRAIN",h="Gran's just<br><em>overtaken you.</em>",size=92,y=250,t=2000.6),
 caps={'h1':"Forgot to train for a *10K?*\nGran's *overtaking* you.",'h2':"Went home *mid-race.*\nFinished *54 years* later.",'h3':"You've got *till March.*",'m2':"It pings. *You run.*",'r1':"Gran still wins...\n*but only just.*",'cta':"Keep meaning to start?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
