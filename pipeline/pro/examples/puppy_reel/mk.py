import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="pupdoor",mode="wrong",capY=1462,cy=1000,k="CHRISTMAS DAY",time="FRI 25 DEC · 19:40",stampOut=b-.6,px=540,py=1660,ps=1.05,
 fam=[dict(who="Mum",av="🎅",bg="#ffe3e8",t="Has anyone walked Pip? 🐶",time="19:38",at=1.3,y=560),dict(who="Maya",av="🦄",bg="#e7e2ff",t="He's still at the door 😐",time="19:40",at=2.9,y=740)],
 ang=[-4,2,3,0],focus=[[0,540,1340,1.55],[1.2,540,1320,1.5],[3.0,540,1200,1.08],[b,540,1180,1.04]])
c=D('m1',.3)
X(t0=b,kind="pupdoor",mode="wrong",capY=1462,cy=900,px=540,py=1660,ps=1.05,
 fam=[dict(who="Gran",av="👵",bg="#fff1c9",t="The film finished at six, love 🙂",time="19:41",at=1.0,y=470)],
 tag="STILL WAITING",tagAt=1.9,tagCol="#e8304a",tagY=330,tagX=220,
 ang=[5,1,-3,0],focus=[[0,255,650,1.7],[.7,255,650,1.66],[1.6,540,1320,1.12],[c-b,540,1320,1.1]])
d=D('m3',.3)
MSG="“Every day at 4pm, remind me: walk Pip 🐶”";REP="Got it! ✅<br>Every day · 16:00<br>🐶 Walk Pip<br>until you say stop"
X(t0=c,kind="chat",pupbed=1,cap=0,clock="19:42",day="TODAY",ang=[-16,9,-5,5],head=dict(k="CAN IT REMIND ME EVERY DAY?",h="Yes. Until you say stop.",at=.1),
 msgs=[dict(me=1,text=MSG,at=1.2,tm="19:42"),dict(me=0,text=REP,at=3.4,tm="19:42")])
e=D('r1',.3)
X(t0=d,kind="chat",pupbed=1,cut=0,cap=0,clock="16:00",day="SAT 26 DEC",ang=[-8,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="BOXING DAY · 16:00",h="Ping. You grab the lead.",at=.1),notif=["16:00","🐶 Walk Pip"],notifAt=.25,
 msgs=[dict(me=1,text=MSG,at=-1,tm="19:42"),dict(me=0,text=REP,at=-1,tm="19:42")])
f=D('cta',.3)
X(t0=e,kind="pupdoor",mode="ok",capY=1462,cy=1080,px=640,py=1650,ps=.95,k="SAME DOOR ✓",time="SAT 26 DEC · 17:10",stampOut=1.3,
 tag="WALKED ✓",tagAt=1.7,tagCol="#1f9d55",tagY=330,tagX=220,
 ang=[-4,1,4,0],focus=[[0,255,700,1.55],[1.0,255,700,1.5],[2.4,580,1420,1.14],[f-e,580,1410,1.1]])
X(t0=f,kind="end",leak=1,ps="P.S. He still eats paper crowns. 👑",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,fam=[],focus=[[0,610,1330,1.34]],ang=[0,0,0,0],cy=1120);X(**cv)
cv2=dict(sc[4]);cv2.update(t0=3000,t1=3010,k=None,time=None,tag=None,focus=[[0,560,1250,1.05]],ang=[0,0,0,0],cy=1000);X(**cv2)
json.dump(dict(theme="paper",cover=dict(k="CHRISTMAS PUPPY · DAY ONE",h="He's been at the door <em>since lunch.</em>",size=96,y=300,t=2000.6),
 caps=dict(h1="Christmas puppy. Day one.\n*Holding his own lead.*",h2="“After the film.”\n*It finished at six.*",m2="Every day?\n*Yes. Until you say stop.*",m3="Four o'clock. *Ping.*\nYou grab the lead.",r1="Same door.\n*Lead on the hook.*",cta="Walk him every day.\n*Just tell Memopai.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
