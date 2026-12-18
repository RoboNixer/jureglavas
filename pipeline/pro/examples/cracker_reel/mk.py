import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
a2=D('h2',.25);b=D('h3',.3)
X(t0=0,kind="crackpull",cut=0,capY=1462,cy=985,k="IF YOU FORGET",time="25 DEC",bangAt=2.85,crownAt=3.15,ang=[-4,1,3,0],
 mood=dict(y=[[0,'nerv'],[3.0,'dead']],g=[[0,'cheese']],k=[[0,'wow'],[2.5,'cheese']]),
 say=[dict(t="BANG!!",at=2.45,out=a2-.1,x=720,y=640,tail="r",fs=60)],
 focus=[[0,540,790,1.55],[1.4,540,830,1.25],[3.3,540,950,.95],[a2,540,960,.95]])
X(t0=a2,kind="crackpull",capY=1462,cy=985,k="IF YOU FORGET",time="25 DEC",crownAt=-.5,ang=[3,1,-3,0],
 mood=dict(y=[[0,'dead']],g=[[0,'cheese']],k=[[0,'cheese']]),
 say=[dict(t="Pull harder,<br>Grandad!",at=1.3,out=b-a2-.1,x=560,y=600,tail="r",fs=50)],
 focus=[[0,300,860,1.45],[1.2,330,860,1.4],[2.2,720,880,1.4],[b-a2,560,940,1.05]])
c=D('s1',.3)
X(t0=b,kind="stamp",atm="dawn",obj="calendar",dayname="SATURDAY",daynum="19",month="DECEMBER",k="TOMORROW",time="LAST SATURDAY",capY=1300)
T1="Tomorrow at 10, remind me: buy Christmas crackers 🎄"
MS=dict(me=1,text=T1,at=.5,tm="22:00")
X(t0=c,kind="chat",gift=1,cap=0,leak=1,clock="22:00",day="TODAY",ang=[18,10,6,6],head=dict(k="TONIGHT, 22:00",h="Tell Memopai.",s="it’s a WhatsApp chat that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="22:00")])
d2=round(c+2.3,3)
X(t0=d2,kind="chat",gift=1,cap=0,clock="22:00",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="SAT 19 DEC",h="Got it! ✅",s="now you can forget it",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Sat 19 Dec · 10:00<br>🎄 Buy Christmas crackers",at=.2,tm="22:00")])
f=D('s2',.3);g=D('s3',.35)
X(t0=f,kind="crackshelf",capY=1462,cy=985,have=[1,2,5,6,9,10],gone=[[1,.5],[9,.85],[5,1.2],[10,1.55],[2,1.85]],take=6,takeAt=1.95,ang=[-3,1,3,0],
 tag="GOT THEM ✓",tagAt=2.6,tagCol="#1f8a5a",tagY=1180,
 pings=[dict(time="10:00",t="🎄 Buy Christmas crackers",at=.25,out=1.9,y=300)],
 focus=[[0,540,820,.98],[1.6,620,800,1.12],[g-f,660,790,1.18]])
e=D('cta',.4)
X(t0=g,kind="crackpull",ok=1,capY=1462,cy=985,k="CHRISTMAS DAY",time="13:00",bangAt=2.1,ang=[-3,1,3,0],
 mood=dict(y=[[0,'cheese'],[2.2,'wow']],g=[[0,'cheese'],[2.2,'wow'],[3.0,'cheese']],k=[[0,'cheese']]),
 say=[dict(t="I win! 👑",at=3.0,out=e-g,x=120,y=600,tail="l",fs=56)],
 focus=[[0,400,860,1.5],[1.9,400,870,1.35],[3.0,500,940,1.0],[e-g,540,960,.95]])
X(t0=e,kind="end",leak=1,ps="P.S. Grandad won. Again. 👑",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="crackpull",cy=1190,ang=[0,0,0,0],crownAt=None,mood=dict(y=[[0,'nerv']],g=[[0,'cheese']],k=[[0,'wow']]),focus=[[0,540,860,1.18]])
json.dump(dict(theme="snap",cover=dict(k="FORGOT IT FRIDAY",h="You forgot the crackers.<br><em>So you’re the cracker.</em>",size=96,y=262,t=2000.9),
 caps=dict(h1="You forgot the crackers.\n*So you’re the cracker.*",h2="Grandad’s pulling one arm.\n*Your son, the other.*",h3="Tomorrow: the last\n*Saturday before Christmas.*",s2="10 o’clock, it pings.\n*You grab a box.*",s3="Christmas Day.\n*Real crackers.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
