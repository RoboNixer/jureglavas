import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="sledhill",mode="lamp",cut=0,capY=1462,cy=1000,k="TODAY, IF YOU FORGET",time="17:30",flick=[2.9],
 mood=dict(d=[[0,'nerv'],[3.6,'dead'],[4.6,'nerv']],m=[[0,'cheese']]),ang=[-5,1,4,0],
 say=[dict(t="Left a bit, lamp! 👉",at=2.5,out=b-.1,x=390,y=505,tail="r",fs=50)],
 focus=[[0,560,930,1.62],[1.5,560,930,1.5],[3.0,540,960,1.0],[b,540,960,1.08]])
c=D('s1',.3);d=c-b
X(t0=b,kind="sledporch",mode="wait",capY=1462,cy=960,k="STILL LIGHT",time="15:45",
 leaves=[[0,"15:45","STILL LIGHT"],[1.0,"16:10","STILL LIGHT-ISH"],[1.9,"16:35","SUN’S GONE"],[2.75,"17:00","TOO LATE"]],
 sky=[0,2,.5,2.6],pile=[0,1,.6,2.8],mood=dict(m=[[0,'cheese'],[1.0,'sideL'],[2.0,'sideL'],[2.75,'dead']]),
 say=[dict(t="5 more minutes!",at=.25,out=.95,x=196,y=520,fs=46),dict(t="5 more minutes!",at=1.1,out=1.85,x=230,y=520,fs=46),dict(t="5 more minutes!",at=2.0,x=500,y=540,fs=46)],
 ang=[4,1,-3,0],focus=[[0,470,930,1.06],[2.0,440,960,1.1],[d,400,1010,1.18]])
e=D('s2',.35);m=e-c
MSG="At 14:30, remind me: sledging with Mia, before dark 🛷"
X(t0=c,kind="chat",sled=1,cap=0,leak=1,clock="08:02",day="TODAY",ang=[16,9,4,4],
 head=dict(k="NOW · MON 21 DEC",h="Text Memopai.",s="like a friend. No app, no alarm to set.",at=.1),
 msgs=[dict(me=1,text=MSG,at=.45,tm="08:02"),dict(me=0,text="Got it! ✅<br>Today · 14:30<br>🛷 Sledging with Mia",at=1.9,tm="08:02")])
f=D('s3',.3)
X(t0=e,kind="sledporch",mode="go",capY=1462,cy=960,shutAt=1.55,doorAt=2.15,mood=dict(m=[[0,'cheese'],[.3,'wow'],[1.5,'cheese']],w=[[0,'sideL'],[.5,'wow']]),
 pings=[dict(time="14:30",t="🛷 Sledging with Mia, before dark",at=.1,out=1.9,y=300)],
 ang=[-4,1,3,0],focus=[[0,460,900,1.05],[1.4,430,860,1.22],[2.6,560,980,1.06],[f-e,580,1010,1.1]])
g=D('cta',.35)
X(t0=f,kind="sledhill",mode="day",capY=1462,cy=1000,k="SAME HILL",time="15:00",manAt=.9,stampOut=2.4,
 ang=[5,1,-4,0],focus=[[0,560,900,1.45],[1.3,540,960,1.0],[2.7,560,980,1.0],[g-f,680,1060,1.25]])
X(t0=g,kind="end",leak=1,ps="P.S. Snowman: thrilled. ⛄",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="sledhill",mode="lamp",cy=1090,ang=[0,0,0,0],focus=[[0,560,900,1.13]],mood=dict(d=[[0,'nerv']]))
json.dump(dict(theme="lampshade",cover=dict(k="SHORTEST DAY · MON 21 DEC",h="Sledging after dark.<br><em>You’re the headlight.</em>",size=74,y=290,t=2000.9),
 caps=dict(h1="Shortest day of the year.\n*You’re the headlight.*",h2="“Five more minutes.” x3\n*The sun won’t wait.*",s2="14:30. Ping.\n*Laptop shut. Boots on.*",s3="Same hill, actual daylight.\n*The lamp? New job.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
