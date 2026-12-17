import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={'h2':L['h2']['t0']-.22,'s1':L['s1']['t0']-.25,'s2':L['s2']['t0']-.45,'s3':L['s3']['t0']-.25,'cta':L['cta']['t0']-.3}
c2=L['s1']['t1']+.25
SPL=1.9
sc=[]
X=lambda **k:sc.append(k)
X(t0=0,kind="treehair",cut=0,capY=1462,k="IF YOU FORGET",time="24 Dec",cy=985,ang=[-6,2,5,0],starAt=1.75,bbs=[-1,-1,.5,-1,-1,1.2],mood=dict(y=[[0,'nerv'],[1.5,'sideR'],[2.4,'nerv']],m=[[0,'cheese']],k=[[0,'cheese']]),
 focus=[[0,540,900,1.06],[1.2,540,940,1.0],[2.4,540,940,1.0],[3.7,540,880,1.07]])
d=L['h2']['t1']-L['h2']['t0']
X(t0=st['h2'],kind="dyebath",capY=1462,k="DYE IN SINCE 15:00",time="15:00",cy=985,ang=[5,1,-5,0],eps=[["15:00",0],["15:30",1.75],["16:15",2.75],["17:00",3.45]],mood=dict(y=[[0,'sideL'],[1.75,'cheese'],[2.5,'sideL'],[4.2,'wow']]),
 focus=[[0,540,985,1.0],[1.6,540,1000,1.05],[3.0,540,960,1.0],[4.6,540,900,1.07]])
MS=dict(me=1,vn=1,text="“In 30 minutes, remind me: rinse the hair dye!”",at=.35,tm="15:00")
X(t0=st['s1'],kind="dyebath",mode="ping",capY=1462,k="REWIND",time="15:00",cy=985,ang=[-6,2,4,0],pauseAt=0,rinseAt=99,redAt=99,mood=dict(y=[[0,'wow'],[1.1,'nerv']]),focus=[[0,540,1000,1.12],[2.2,540,960,1.0]])
X(t0=L['s1']['t0']+SPL,kind="chat",dye=1,cap=0,leak=1,clock="15:00",day="TODAY",ang=[-18,10,-6,6],head=dict(k="HANDS FULL?",h="Just say it.",s="Memopai, your WhatsApp reminder",at=.15),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="15:00")])
X(t0=c2,kind="chat",dye=1,cap=0,clock="15:00",day="TODAY",ang=[-6,6,4,2],cut=0,roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="HANDS FULL?",h="Just say it.",s="Memopai, your WhatsApp reminder",at=-1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Today · 15:30<br>💇 Rinse the hair dye",at=.15,tm="15:00")])
X(t0=st['s2'],kind="dyebath",mode="ping",capY=1462,k="30 MINUTES LATER",time="15:30",cy=985,ang=[4,1,-4,0],pauseAt=.75,rinseAt=1.75,redAt=2.65,mood=dict(y=[[0,'sideL'],[.5,'wow'],[1.75,'dead'],[2.65,'cheese']]),pings=[dict(time="15:30",t="💇 Rinse the hair dye",at=.3,out=1.6,y=500)],
 focus=[[0,540,985,1.0],[1.5,540,985,1.03],[2.5,540,900,1.04],[3.3,540,920,1.1]])
dl=L['s3']['t1']-L['s3']['t0'];da=.25+dl*.5
X(t0=st['s3'],kind="treehair",who="dad",leak=1,capY=1462,k="CHRISTMAS EVE",time="24 Dec",cy=985,ang=[-5,1,5,0],dadAt=round(da,2),bbAt=round(da+1.45,2),mood=dict(y=[[0,'cheese'],[da+.35,'sideR'],[da+1.5,'wow']],k=[[0,'cheese']],d=[[0,'cheese']]),
 focus=[[0,360,920,1.12],[da-.1,400,930,1.1],[da+.45,540,950,1.0],[da+2.2,590,960,1.07]],say=[dict(t="It said 5 minutes?",at=da+.75,out=da+2.6,x=275,y=478,tail="r",fs=48)])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. The beard gets a star too. 🎄",psAt=2.4)
for i,s in enumerate(sc): s['t0']=round(max(0,s['t0']),3);
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="treehair",k="",time="",cy=1180,ang=[0,0,0,0],starAt=-1,bbs=[-1]*6,mood=dict(y=[[0,'nerv']]),focus=[[0,540,985,.97]])
json.dump(dict(theme="dye",cover=dict(k="YOU LEFT THE DYE IN",h="Now <em>you’re</em><br>the tree.",size=128,y=282,t=2000.9),caps=dict(s1="Gloves full of dye?\n*Don’t type.*",h1="You forgot to rinse the dye.\n*And now… you’re the tree.*",h2="The box said 30 minutes.\n*You said: one episode.*",s2="30 minutes later, it pings.\n*You rinse.*",s3="Now your hair’s perfect.\n*Dad… borrowed the box.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],s['t1']) for s in sc])
