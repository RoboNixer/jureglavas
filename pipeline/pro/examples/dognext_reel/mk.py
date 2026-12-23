import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="nbrfence",mode="wrong",capY=1462,cy=960,k="YOUR DOG · NEXT DOOR",time="WED 23 DEC · 19:52",stampOut=b-1.0,yx=290,yy=1010,ys=.8,flash=[1.0,2.9],
 say=[dict(t="Never seen him<br>before. 🙂",at=1.5,out=b-.05,x=150,y=560,tail="l",fs=46)],
 mood=dict(y=[[0,'shock'],[1.4,'deny']],n=[[0,'pose'],[2.2,'look']]),
 ang=[-5,1,4,0],focus=[[0,760,880,1.5],[1.3,700,920,1.25],[2.6,540,980,1.04],[b,540,980,1.06]])
c=D('m1',.3)
X(t0=b,kind="lock",capY=1462,date="Wednesday, 23 December",time="19:52",gap=.7,
 items=[["👩","#c8102e","Jo next door","Is this your dog? He's in our photo 😂📸","19:51"],["📝","#ffc83a","Notes","wrap presents 🎁","17:40"]],
 tag="2 HOURS LATER",tagAt=round(L['h2']['t1']-b-1.4,2),tagCol="#e8304a",tagY=330,tagX=250)
d=D('m2',.3)
MSG="In 10 minutes, remind me: let Biscuit in 🐶";REP="Got it! ✅ Today · 17:52<br>🐶 Let Biscuit in"
X(t0=c,kind="chat",bone=1,cap=0,clock="17:42",day="⏪ REWIND · 17:42",ang=[-18,10,-6,6],head=dict(k="CAN IT DO “IN 10 MINUTES”?",h="Yes. Just say it.",s="A timer beeps. This tells you what.",at=.1),
 msgs=[dict(me=1,text=MSG,at=1.2,tm="17:42"),dict(me=0,text=REP,at=2.7,tm="17:42")])
e=D('r1',.3)
X(t0=d,kind="chat",bone=1,cut=0,cap=0,clock="17:52",day="TODAY · 17:52",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="17:52 · TEN MINUTES LATER",h="Ping. You open the door.",s="before the neighbours do",at=.1),notif=["17:52","🐶 Let Biscuit in"],notifAt=.25,
 msgs=[dict(me=1,text=MSG,at=-1,tm="17:42"),dict(me=0,text=REP,at=-1,tm="17:42")],
 tag="BISCUIT IN ✓",tagAt=1.6,tagCol="#12894a",tagY=1440,tagX=330)
f=D('cta',.3)
X(t0=e,kind="nbrfence",mode="ok",capY=1462,cy=960,k="SAME NIGHT ✓",time="19:52 · DOG: YOURS",stampOut=2.4,yx=300,yy=1000,ys=.8,flash=[.9],
 mood=dict(y=[[0,'glad']],n=[[0,'pose'],[1.6,'aww']]),
 ang=[4,1,-4,0],focus=[[0,540,980,1.04],[2.0,460,1000,1.12],[f-e,330,1010,1.26]])
X(t0=f,kind="end",leak=1,ps="P.S. They still want him for dinner. 🐶",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],flash=[],mood=dict(y=[[0,'deny']],n=[[0,'pose']]),focus=[[0,600,860,1.12]],ang=[0,0,0,0]);X(**cv)
cv2=dict(sc[4]);cv2.update(t0=3000,t1=3010,k=None,time=None,say=[],flash=[],mood=dict(y=[[0,'glad']],n=[[0,'aww']]),focus=[[0,600,860,1.12]],ang=[0,0,0,0]);X(**cv2)
json.dump(dict(theme="fence",cover=dict(k="LET THE DOG OUT “FOR 10 MINUTES”",h="Now he's in <em>their Christmas photo.</em>",size=80,y=292,t=2000.9),
 caps=dict(h1="You let the dog out for 10 minutes.\n*Now he's in their Christmas photo.*",h2="“I'll let him in in a minute.”\n*Two hours ago.*",m2="Ten minutes later. *Ping.*\nYou open the door.",r1="Same night. Their photo.\n*Your dog, on your side.*",cta="Just ten minutes?\n*Tell Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
