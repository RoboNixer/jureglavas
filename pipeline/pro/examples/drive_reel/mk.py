import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
X(t0=0,kind="backseat",cut=0,capY=1462,cy=985,k="IF YOU FORGET · 24 DEC",time="Gran’s: 4 hrs",mode='tv',ch=[[0,1]],ang=[-4,1,4,0],
 mood=dict(y=[[0,'cheese'],[3.6,'nerv']],k1=[[0,'dead']],k2=[[0,'sideL'],[2.6,'dead']]),
 say=[dict(t="Boring. 😐",at=3.1,out=b-.1,x=560,y=1180,tail="r",fs=54)],
 focus=[[0,540,860,1.6],[1.0,540,880,1.45],[2.5,540,1000,.95],[b,540,1010,.97]])
c=D('h3',.3);n=c-b
X(t0=b,kind="tabhall",capY=1462,cy=985,k="MONDAY",time="23:00",mode='later',days=[[0,'MONDAY','23:00'],[1.15,'TUESDAY','23:00'],[2.3,'WEDNESDAY','23:00']],
 bags=[[.35,'#e8306e'],[1.5,'#ffb02e'],[2.65,'#3fa7f5']],bat=[[0,31],[1.15,18],[2.3,9]],ang=[4,1,-3,0],
 say=[dict(t="Tonight 👍",at=d+.25,out=d+.9,x=170,y=560,tail="l",fs=56) for d in [0,1.15,2.3]],
 focus=[[0,470,960,1.08],[n,560,1050,.94]])
d=D('s1',.25);n2=d-c
X(t0=c,kind="backseat",capY=1462,cy=985,k="IF YOU FORGET · 24 DEC",time="Gran’s: 2 hrs",mode='tv',press=[.75,1.75,2.7],ch=[[0,1],[1.05,2],[2.05,3],[3.0,4]],ang=[3,1,-3,0],
 mood=dict(k1=[[0,'sideR']],k2=[[0,'dead']]),
 focus=[[0,430,880,1.35],[n2,460,910,1.25]])
T1="On Wednesday at 8pm, remind me: download the kids’ films + charge the tablet 🎬"
MS=dict(me=1,text=T1,at=.5,tm="11:40")
X(t0=d,kind="chat",cab=1,cap=0,leak=1,clock="11:40",day="TODAY",ang=[18,10,6,6],head=dict(k="TODAY · SAT 19 DEC",h="Text Memopai.",s="like you’d text a friend",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="11:40")])
d2=round(d+2.6,3);X(t0=d2,kind="chat",cab=1,cap=0,clock="11:40",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="IT’S A WHATSAPP CHAT",h="Got it! ✅",s="no app to download",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Wed 23 Dec · 20:00<br>🎬 Films + charge the tablet",at=.2,tm="11:40")])
f=D('s2',.3);g=D('s3',.35)
X(t0=f,kind="tabhall",capY=1462,cy=985,k="WEDNESDAY",time="20:00",mode='ping',plugAt=1.4,dl=[1.9,1.5],ang=[-3,1,3,0],
 pings=[dict(time="20:00",t="🎬 Download the films + charge the tablet",at=.25,out=1.6,y=470)],tag="READY ✓",tagAt=3.6,tagCol="#1f9d55",tagY=560,
 focus=[[0,470,960,1.15],[g-f,430,930,1.3]])
e=D('cta',.4)
X(t0=g,kind="backseat",capY=1462,cy=985,k="CHRISTMAS EVE",time="Gran’s: 4 hrs",mode='films',ok=1,press=[4.3],ang=[4,1,-4,0],
 mood=dict(k1=[[0,'cheese']],k2=[[0,'cheese']]),
 say=[dict(t="Best drive ever! 🎬",at=.9,out=3.4,x=360,y=1150,tail="r",fs=54)],
 focus=[[0,540,870,1.45],[1.2,540,900,1.3],[2.8,540,1000,.95],[e-g,540,1010,.97]])
X(t0=e,kind="end",leak=1,ps="P.S. He still presses your nose. 👃",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="backseat",cy=985,ang=[0,0,0,0],mode='tv',ch=[[0,1]],mood=dict(y=[[0,'cheese']],k1=[[0,'dead']],k2=[[0,'dead']]),focus=[[0,540,1060,.9]])
json.dump(dict(theme="motorway",cover=dict(k="CHRISTMAS EVE · NO FILMS",h="You forgot the films.<br><em>So you’re the TV.</em>",size=100,y=262,t=2000.9),
 caps=dict(h1="You forgot the films.\n*So you’re the TV.*",h2="Every night: *“tonight.”*\nThen you packed. Zzz.",h3="He’s pressing your nose.\n*He’s changing the channel.*",s2="Wednesday, 20:00. Ping.\n*Films + charging.*",s3="Same car. They watch films.\n*You get a nap.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
