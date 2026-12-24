import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="drone",mode="wrong",capY=1462,cy=960,k="CHRISTMAS MORNING",time="FRI 25 DEC · 08:10",stampOut=b-1.0,jump=110,hz=1.7,bx=500,kx=250,
 say=[dict(t="Higher, Mum. 😐",at=1.5,out=b-.05,x=150,y=640,tail="l",fs=50)],
 mood=dict(y=[[0,'nerv']],k=[[0,'dead']]),
 ang=[-5,1,4,0],focus=[[0,560,900,1.15],[1.4,560,880,1.15],[2.8,540,1000,1.02],[b,540,1000,1.04]])
c=D('m1',.3)
X(t0=b,kind="lock",capY=1462,date="Thursday, 24 December",time="13:00",gap=.7,
 items=[["🧸","#2c6be8","Toy shop","Christmas Eve: closing at 4 🎄","12:58"],["📝","#ffc83a","Notes","batteries!! 🔋 (Monday)","Mon"]],
 tag="STILL NO BATTERIES",tagAt=round(L['h2']['t1']-b-1.6,2),tagCol="#e8304a",tagY=330,tagX=220)
d=D('m2',.3)
MSG="“Ugh, remind me at three: batteries for Mila's drone 🔋”";REP="Got it! ✅<br>Today · 15:00<br>🔋 Batteries for Mila's drone"
X(t0=c,kind="chat",snowbat=1,cap=0,clock="13:01",day="TODAY · CHRISTMAS EVE",ang=[-18,10,-6,6],head=dict(k="DO I NEED SPECIAL WORDS?",h="No. Just say it.",s="like you'd tell a friend",at=.1),
 msgs=[dict(me=1,vn=1,text=MSG,at=1.4,tm="13:01"),dict(me=0,text=REP,at=4.0,tm="13:01")])
e=D('r1',.3)
X(t0=d,kind="chat",snowbat=1,cut=0,cap=0,clock="15:00",day="TODAY · 15:00",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="15:00 · BEFORE THE SHOPS SHUT",h="Ping. You buy them.",s="no alarm menus",at=.1),notif=["15:00","🔋 Batteries for Mila's drone"],notifAt=.25,
 msgs=[dict(me=1,vn=1,text=MSG,at=-1,tm="13:01"),dict(me=0,text=REP,at=-1,tm="13:01")])
f=D('cta',.3)
X(t0=e,kind="drone",mode="ok",capY=1462,cy=960,kx=260,k="SAME GARDEN ✓",time="FRI 25 DEC · 08:10",stampOut=2.4,bx=-1,fly=[540,640],
 mood=dict(y=[[0,'cheese']],k=[[0,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,540,700,1.3],[1.8,540,900,1.08],[f-e,540,1000,1.02]])
X(t0=f,kind="end",leak=1,ps="P.S. Retired drone: you. 🚁",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],focus=[[0,560,860,1.0]],ang=[0,0,0,0]);X(**cv)
cv2=dict(sc[4]);cv2.update(t0=3000,t1=3010,k=None,time=None,say=[],focus=[[0,540,900,1.08]],ang=[0,0,0,0]);X(**cv2)
json.dump(dict(theme="led",cover=dict(k="YOU FORGOT THE BATTERIES",h="So on Christmas morning... <em>you're the drone.</em>",size=84,y=292,t=2000.9,board=1),
 caps=dict(h1="You forgot the batteries.\n*So you're the drone.*",h2="“I'll grab them tomorrow.”\n*Since Monday.*",m2="At three. *Ping.*\nYou buy them.",r1="Same garden.\n*The drone flies. You don't.*",cta="No special words.\n*Just tell Memopai.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
