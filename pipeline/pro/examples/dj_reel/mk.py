import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
j=D('j1',.15);b=D('m1',.3)
X(t0=0,cut=0,kind="disco",mode="duck",capY=1462,cy=960,k="IF YOU FORGET · NEW YEAR'S EVE",time="31 DEC · 22:00",stampOut=2.6,led="DUCK SONG x40",
 say=[dict(t="Any requests? No?",at=.45,out=2.7,x=190,y=520,tail="r",fs=54),dict(t="Ducks again. 🦆",at=2.9,out=j-.1,x=215,y=316,tail="r",fs=54)],
 ang=[-5,2,5,0],focus=[[0,540,670,1.38],[2.4,540,700,1.24],[3.6,540,930,1.04],[j,540,930,1.0]])
X(t0=j,kind="disco",mode="duck",capY=1462,cy=960,plays=[40,48,.3,1.7],ang=[6,2,-3,0],focus=[[0,480,890,1.75],[1.0,500,940,1.6],[b-j,540,1000,1.35]])
c=D('m2',.2)
X(t0=b,kind="chat",cap=0,vinyl=1,clock="08:05",day="TODAY · MON 28 DEC",ang=[-15,9,6,4],z=60,
 head=dict(k="TODAY · STILL MONDAY",h="Just text it.",s="your own WhatsApp, no new app",at=.1),
 msgs=[dict(me=1,text="Tonight at 8, remind me: make the party playlist 🎶",at=.7,tm="08:05"),dict(me=0,text="Got it! ✅<br>Today · 20:00 🎶",at=3.4,tm="08:05")])
r=D('r1',.2)
X(t0=c,kind="lock",date="Monday, 28 December",time="20:00",gap=1.0,capY=1462,items=[["🎶","#25d366","WhatsApp · Memopai","Make the party playlist","now"]],tag="20:30 · YOU MADE IT ✓",tagAt=1.9,tagCol="#d6136f",tagY=1345,tagX=200)
f=D('cta',.3)
X(t0=r,kind="disco",mode="ok",capY=1462,cy=960,k="NEW YEAR'S EVE · 22:00",time="Proper music ✓",stampOut=2.3,bpm=126,
 ang=[-5,2,4,0],focus=[[0,540,960,1.0],[2.2,540,960,1.03],[3.1,540,800,1.7],[f-r,540,790,1.78]])
X(t0=f,kind="end",leak=1,ps="P.S. Last request? Ducks. 🦆",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],stampOut=None,focus=[[0,540,730,1.12]],ang=[0,0,0,0]);X(**cv)
ok=dict(sc[4]);ok.update(t0=2020,t1=2030,k=None,time=None,stampOut=None,focus=[[0,540,900,1.0]],ang=[0,0,0,0]);X(**ok)
json.dump(dict(theme="mixtape",cover=dict(k="NEW YEAR'S EVE · THE DJ",h="You forgot the music.<br>So <em>she's</em> the DJ.",size=72,y=296,t=2000.6),
 caps=dict(h1="You forgot the party music.\nSo... *she's the DJ.*",j1="The duck song.\n*For two hours.*",m2="20:00. *Ping.*\nDone, 3 days early.",r1="Proper music.\nThe DJ? *Asleep on the job.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
