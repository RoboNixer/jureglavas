import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
T=lambda k,d=.25:L[k]['t0']-d
b,c,d,f,g,r,z=T('h2'),T('h3'),T('h4'),T('m1',.3),T('m2',.3),T('r1',.3),T('cta',.3)
FR=dict(kind="cinema",capY=1462,cy=960)
A=dict(FR,k="CHRISTMAS EVE",time="ROW A · 18:00",ang=[-3,3,3,0],mood=dict(y=[[0,'wow']],k=[[0,'wow'],[2.2,'nerv']],g=[[0,'nerv']]),
 focus=[[0,540,1000,1.75],[1.3,540,1030,1.55],[b-.2,540,1080,1.0]])
X(t0=0,cut=0,**A)
X(t0=b,**dict(FR,mode="scr",k=None,time=None,sniff=[.9,1.9],ang=[0,-4,0,3],focus=[[0,560,1400,1.2],[1.2,560,1000,1.15],[c-b,540,780,1.28]]))
X(t0=c,kind="lock",date="Saturday, 19 December",time="23:47",gap=.75,capY=1462,
 items=[["🎬","#c0392b","Plaza Cinema","Christmas Eve: row A left 😬","23:47"]],
 tag="ROW A · SEATS 1-3",tagAt=2.6,tagCol="#c0392b",tagY=1330,tagX=240)
X(t0=d,**dict(FR,k="CHRISTMAS EVE",time="18:40 · STILL UP",ang=[4,2,-2,0],mood=dict(g=[[0,'dead']],y=[[0,'wow']],k=[[0,'nerv']]),focus=[[0,790,1050,1.62],[f-d,770,1060,1.4]]))
X(t0=f,kind="chat",cap=0,cine=1,clock="21:12",day="⏪ REWIND · MON 30 NOV",ang=[-14,8,-5,5],
 head=dict(k="1 SAY IT · 2 IT PINGS · 3 YOU BOOK",h="One voice note.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="1 December at 9, remind me: book the Christmas film 🎬",at=.6,tm="21:12"),dict(me=0,text="Got it! ✅<br>Tue 1 Dec · 09:00<br>🎬 Book the Christmas film",at=2.6,tm="21:12")])
X(t0=g,kind="lock",date="Tuesday, 1 December",time="09:00",gap=1.2,capY=1462,items=[["🎬","#25d366","WhatsApp · Memopai","Book the Christmas film 🎬","09:00"]],
 tag="09:02 · ROW F ✓ YOU BOOKED",tagAt=1.7,tagCol="#0f8f80",tagY=1330,tagX=210)
X(t0=r,**dict(FR,ok=1,k="CHRISTMAS EVE",time="ROW F · 18:00 ✓",stampOut=2.2,ang=[3,2,-3,0],mood=dict(y=[[0,'cheese']],k=[[0,'cheese']],s1=[[0,'nerv']],s2=[[0,'wow']]),
 focus=[[0,540,700,1.85],[1.0,540,720,1.6],[z-r,540,880,1.08]]))
X(t0=z,kind="end",leak=1,ps="P.S. Grandad slept through it. 😴",psAt=1.4)
X(**dict(A,t0=2000,k=None,time=None,focus=[[0,540,1040,1.22]]))
json.dump(dict(theme="hotel",cover=dict(k="CHRISTMAS EVE · ROW A",h="You forgot to book.<br><em>So: the front row.</em>",size=84,y=250,t=2000.6),
 caps={'h1':"You forgot to *book the film.*\nSo: the *front row.*",'h2':"Straight up...\na reindeer's *nostril.*",'h3':"Every night in bed:\n'I'll book *tomorrow.*'",'h4':"Grandad's neck:\n*stuck since the adverts.*",'m2':"Sale day, 09:00. *Ping.*\nYou book *row F.*",'r1':"Same film. Middle row.\n*The whole reindeer.*",'cta':"Book it on time.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
