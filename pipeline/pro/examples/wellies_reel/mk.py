import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3);h1e=round(L['h1']['t1'],2)
X(t0=0,cut=0,kind="welly",mode="wrong",capY=1462,cy=960,k="IF YOU FORGET THE STOCKINGS",time="FRI 25 DEC",stampOut=b-1.0,apDur=b,ks0=.7,ks1=1.0,ky0=1360,ky1=1560,yx=770,yy=1000,ys=.58,
 say=[dict(t="Why are my presents<br>in your boots? 🥾",at=1.2,out=b-.05,x=180,y=520,tail="l",fs=46)],
 mood=dict(k=[[0,'keen'],[2.6,'yuck']],y=[[0,'nerv']]),
 ang=[-5,1,4,0],focus=[[0,540,1150,1.32],[1.5,540,1120,1.2],[3.0,540,1020,1.02],[b,540,980,1.05]])
c=D('m1',.3)
X(t0=b,kind="lock",capY=1462,date="Wednesday, 23 December",time="08:10",gap=.7,
 items=[["👩","#e8396f","Sam","Did you get the stockings? 🧦","07:52"],["🏬","#3b6fd8","Corner Shop","Christmas Eve: we close at 13:00","Mon"],["📝","#ffc83a","Notes","stockings!!!","Sat"]],
 tag="LATER",tagAt=round(L['h2']['t1']-b-1.0,2),tagCol="#e8304a",tagY=330,tagX=330)
d=D('m2',.3)
MSG="Today at 5, remind me: buy the Christmas stockings 🧦";REP="Got it! ✅ Today · 17:00<br>🧦 Buy the Christmas stockings"
X(t0=c,kind="chat",sock=1,cap=0,clock="08:12",day="TODAY · WED 23 DEC",ang=[-18,10,-6,6],head=dict(k="NO NEW APP, JUST A CHAT",h="Text it now.",s="One sentence. No alarm menus.",at=.1),
 msgs=[dict(me=1,text=MSG,at=.4,tm="08:12"),dict(me=0,text=REP,at=1.9,tm="08:12")])
e=D('r1',.3)
X(t0=d,kind="chat",sock=1,cut=0,cap=0,clock="17:00",day="WED 23 DEC",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="WED 23 DEC · 17:00",h="Ping. You buy them.",s="the shops are still open",at=.1),notif=["17:00","🧦 Buy the Christmas stockings"],notifAt=.25,
 msgs=[dict(me=1,text=MSG,at=-1,tm="08:12"),dict(me=0,text=REP,at=-1,tm="08:12")],
 tag="STOCKINGS ✓",tagAt=1.7,tagCol="#12894a",tagY=690,tagX=190)
f=D('cta',.3)
X(t0=e,kind="welly",mode="right",capY=1462,cy=960,k="SAME ROOM ✓",time="FRI 25 DEC",stampOut=2.2,apDur=f-e,ks0=.66,ks1=.86,ky0=1380,ky1=1540,kx=640,yx=800,yy=1000,ys=.58,
 mood=dict(k=[[0,'glad']],y=[[0,'glad']]),
 ang=[4,1,-4,0],focus=[[0,540,980,1.02],[2.0,520,1040,1.08],[f-e-.8,400,1140,1.12],[f-e,395,1140,1.16]])
X(t0=f,kind="end",leak=1,ps="P.S. The dog won't give them back. 🐶",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],apDur=1,ks0=.95,ks1=.95,ky0=1600,ky1=1600,mood=dict(k=[[0,'yuck']],y=[[0,'nerv']]),focus=[[0,540,1060,1.08]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="gifttag",cover=dict(k="FORGOT THE STOCKINGS",h="Santa used <em>your wellies.</em>",size=84,y=292,t=2000.9),
 caps=dict(h1="Forget the stockings...\n*Santa uses your wellies.*",h2="Shops close early tomorrow.\nYou: *“later.”*",m2="17:00. *Ping.*\nStockings bought.",r1="Real stockings.\n*The dog took the wellies.*",cta="Christmas job left?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
