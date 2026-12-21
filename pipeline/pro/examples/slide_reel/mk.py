import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.32)
A=dict(kind="wslide",mode="suit",capY=1462,cy=960,k="FAMILY SWIM · STRAIGHT FROM WORK",time="TUE 18:10",gy=1300,gs=1.02,v=.5,sway=70,splashAt=b-.34,
 mood=dict(y=[[0,'nerv'],[3.0,'dead'],[4.4,'wow']],k=[[0,'cheese'],[2.45,'sideR'],[4.2,'cheese']]),
 say=[dict(t="Dad. Your trunks? 🩳",at=2.45,out=b-.5,x=430,y=500,tail="l",fs=50)],
 ang=[-4,1,4,0],focus=[[0,540,860,1.5],[1.4,540,880,1.36],[2.5,540,960,1.0],[b,540,975,1.06]])
X(t0=0,cut=0,**A)
c=D('m1',.32)
rows=lambda *t:[["Her goggles",t[0]],["Her armbands",t[1]],["Her towel",t[2]],["Your trunks",t[3]]]
X(t0=b,kind="wspack",capY=1462,cy=960,k="THAT MORNING",time="07:00",go=[[.5,0],[2.1,1],[2.95,2]],rows=rows(1.15,2.75,3.6,None),alarmAt=3.75,
 mood=dict(y=[[0,'cheese'],[4.6,'sideR']]),ang=[5,1,-4,0],focus=[[0,470,1010,1.22],[1.0,540,960,1.02],[3.5,540,960,1.02],[4.3,800,960,1.5],[c-b,810,950,1.56]])
d=D('m2',.32)
X(t0=c,kind="chat",cap=0,pool=1,clock="21:14",day="THIS TIME",ang=[-18,10,-6,6],head=dict(k="TEXT IT LIKE A FRIEND",h="One text. Done.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every Tuesday at 7, remind me: pack my swimming trunks 🩳",at=.4,tm="21:14"),dict(me=0,text="Got it! ✅ Every Tuesday · 07:00<br>🩳 Pack your swimming trunks",at=1.9,tm="21:14")])
e=D('r1',.32)
X(t0=d,kind="wspack",capY=1462,cy=960,k=None,time=None,pings=[dict(time="07:00",t="🩳 Pack your trunks",at=.1,out=1.9,y=300)],go=[[1.75,4]],rows=rows(-1,-1,-1,2.4),
 mood=dict(y=[[0,'sideR'],[1.7,'cheese']]),ang=[-4,1,4,0],focus=[[0,720,960,1.2],[1.2,700,960,1.16],[2.1,540,985,1.02],[e-d,540,985,1.05]])
f=D('cta',.32)
X(t0=e,kind="wslide",mode="ok",capY=1462,cy=960,k="NEXT TUESDAY",time="18:10 ✓",stampOut=1.7,gy=1262,gs=1.02,v=.56,sway=78,
 mood=dict(y=[[0,'cheese'],[2.75,'sideL']],k=[[0,'cheese'],[2.3,'dead']]),say=[dict(t="Dad. The tie. 😐",at=2.3,out=f-e-.05,x=430,y=500,tail="l",fs=56)],
 ang=[4,1,-4,0],focus=[[0,540,960,1.0],[1.5,540,950,1.06],[2.3,540,960,1.02],[f-e,560,900,1.2]])
X(t0=f,kind="end",leak=1,ps="P.S. The suit's still drying. 👔",psAt=1.4)
for i,s in enumerate(sc): s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(A);cv.update(t0=2000,t1=2010,say=[],k=None,time=None,splashAt=None,sway=20,gy=1395,mood=dict(y=[[0,'nerv']],k=[[0,'cheese']]),focus=[[0,540,960,1.06]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="pool",cover=dict(k="YOU PACKED EVERYONE’S SWIM THINGS",h="Except yours.<br><em>Nice suit.</em>",size=104,y=280,t=2000.9),
 caps=dict(h1="You packed for everyone.\n*Except yourself.*",h2="Your trunks?\n*Still on the radiator.*",m2="Tuesday, 07:00. *Ping.*\nTrunks: packed.",r1="Proper trunks.\n*Nobody mentions the tie.*",cta="Packing for everyone?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
