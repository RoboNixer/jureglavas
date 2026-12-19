import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
a2=D('h2',.25);b=D('h3',.3);c=D('s1',.3)
X(t0=0,kind="spare",mode="flam",capY=1462,cy=985,k="IF YOU FORGET",time="TONIGHT 23:00",ang=[-4,1,3,0],
 mood=dict(g=[[0,'sideL'],[2.2,'dead']],y=[[0,'nerv']]),
 say=[dict(t="It's very...<br>bouncy, dear.",at=2.3,out=a2-.1,x=430,y=560,tail="l",fs=50)],
 focus=[[0,640,760,1.6],[1.5,640,820,1.3],[3.2,560,940,.98],[a2,540,960,.96]])
X(t0=a2,kind="spare",mode="flam",capY=1462,cy=985,k="IF YOU FORGET",time="TONIGHT 23:00",ang=[3,1,-3,0],
 mood=dict(g=[[0,'sideL']],y=[[0,'nerv']]),tag="FLAT SINCE AUGUST",tagAt=1.0,tagY=1140,tagX=380,
 focus=[[0,330,1110,1.35],[1.6,320,1140,1.4],[b-a2,420,1080,1.12]])
X(t0=b,kind="stamp",atm="dawn",obj="calendar",dayname="SATURDAY",daynum="19",month="DECEMBER",k="TODAY",time="GRAN ARRIVES 18:00",capY=1300)
T1="At 10, remind me: blow up the air bed for Gran 🛏️"
MS=dict(me=1,text=T1,at=.5,tm="08:02")
X(t0=c,kind="chat",knit=1,cap=0,leak=1,clock="08:02",day="TODAY",ang=[18,10,6,6],head=dict(k="SAT 19 DEC · 08:02",h="Text Memopai.",s="a chat in WhatsApp that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="08:02")])
d2=round(c+2.6,3)
X(t0=d2,kind="chat",knit=1,cap=0,clock="08:02",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="NO APP",h="Got it! ✅",s="now you can forget it",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Sat 19 Dec · 10:00<br>🛏️ Blow up the air bed for Gran",at=.2,tm="08:02")])
f=D('s2',.3);g=D('s3',.35);e=D('cta',.4)
X(t0=f,kind="spare",mode="day",capY=1462,cy=985,infl=[0,1,.4,1.6],patchAt=2.6,ang=[-3,1,3,0],
 mood=dict(y=[[0,'nerv'],[2.8,'cheese']]),
 tag="STAYS FIRM ✓",tagAt=3.1,tagCol="#1f8a5a",tagY=1140,tagX=300,
 pings=[dict(time="10:00",t="🛏️ Blow up the air bed for Gran",at=.15,out=1.9,y=300)],
 focus=[[0,540,900,1.0],[2.0,520,1000,1.1],[g-f,540,1030,1.15]])
X(t0=g,kind="spare",mode="ok",capY=1462,cy=985,k="TONIGHT",time="23:00",ang=[-3,1,3,0],
 focus=[[0,520,1080,1.45],[2.0,600,1060,1.2],[3.0,700,1060,1.3],[e-g,720,1050,1.32]])
X(t0=e,kind="end",leak=1,ps="P.S. The dog won't give it back. 🦩",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="spare",mode="flam",cy=1190,ang=[0,0,0,0],mood=dict(g=[[0,'sideL']],y=[[0,'nerv']]),focus=[[0,600,880,1.12]])
json.dump(dict(theme="float",cover=dict(k="IF YOU FORGET",h="Gran’s bed is<br><em>a pool flamingo.</em>",size=100,y=262,t=2000.9),
 caps=dict(h1="Gran’s staying for Christmas.\n*Her bed: a pool flamingo.*",h2="A hole since summer.\n*“I’ll check it.”*",h3="She gets here\n*tonight.*",s2="10:00, it pings.\n*One patch. Firm.*",s3="Tonight: a real bed.\n*The flamingo? The dog’s.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
