import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
X(t0=0,kind="dishtable",cut=0,capY=1462,cy=985,k="FRIDAY",time="19:30",ang=[-4,1,4,0],mood=dict(y=[[0,'nerv'],[2.2,'sideR'],[3.4,'nerv']],k=[[0,'wow'],[2.0,'nerv']]),
 say=[dict(t="That’s MY trophy! 🏆",at=1.5,x=380,y=560,tail="r",fs=54)],focus=[[0,320,1000,1.45],[1.4,540,960,1.12],[3.4,540,960,1.12],[5,520,940,1.18]])
a=D('h2',.3);c=D('s1',.25)
X(t0=a,kind="dishdoor",cut=0,capY=1462,cy=960,k="MONDAY",time="22:00",ang=[4,1,-4,0],tower=1,note="CLEAN BOWLS: 0",
 items=[['vase',.45],['pan',1.35],['fris',2.25],['trophy',3.15]],leaves=[[0,'22:00','MONDAY'],[1.3,'22:00','TUESDAY'],[2.2,'22:00','WEDNESDAY'],[3.1,'22:00','THURSDAY']],
 night=[[0,0],[.95,.38],[1.3,0],[1.85,.38],[2.2,0],[2.75,.38],[3.1,0],[3.7,.3]],
 say=[dict(t="Later 👍",at=.75,out=1.25,x=600,y=330,tail="l",fs=56),dict(t="Later 👍",at=1.65,out=2.15,x=600,y=330,tail="l",fs=56),dict(t="Later 👍",at=2.55,out=3.05,x=600,y=330,tail="l",fs=56),dict(t="Later 👍",at=3.5,x=600,y=330,tail="l",fs=56)],
 focus=[[0,540,800,1.1],[4.5,600,760,1.22]])
T1="Every night at 10, remind me: start the dishwasher 🍽️"
MS=dict(me=1,text=T1,at=.35,tm="21:40")
X(t0=c,kind="chat",drain=1,cap=0,leak=1,clock="21:40",day="TODAY · 18 DECEMBER",ang=[18,10,6,6],head=dict(k="TEXT MEMOPAI",h="Say it once.",s="a WhatsApp chat that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="21:40")])
c2=round(c+2.6,3)
X(t0=c2,kind="chat",drain=1,cap=0,clock="21:40",day="TODAY · 18 DECEMBER",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="EVERY NIGHT",h="Got it! ✅",s="you’ll forget. Memopai won’t.",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Every day · 22:00<br>🍽️ Start the dishwasher",at=.2,tm="21:40")])
d=D('s2',.3);f=D('s3',.35)
X(t0=d,kind="dishdoor",capY=1462,cy=960,k="TONIGHT",time="22:00",ang=[-4,1,4,0],pressAt=2.15,onAt=2.25,
 pings=[dict(time="22:00",t="🍽️ Start the dishwasher",at=.8,out=1.95,y=480)],tag="STARTED ✓",tagAt=2.5,tagCol="#1f9a52",tagY=470,focus=[[0,540,900,1.04],[2.0,700,780,1.18],[3.9,680,800,1.1]])
e=D('cta',.4)
X(t0=f,kind="dishtable",ok=1,leak=1,capY=1462,cy=985,k="NEXT FRIDAY",time="19:30",ang=[4,1,-4,0],ky=.6,dogAt=2.5,stampOut=2.3,mood=dict(y=[[0,'cheese'],[2.7,'sideR']],k=[[0,'cheese'],[2.7,'wow']]),
 say=[dict(t="Actual bowls! 🙌",at=.7,out=2.3,x=380,y=520,tail="r",fs=56),dict(t="Best in show. 🏆",at=3.4,x=170,y=470,tail="r",fs=54)],focus=[[0,540,960,1.12],[2.2,540,960,1.12],[3.3,570,990,1.2]])
X(t0=e,kind="end",leak=1,ps="P.S. He’s not giving it back. 🐶🏆",psAt=1.9)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="dishtable",cy=1040,ang=[0,0,0,0],mood=dict(y=[[0,'nerv']],k=[[0,'wow']]),focus=[[0,540,940,1.1]])
json.dump(dict(theme="dish",cover=dict(k="FRIDAY · 19:30",h="The soup’s in<br><em>your son’s trophy.</em>",size=84,y=276,t=2000.9),
 caps=dict(h1="Tonight, the soup’s in\n*your son’s trophy.*",h2="Every night you said:\n*“Later.”*",s2="10 pm. Ping.\n*You press start.*",s3="Next Friday: bowls.\n*The dog won the trophy.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
