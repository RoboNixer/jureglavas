import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b,c,d,e,f=D('h2',.3),D('m1',.3),D('m2',.3),D('r1',.3),D('cta',.4)
X(t0=0,cut=0,kind="snowfight",mode="crop",capY=1462,cy=960,k="SAT 6 FEB · SNOW DAY",time="14:20",stampOut=1.15,per=2.3,ph=2.15,kThrow=1.0,hitAt=1.75,freeze=[1.3,4.3],frz="⏸ Yep. That’s you.",
 mood=dict(y=[[0,'nerv'],[4.4,'wow'],[5.0,'dead']],k=[[0,'cheese']]),say=[dict(t="SPLAT! ❄️",at=4.78,out=b-.15,x=560,y=930,tail="l",fs=56)],
 ang=[-4,1,3,0],focus=[[0,560,1040,1.08],[1.3,540,1020,1.0],[2.3,480,1080,1.38],[4.3,470,1100,1.45],[5.0,520,1060,1.1],[b,520,1060,1.12]])
X(t0=b,kind="jumperbag",capY=1462,cy=960,k="BOXING DAY",time="26 DEC",leaves=[[0,"26 DEC","BOXING DAY"],[1.0,"02 JAN","STILL IN THE BAG"],[2.0,"09 JAN","LAST DAY"],[2.9,"10 JAN","TOO LATE"]],
 janAt=1.0,crossAt=3.0,droopAt=2.9,tag="EXCHANGE CLOSED",tagAt=3.0,tagCol="#c8102e",tagY=1240,
 ang=[-6,3,5,0],focus=[[0,560,940,1.0],[1.4,640,1010,1.25],[2.4,720,1040,1.5],[c-b,720,1040,1.58]])
msgs=[dict(me=1,text="On 9 January at 10, remind me: swap the jumper for a size L 🧶",at=1.2,tm="19:40"),dict(me=0,text="Got it! ✅ Sat 9 Jan · 10:00<br>🧶 Swap the jumper",at=3.2,tm="19:40")]
X(t0=c,kind="chat",cap=0,snowmit=1,clock="19:40",day="REWIND · TUE 22 DEC",ang=[16,10,-6,6],head=dict(k="WEEKS AHEAD?",h="Just say the date.",s="a reminder friend in WhatsApp",at=.1),msgs=msgs)
X(t0=d,kind="lock",date="Saturday, 9 January",time="10:00",gap=1.5,capY=1462,items=[["🧶","#25d366","Memopai","Swap the jumper 🧶","now"]],tag="SWAPPED: SIZE L ✓",tagAt=2.0,tagCol="#1f8f5b",tagY=1240,tagX=215)
X(t0=e,kind="snowfight",mode="fit",capY=1462,cy=960,k="SAT 6 FEB · WITH Memopai",time="SNOW DAY ✓",stampOut=2.2,per=2.3,ph=0,duckAt=1.5,dog=[.5,3.4],
 mood=dict(y=[[0,'cheese']],k=[[0,'wow'],[2.4,'cheese']]),ang=[4,1,-4,0],focus=[[0,520,1000,1.22],[1.6,560,1060,1.0],[f-e,520,1100,1.08]])
X(t0=f,kind="end",leak=1,ps="P.S. The dog got one too. 🐕",psAt=1.4)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,say=[],k=None,time=None,freeze=None,ph=.25,kThrow=.5,hitAt=1.2,mood=dict(y=[[0,'nerv']],k=[[0,'cheese']]),focus=[[0,500,1080,1.15]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="woolly",cover=dict(k="SAT 6 FEB · SNOW DAY",h="You forgot to swap it.<br><em>Now it’s a crop top.</em>",size=72,y=270,t=2000.9),
 caps=dict(h1="You forgot to swap it.\n*Now it’s a crop top.*",h2="Swap it by *9 January.*\nAges away, you thought.",m2="9 January, 10:00. *Ping.*\nYou swap it for a large.",r1="Same snowball fight.\n*Belly stays in.*",cta="Weeks ahead or tomorrow.\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
