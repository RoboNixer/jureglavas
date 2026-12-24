import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="undertree",mode="wrong",capY=1462,cy=960,k="IF YOU FORGET THE PRESENTS",time="FRI 25 DEC · 07:02",stampOut=b-.9,apDur=2.0,kx0=1180,kx=860,ky=1610,ks=.8,
 say=[dict(t="Santa brought...<br>Mum? 😐",at=1.7,out=b-.05,x=170,y=560,tail="r",fs=50)],
 mood=dict(k=[[0,'sideL'],[2.3,'dead']]),
 ang=[-5,2,4,0],focus=[[0,400,1300,1.6],[1.2,430,1280,1.4],[2.6,560,1180,1.06],[b,560,1150,1.02]])
c=D('m1',.3)
X(t0=b,kind="lock",capY=1462,date="Friday, 25 December",time="01:40",gap=.6,
 items=[["👩","#e8396f","Sam","Presents out? I'm off to bed x 🎁","23:10"],["📺","#3b6fd8","TV","Are you still watching? 🍿","00:58"]],
 tag="ASLEEP 😴",tagAt=round(L['h2']['t1']-b-1.1,2),tagCol="#e8304a",tagY=330,tagX=320)
d=D('m2',.3)
MSG="Tonight at 11, remind me: presents under the tree 🎁";REP="Got it! ✅ Today · 23:00<br>🎁 Presents under the tree"
X(t0=c,kind="chat",utthrow=1,cap=0,clock="08:05",day="TODAY · THU 24 DEC",ang=[-18,10,-6,6],head=dict(k="NO NEW APP, JUST A CHAT",h="Text it now.",s="Typed like a text. No alarm menus.",at=.1),
 msgs=[dict(me=1,text=MSG,at=.4,tm="08:05"),dict(me=0,text=REP,at=1.9,tm="08:05")])
e=D('r1',.3)
X(t0=d,kind="chat",utthrow=1,cut=0,cap=0,clock="23:00",day="THU 24 DEC",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="THU 24 DEC · 23:00",h="Ping. Presents out.",s="before the film wins",at=.1),notif=["23:00","🎁 Presents under the tree"],notifAt=.25,
 msgs=[dict(me=1,text=MSG,at=-1,tm="08:05"),dict(me=0,text=REP,at=-1,tm="08:05")],
 tag="PRESENTS OUT ✓",tagAt=1.3,tagCol="#12894a",tagY=690,tagX=170)
f=D('cta',.3)
X(t0=e,kind="undertree",mode="right",capY=1462,cy=960,k="SAME TREE ✓",time="FRI 25 DEC · 07:02",stampOut=2.4,popAt=.15,kx=700,ky=1640,ks=.78,yx=250,yy=1090,ys=.72,
 mood=dict(k=[[0,'cheese']],y=[[0,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,560,1150,1.02],[2.0,520,1160,1.08],[f-e,430,1150,1.14]])
X(t0=f,kind="end",leak=1,ps="P.S. The cat stayed. 🐈",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],apDur=.01,mood=dict(k=[[0,'dead']]),focus=[[0,540,1180,1.06]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="pyjama",cover=dict(k="FORGOT THE PRESENTS",h="Under the tree: <em>just you.</em>",size=88,y=292,t=2000.9),
 caps=dict(h1="If you forget the presents...\n*only you under the tree.*",h2="“After the film.”\n*The film wins.*",m2="23:00. *Ping.*\nPresents out.",r1="Presents under the tree.\n*You? Awake, with coffee.*",cta="Job for tonight?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
