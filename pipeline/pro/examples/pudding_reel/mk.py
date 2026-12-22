import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.32);h1e=round(L['h1']['t1'],2)
X(t0=0,cut=0,kind="pudding",mode="sats",capY=1462,cy=960,k="IF YOU FORGET THE PUDDING",time="FRI 25 DEC",stampOut=b-1.2,walk=[960,540,1.3],
 say=[dict(t="Is that... a satsuma? 🍊",at=h1e-.3,out=b-.05,x=150,y=352,tail="l",fs=52)],
 mood=dict(g=[[0,'keen'],[2.2,'dead']],y=[[0,'nerv']],d=[[0,'keen'],[1.3,'proud']]),
 ang=[-4,1,4,0],focus=[[0,600,1000,1.3],[1.4,560,990,1.22],[2.8,540,960,1.0],[b,520,950,1.06]])
c=D('m1',.32)
X(t0=b,kind="lock",capY=1462,date="Tuesday, 22 December",time="21:58",gap=.7,
 items=[["👵","#e8396f","Gran","Don't forget the pudding, love x 🎄","20:12"],["📝","#ffc83a","Notes","buy pudding??","Sat"]],
 tag="LATER",tagAt=round(L['h2']['t1']-b-1.0,2),tagCol="#e8304a",tagY=330,tagX=330)
d=D('m2',.32)
X(t0=c,kind="chat",pud=1,cap=0,clock="22:04",day="TONIGHT · TUE 22 DEC",ang=[-18,10,-6,6],head=dict(k="NO NEW APP, JUST A CHAT",h="Text it tonight.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 10, remind me: buy the Christmas pudding 🍮",at=.4,tm="22:04"),dict(me=0,text="Got it! ✅ Wed 23 Dec · 10:00<br>🍮 Buy the Christmas pudding",at=1.9,tm="22:04")])
e=D('r1',.32)
X(t0=d,kind="chat",pud=1,cut=0,cap=0,clock="10:00",day="WED 23 DEC",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="WED 23 DEC · 10:00",h="Ping. You buy it.",s="the shops are still full",at=.1),notif=["10:00","🍮 Buy the Christmas pudding"],notifAt=.25,
 msgs=[dict(me=1,text="Tomorrow at 10, remind me: buy the Christmas pudding 🍮",at=-1,tm="22:04"),dict(me=0,text="Got it! ✅ Wed 23 Dec · 10:00<br>🍮 Buy the Christmas pudding",at=-1,tm="22:04")],
 tag="PUDDING ✓",tagAt=1.9,tagCol="#12894a",tagY=690,tagX=190)
f=D('cta',.32)
X(t0=e,kind="pudding",mode="pud",capY=1462,cy=960,k="SAME TABLE ✓",time="FRI 25 DEC",stampOut=2.2,walk=[1240,540,1.6],
 mood=dict(g=[[0,'keen'],[1.7,'glad']],y=[[0,'calm'],[1.7,'glad']],d=[[0,'proud'],[2.6,'glad']]),
 ang=[4,1,-4,0],focus=[[0,540,960,1.0],[1.8,540,980,1.08],[3.2,700,1080,1.28],[f-e,690,1080,1.32]])
X(t0=f,kind="end",leak=1,ps="P.S. He lit the satsuma anyway. 🍊",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],walk=[540,540,.1],mood=dict(g=[[0,'dead']],y=[[0,'nerv']],d=[[0,'proud']]),focus=[[0,545,1010,1.12]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="evplate",cover=dict(k="FORGOT THE CHRISTMAS PUDDING",h="Dessert: <em>a flaming satsuma.</em>",size=80,y=292,t=2000.9),
 caps=dict(h1="Forgot the pudding.\n*Grandad lit a satsuma.*",h2="“I’ll grab one\n*later.*”",m2="Wednesday, 10:00. *Ping.*\nPudding bought.",r1="A real pudding.\n*The satsuma? Still lit.*",cta="Big shop tomorrow?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
