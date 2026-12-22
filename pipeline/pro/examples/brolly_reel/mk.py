import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.25;c=L['h3']['t0']-.2;d=c+1.45;e=L['h4']['t0']-.2;f=L['m1']['t0']-.3;g=L['m2']['t0']-.3;r=L['r1']['t0']-.3;z=L['cta']['t0']-.3
BS=dict(kind="busstop",capY=1462,cy=960,k="IT RAINS ALL WEEK",mood=dict(y=[[0,'nerv']],l=[[0,'wow']]))
A=dict(BS,hats=[[-1,'pizza']],time="MON · 07:52",ang=[-4,2,3,0],focus=[[0,470,860,1.42],[1.6,460,900,1.2],[b,500,960,1.04]])
X(t0=0,cut=0,**A)
X(t0=b,**dict(BS,hats=[[-1,'pizza']],time="MON · 07:52",cars=[.35],ang=[5,1,-3,1],stampOut=99,mood=dict(y=[[0,'nerv'],[.6,'dead']],l=[[0,'wow']]),focus=[[0,540,980,.98],[c-b,500,920,1.12]]))
X(t0=c,**dict(BS,hats=[[-1,'lamp']],time="TUE · 07:52",ang=[-5,0,-1,2],focus=[[0,420,820,1.38],[d-c,440,860,1.26]]))
X(t0=d,**dict(BS,hats=[[-1,'colander']],time="WED · 07:52",ang=[3,2,6,0],mood=dict(y=[[0,'dead']],l=[[0,'wow']]),focus=[[0,450,840,1.55],[e-d,450,860,1.42]]))
X(t0=e,**dict(BS,hats=[[-1,'dog']],time="THU · 07:52",ang=[-3,1,3,1],cars=[1.6],mood=dict(y=[[0,'nerv']],l=[[0,'wow']]),focus=[[0,470,880,1.3],[f-e,520,960,1.0]]))
X(t0=f,kind="chat",cap=0,suds=1,clock="21:40",day="SUNDAY NIGHT · 21:40",ang=[-14,8,-5,5],head=dict(k="ONE SENTENCE · NO ALARM MENUS",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every weekday at 7:30, remind me: take the umbrella ☔",at=.45,tm="21:40"),dict(me=0,text="Got it! ✅<br>Mon–Fri · 07:30<br>☔ Take the umbrella",at=2.2,tm="21:40")])
X(t0=g,kind="lock",date="Monday, 28 December",time="07:30",gap=1.3,capY=1462,items=[["☔","#25d366","WhatsApp · Memopai","Take the umbrella ☔","07:30"]],tag="07:31 · UMBRELLA ✓",tagAt=1.6,tagCol="#0f8f80",tagY=1345,tagX=230)
X(t0=r,**dict(BS,ok=1,hats=[[-1,'brolly']],k="NEXT MONDAY",time="07:52 · DRY ✓",cars=[.9],stampOut=2.2,ang=[4,1,-4,0],mood=dict(y=[[0,'cheese']],l=[[0,'wow'],[1.2,'cheese']]),focus=[[0,470,900,1.25],[z-r,520,960,1.0]]))
X(t0=z,kind="end",leak=1,ps="P.S. The dog's still sulking. 🐶",psAt=1.4)
X(**dict(A,t0=2000,k=None,time=None,focus=[[0,470,900,1.12]]))
json.dump(dict(theme="led",cover=dict(k="IT RAINS ALL WEEK",h="Umbrella at home?<br><em>So: a pizza box.</em>",size=88,y=250,t=2000.6,board=1),
 caps={'h1':"It rains *all week.*\nUmbrella? *At home.*",'h2':"Monday:\na *pizza box.*",'h3':"Tuesday: a *lampshade.*\nWednesday: a *colander.*",'h4':"Thursday: the *dog's bed.*\nDog included.",'m2':"07:30. *Ping.*\nYou grab it.",'r1':"Same bus stop.\n*Dry socks.*",'cta':"Stay dry.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
