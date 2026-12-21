import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b,c,d,e,f=D('h2',.3),D('m1',.3),D('m2',.3),D('r1',.3),D('cta',.4)
A=dict(kind="fireriver",mode="you",capY=1462,cy=960,k="31 DEC · IF YOU FORGET",time="23:59",boom=["FIZZ!","BOOM!"],boomFrom=1.3,bx=750,bs=.82,mood=dict(y=[[0,'cheese'],[3.0,'sideR'],[4.2,'nerv']],k=[[0,'dead']]),
 say=[dict(t="That’s it? 😐",at=2.75,out=b-.1,x=585,y=890,tail="r",fs=46)],ang=[-5,1,4,0],focus=[[0,500,860,1.62],[1.0,500,860,1.42],[2.4,540,960,1.0],[b,520,970,1.07]])
X(t0=0,cut=0,**A)
X(t0=b,kind="notesgrave",capY=1462,cy=960,k="TODAY",time="21 DEC",shutAt=1.45,webAt=2.05,leaves=[[0,"21 DEC","TODAY"],[2.1,"23 DEC","NOT OPENED"],[2.4,"25 DEC","NOT OPENED"],[2.7,"28 DEC","NOT OPENED"],[3.0,"31 DEC","NOT OPENED"]],
 ang=[-9,4,5,1],focus=[[0,540,900,1.1],[1.4,540,960,1.0],[2.2,500,900,1.22],[c-b,480,890,1.34]])
msgs=[dict(me=1,text="On 29 December at 5, remind me: buy the fireworks 🚀",at=1.0,tm="13:05"),dict(me=0,text="Got it! ✅ Tue 29 Dec · 17:00<br>🚀 Buy the fireworks",at=3.0,tm="13:05")]
X(t0=c,kind="chat",cap=0,rockets=1,clock="13:05",day="INSTEAD · MON 21 DEC",ang=[-18,10,-6,6],head=dict(k="A NOTE WAITS.",h="Memopai texts you.",s="a reminder friend in your WhatsApp",at=.1),msgs=msgs)
X(t0=d,kind="lock",rockets=1,date="Tuesday, 29 December",time="17:00",gap=1.5,capY=1462,items=[["🚀","#25d366","Memopai","Buy the fireworks 🚀","now"]],tag="FIREWORKS: BOUGHT ✓",tagAt=2.0,tagCol="#1f8f5b",tagY=1240,tagX=215)
X(t0=e,kind="fireriver",mode="ok",big=1,rate=2.7,capY=1462,cy=960,k="31 DEC · WITH Memopai",time="23:59 ✓",stampOut=2.2,boom=["BOOM!"],boomFrom=.8,bs=.62,per=1.55,jp=.5,jh=170,mood=dict(y=[[0,'wow'],[1.2,'cheese']],k=[[0,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,560,770,1.15],[1.7,540,960,1.0],[2.7,500,1090,1.25],[f-e,500,1100,1.3]])
X(t0=f,kind="end",leak=1,ps="P.S. The spider got the notes app. 🕷️",psAt=1.4)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(A);cv.update(t0=2000,t1=2010,say=[],k=None,time=None,boom=["BOOM!"],boomFrom=0,bx=762,by=925,bs=.62,mood=dict(y=[[0,'cheese']],k=[[0,'dead']]),focus=[[0,520,930,1.1]],ang=[0,0,0,0],jh=80);X(**cv)
json.dump(dict(theme="rocketbox",cover=dict(k="NEW YEAR’S EVE · 23:59",h="You forgot the fireworks.<br><em>You’re the firework.</em>",size=74,y=270,t=2000.9),
 caps=dict(h1="You forgot the fireworks.\n*You’re the firework.*",h2="You wrote it in a *notes app.*\nAnd never opened it again.",m2="Tuesday, 17:00. *Ping.*\nYou buy them.",r1="Real fireworks.\n*And one very small rocket.*",cta="No new app.\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
