import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Family 🎄",sub="Mum, Grandad, Ana, You +31",av="👨‍👩‍👧")
GD="#c8102e";MUM="#b03ad8"
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
gang=[['pink',330,1010,.21,'#ff4fa3'],['moss',752,1014,.21,'#1f8f6a'],['red',190,1150,.40,'#ffb02e'],['dave',892,1156,.41,'#ff7a1a']]
A=dict(kind="bikeroad",mode="gang",cut=0,capY=1452,cy=960,ang=[-5,2,5,0],k="IF YOU FORGET",time="WED 23 DEC · 16:20",gang=gang,my=1410,ms=.78,
 mood=dict(g=[[0,'cheese'],[2.5,'wow'],[3.0,'cheese']]),say=[dict(t="WOOO! 🤘",at=2.4,x=620,y=500,tail="l",fs=54)],
 focus=[[0,540,800,1.95],[1.5,540,820,1.75],[3.0,540,960,1.0],[b,540,960,1.06]])
X(t0=0,**A)
m0=[dict(date="Wednesday",at=-1),dict(who="Grandad",col=GD,text="I'm at the station 🙂",at=-1,tm="14:20"),dict(me=1,text="5 minutes! 👍",at=.35,typ=0,tm="14:21"),
 dict(who="Grandad",col=GD,text="Getting cold 🙂",at=.95,typ=0,tm="15:30"),dict(who="Grandad",col=GD,img=dict(kind='gdlift'),text="Got a lift! 🏍️",at=1.5,typ=0,tm="16:20")]
X(t0=b,kind="thread",cap=0,atm="roadsun",group=G,k="THE FAMILY CHAT",time='You: <em>“5 minutes!”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(m,at=-1) for m in m0]+[dict(date="Grandad is now <b>THUNDER ⚡</b>",at=.15),dict(who="Mum",col=MUM,text="Who is Thunder?? 😳",at=.75,typ=0,tm="16:22"),
 dict(who="THUNDER ⚡",col=GD,text="Me.",at=1.75,typ=0,tm="16:22",rx="😂 27",rxAt=2.3)]
X(t0=c,kind="thread",cut=0,cap=0,atm="roadsun",group=G,k="16:22",time='He changed <em>his name.</em>',ang=[3,2,-4,1],zoomAt=1.7,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,moto=1,clock="18:05",day="TODAY · MONDAY 21 DECEMBER",ang=[-18,10,-6,6],head=dict(k="NO NEW APP",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Wednesday at 2, remind me: pick up Grandad at the station 🚉",at=.6,tm="18:05"),dict(me=0,text="Got it! ✅<br>Wed 23 Dec · 14:00<br>🚉 Pick up Grandad",at=2.7,tm="18:05")])
X(t0=e,kind="lock",date="Wednesday, 23 December",time="14:00",gap=1.5,capY=1455,items=[["🚉","#25d366","Memopai","Pick up Grandad at the station 🚉","14:00"],["🙂",GD,"Grandad","Is that your car? 🙂","14:20"]],
 tag="GRANDAD: PICKED UP ✓",tagAt=2.0,tagCol="#0f8f80",tagY=1345,tagX=230)
P=dict(kind="bikeroad",mode="car",capY=1452,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="WED 23 DEC · 14:30 ✓",stampOut=1.5,mx=610,my=1370,ms=.82,passAt=.2,passGap=.72,
 gang=[['dave',250,0,0,'#ff7a1a'],['pink',250,0,0,'#ff4fa3'],['moss',250,0,0,'#1f8f6a'],['red',250,0,0,'#ffb02e']],mood=dict(g=[[0,'cheese'],[1.0,'sideL']],y=[[0,'cheese'],[2.3,'sideL']]),
 say=[dict(t="Ooh. Nice bikes. 👀",at=1.5,x=250,y=500,tail="l",fs=52)],focus=[[0,540,980,1.18],[g-f,540,960,1.0]])
X(t0=f,**P)
X(t0=g,kind="end",leak=1,ps="P.S. He still wants the jacket. 🏍️",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,mood=dict(g=[[0,'cheese']]),focus=[[0,540,1010,1.12]],my=1530))
json.dump(dict(theme="moto",cover=dict(k="YOU FORGOT TO PICK HIM UP",h="Grandad's joined<br><em>a biker gang.</em>",size=88,y=250,t=2000.6),
 caps={'h1':"You forgot *Grandad.*\nHe's joined *a biker gang.*",'m2':"14:00. *Ping.*\nYou get in the car.",'r1':"Same road. Warm seat.\n*No Thunder... yet.*",'cta':"Somebody to pick up?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
