import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
X(t0=0,kind="karaoke",cut=0,capY=1462,cy=960,k="GRAN’S BIRTHDAY",time="22:40",ring=[0,99],pose="sing",
 lyr=[[0,"I’ll call you","ba-a-ack ♪","SONG 6"]],mood=dict(y=[[0,'wow']]),ang=[-4,1,4,0],
 focus=[[0,540,880,1.9],[1.0,540,890,1.75],[2.6,540,900,1.0],[b,540,905,.97]])
c=D('h3',.3);n=c-b
LY=[["One song","then I call ♪","SONG 1"],["Okay, one","more song ♪","SONG 2"],["Last one,","promise ♪","SONG 3"],["Gran can","wait ♪","SONG 4"],["Is that","my phone? ♪","SONG 5"],["I’ll call you","ba-a-ack ♪","SONG 6"]]
X(t0=b,kind="karaoke",capY=1462,cy=960,k="ONE SONG",time="22:40",ring=[0,99],pose="sing",
 lyr=[[i*n/6]+l for i,l in enumerate(LY)],leaves=[[i*n/6,["21:05","21:20","21:41","22:02","22:19","22:40"][i],"SONG %d"%(i+1)] for i in range(6)],
 ang=[5,2,-3,0],focus=[[0,540,600,1.25],[n*.6,540,640,1.15],[n,540,760,1.0]])
d=D('s1',.3);m=d-c
X(t0=c,kind="karaoke",mode="gran",capY=1462,cy=960,k="GRAN’S KITCHEN",time="22:41",burn=[.55,.06,0,m*.8],call=3734,nodAt=1.3,
 mood=dict(g=[[0,'sideL']]),ang=[-5,2,3,0],focus=[[0,780,1000,1.45],[.9,700,960,1.25],[m,560,960,1.0]])
T1="On 19 Dec at 9pm, remind me: video-call Gran, it’s her birthday 🎂"
MS=dict(me=1,text=T1,at=.5,tm="18:02")
X(t0=d,kind="chat",nye=1,cap=0,leak=1,clock="18:02",day="1 DEC · NEXT YEAR",ang=[18,10,6,6],head=dict(k="NO ALARM TO SET",h="Tell Memopai.",s="just text it like a friend",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="18:02")])
d2=round(d+2.4,3)
X(t0=d2,kind="chat",nye=1,cap=0,clock="18:02",day="1 DEC · NEXT YEAR",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="TEXT IT ONCE",h="Got it! ✅",s="a reminder friend in your WhatsApp",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Sat 19 Dec · 21:00<br>📹 Video-call Gran 🎂",at=.2,tm="18:02")])
f=D('s2',.3);g=D('s3',.35);q=g-f
X(t0=f,kind="karaoke",capY=1462,cy=960,k="NEXT YEAR · 19 DEC",time="21:00",pose="sing",lyr=[[0,"One song","then I call ♪","SONG 1"]],
 leaves=[[0,"21:00","NEXT YEAR · 19 DEC"],[3.3,"21:10","10 MIN LATER"]],
 pings=[dict(time="21:00",t="📹 Video-call Gran 🎂",at=.35,out=2.0,y=470),dict(time="21:10",t="⏰ Again: video-call Gran 🎂",at=3.4,out=q-1.0,y=470)],
 say=[dict(t="snooze 😴",at=1.9,out=3.2,x=600,y=760,tail="l",fs=54),dict(t="Calling Gran… 📹",at=q-.9,out=q,x=560,y=760,tail="l",fs=50)],
 mood=dict(y=[[0,'wow'],[1.7,'sideR'],[3.4,'nerv'],[q-1,'cheese']]),ang=[-3,1,3,0],focus=[[0,540,960,1.0],[2.0,560,900,1.25],[q,560,900,1.3]])
e=D('cta',.4)
X(t0=g,kind="karaoke",capY=1462,cy=960,scr="gran",pose="hold",crowd="up",conf=.6,mood=dict(y=[[0,'cheese']],g=[[0,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,540,580,1.4],[1.2,540,700,1.1],[e-g,540,880,.96]])
X(t0=e,kind="end",leak=1,ps="P.S. Gran wants the mic now. 🎤",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="karaoke",cy=960,ring=[0,99],pose="sing",lyr=[[0,"I’ll call you","ba-a-ack ♪","SONG 6"]],ang=[0,0,0,0],focus=[[0,540,960,.97]])
json.dump(dict(theme="neon",cover=dict(k="GRAN’S BIRTHDAY · 22:40",h="Gran’s on a<br>video call.<br><em>You’re doing karaoke.</em>",size=94,y=262,t=2000.9),
 caps=dict(h2="“One song, then I’ll call.”\n*Six songs ago.*",h1="Gran’s on a video call.\n*You’re doing karaoke.*",h3="Her candles burned down\n*to the cake.*",s2="It pings mid-song. Snooze.\n*10 min later: again.*",s3="Now the whole bar\n*sings to Gran.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
