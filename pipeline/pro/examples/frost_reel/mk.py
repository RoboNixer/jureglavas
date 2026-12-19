import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
X(t0=0,kind="frostcar",cut=0,capY=1462,cy=960,k="MONDAY",time="07:52",ang=[-5,2,4,0],tools=[['card',.3,5.2]],late=[[1.3,'LATE: 9 MIN']],
  focus=[[0,560,990,1.6],[2.6,540,975,1.22],[6,540,960,1.14]])
a=D('h2',.3)
X(t0=a,kind="frostcar",cut=0,capY=1462,cy=960,k="MONDAY",time="07:52",ang=[4,1,-4,0],tools=[['card',.15,1.3],['cd',1.85,1.3],['spat',3.55,1.5]],
  leaves=[[0,'07:52','MONDAY'],[1.7,'07:55','TUESDAY'],[3.4,'08:01','WEDNESDAY']],late=[[.25,'LATE: 9 MIN'],[1.9,'LATE: 21 MIN'],[3.6,'LATE: 34 MIN']],
  focus=[[0,540,960,1.16],[5.6,560,940,1.28]])
c=D('s1',.25)
T1="Every weeknight at 9, remind me: put the windscreen cover on ❄️"
MS=dict(me=1,text=T1,at=.35,tm="21:40")
X(t0=c,kind="chat",suds=1,cap=0,leak=1,clock="21:40",day="TODAY · SAT 19 DEC",ang=[18,10,6,6],head=dict(k="TEXT MEMOPAI",h="Say it once.",s="No alarm to set. Just text it.",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="21:40")])
c2=round(c+2.7,3)
X(t0=c2,kind="chat",suds=1,cap=0,clock="21:40",day="TODAY · SAT 19 DEC",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="EVERY WEEKNIGHT",h="Got it! ✅",s="you’ll forget. Memopai won’t.",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Mon–Fri · 21:00<br>❄️ Windscreen cover on",at=.2,tm="21:40")])
d=D('s2',.3);f=D('s3',.35);e=D('cta',.4)
X(t0=d,kind="frostcar",mode="night",frost=0,capY=1462,cy=960,k="SUNDAY",time="21:00",ang=[-4,1,4,0],cov=[0,1,1.55,.9],
  pings=[dict(time="21:00",t="❄️ Windscreen cover on",at=.45,out=1.45,y=480)],tag="COVER ON ✓",tagAt=2.6,tagCol="#1f9a52",tagY=480,
  focus=[[0,540,960,1.06],[3.4,540,940,1.16]])
X(t0=f,kind="frostcar",frost=0,capY=1462,cy=960,k="NEXT MONDAY",time="07:31",ang=[4,1,-4,0],cov=[1,0,1.1,.9],hlAt=1.9,neigh='card',carS=.74,ncar=[215,1000,.72],npos=[430,1000,-.72],
  tag="CLEAR ✓",tagAt=2.0,tagCol="#1f9a52",tagY=480,say=[dict(t="Borrowed your card 🙃",at=3.7,x=330,y=690,tail="l",fs=48)],
  focus=[[0,540,980,1.06],[3.0,540,980,1.06],[4.6,470,990,1.16]])
X(t0=e,kind="end",leak=1,ps="P.S. He kept the card. 💳",psAt=1.9)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="frostcar",cy=1000,ang=[0,0,0,0],k="MONDAY",time="07:52",tools=[['card',-.4,1.6]],focus=[[0,540,1000,1.12]])
json.dump(dict(theme="regplate",cover=dict(k="EVERY FROSTY MORNING",h="You scrape the car<br>with <em>your loyalty card.</em>",size=82,y=276,t=2000.9,shade=1),
 caps=dict(h1="Every frosty morning:\n*your loyalty card.*",h2="Every night you said:\n*“Later.”*",s2="9 pm. Ping.\n*Cover on.*",s3="Next Monday: clear glass.\n*He’s got your card.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
