import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
h2=D('h2',.3)
# A: morning, the cat is your alarm
X(t0=0,kind="bedtop",md="morn",cut=0,capY=1462,cy=960,k="MONDAY",time="08:14",ang=[-4,3,3,0],
  ph=dict(scr=[[0,'dead']]),cable='floor',eyes=[[0,'closed'],[2.75,'wide']],mouth=[[0,'calm'],[2.75,'o']],wakeAt=2.75,zzz=1,
  cat=dict(path=[[0,720,1480,-8,.95],[1.6,640,800,-28,.95]],paw=[1.75,2.2,2.6],tx=560,ty=490),
  tag="LATE 😱",tagAt=3.0,tagY=1250,
  focus=[[0,600,1150,1.22],[1.7,520,760,1.4],[h2,500,700,1.46]])
# B: nights
dB=D('s1',.25)-h2
X(t0=h2,kind="bedtop",md="night",lamp=1,cut=0,capY=1462,cy=960,k="MONDAY",time="23:47",ang=[3,2,-3,0],zzz=0,
  leaves=[[0,'23:47','MONDAY'],[1.3,'23:58','TUESDAY'],[2.6,'00:12','WEDNESDAY']],
  ph=dict(where='hand',scr=[[0,'low'],[dB-.5,'dead']],bat=[[0,4],[2.6,2],[dB,1]],drop=dB-1.1),cable='floor',
  eyes=[[0,'open'],[.9,'half'],[1.3,'open'],[2.2,'half'],[2.6,'open'],[3.3,'half'],[dB-1.2,'closed']],
  cat=dict(path=[[0,860,500,-90,.72]],curl=1),
  focus=[[0,500,700,1.36],[dB,470,760,1.5]])
c=D('s1',.25)
T1="Every night at 22:30, remind me: phone on charge 🔌"
MS=dict(me=1,text=T1,at=.35,tm="22:05")
X(t0=c,kind="chat",pjs=1,cap=0,leak=1,clock="22:05",day="TODAY · SUN 20 DEC",ang=[18,10,6,6],head=dict(k="TEXT MEMOPAI",h="Say it once.",s="No app. Text it like a friend.",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="22:05")])
c2=round(c+2.8,3)
X(t0=c2,kind="chat",pjs=1,cap=0,clock="22:05",day="TODAY · SUN 20 DEC",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="EVERY NIGHT",h="Got it! ✅",s="you’ll forget. Memopai won’t.",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Every night · 22:30<br>🔌 Phone on charge",at=.2,tm="22:05")])
d=D('s2',.3);f=D('s3',.35);e=D('cta',.4)
X(t0=d,kind="bedtop",md="night",lamp=1,capY=1462,cy=960,ang=[-3,2,3,0],
  ph=dict(scr=[[0,'low']],bat=[[0,9],[1,9]]),cable='floor',plugAt=.75,eyes=[[0,'open']],mouth=[[0,'calm'],[1.9,'smile']],
  cat=dict(path=[[0,860,500,-90,.72]],curl=1),
  pings=[dict(time="22:30",t="🔌 Phone on charge",at=.05,out=1.4,y=300)],tag="CHARGING ✓",tagAt=1.9,tagCol="#1f9a52",tagY=1250,
  focus=[[0,420,640,1.3],[f-d,380,620,1.42]])
X(t0=f,kind="bedtop",md="dawn",capY=1462,cy=960,k="NEXT MONDAY",time="07:00",ang=[3,2,-3,0],
  ph=dict(scr=[[0,'ring'],[2.2,'full']],ring=[.2,2.2]),cable='phone',eyes=[[0,'closed'],[1.0,'open']],mouth=[[0,'calm'],[1.3,'smile']],wakeAt=1.0,
  cat=dict(path=[[0,860,500,-90,.72]],curl=1,eyes=[[0,'half']]),
  tag="ON TIME ✓",tagAt=1.5,tagCol="#1f9a52",tagY=1250,say=[dict(t="Fine. 😾",at=3.0,x=600,y=520,tail="r",fs=52)],
  focus=[[0,430,560,1.42],[2.4,560,700,1.12],[e-f,600,720,1.12]])
X(t0=e,kind="end",leak=1,ps="P.S. The cat’s filed a complaint. 😾",psAt=1.9)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="bedtop",md="morn",cy=980,ang=[0,0,0,0],k="MONDAY",time="08:14",ph=dict(scr=[[0,'dead']]),cable='floor',eyes=[[0,'wide']],mouth=[[0,'o']],
  cat=dict(path=[[0,640,800,-28,.95]],paw=[.5],tx=560,ty=490),focus=[[0,520,620,1.3]])
json.dump(dict(theme="pyjama",cover=dict(k="YOUR PHONE DIED",h="So your alarm clock<br>was <em>the cat.</em>",size=88,y=276,t=2000.62),
 caps=dict(h1="Your phone died overnight.\nYour alarm: *the cat.*",h2="Every night you said:\n*“In a minute.”*",s2="22:30. Ping.\n*You plug it in.*",s3="Next Monday: 7:00, 100%.\n*The cat’s out of a job.*",cta="Wake up on time.\n*Text Memopai.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
