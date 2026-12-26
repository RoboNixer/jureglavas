import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="softplay",capY=1500,cy=1000,k="GRAN'S 80TH",time="SUN 10 JAN · 13:00",stampOut=b-.5,
 say=[dict(t="Lovely… ball pit, dear 🙂",x=250,y=560,fs=50,at=.05)],
 mood={0:'nerv',1:'dead',2:'nerv'},
 ang=[-4,2,3,0],focus=[[0,540,1230,1.45],[1.4,540,1200,1.35],[3.2,540,1080,1.02],[b,540,1060,.98]])
c=D('m1',.3)
X(t0=b,kind="luigis",mode="closed",capY=1500,cy=960,k="⏪ REWIND · BOXING DAY",time="SAT 26 DEC · 23:40",stampOut=c-b-.4,
 tag="CLOSED",tagAt=1.6,tagCol="#e8304a",tagY=520,tagX=200,
 ang=[5,1,-3,0],focus=[[0,540,760,1.5],[1.4,540,780,1.4],[2.6,620,1080,1.05],[c-b,620,1100,1.0]])
d=D('m3',.3)
MSG="“Monday at 10, remind me: call Luigi's, book Gran's 80th, table for 8 🎂”";REP="Got it! ✅<br>Mon 28 Dec · 10:00<br>📞 Call Luigi's: Gran's 80th"
X(t0=c,kind="chat",cap=0,clock="23:41",day="SAT 26 DEC",ang=[-16,9,-5,5],head=dict(k="DOES IT WORK AT MIDNIGHT?",h="Yes. It's on 24/7.",at=.1),
 msgs=[dict(me=1,text=MSG,at=1.2,tm="23:41"),dict(me=0,text=REP,at=3.6,tm="23:41")])
e=D('r1',.3)
X(t0=d,kind="chat",cut=0,cap=0,clock="10:00",day="MON 28 DEC",ang=[-8,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="MONDAY · 10:00",h="Ping. You call. Table for 8.",at=.1),notif=["10:00","📞 Call Luigi's: Gran's 80th"],notifAt=.25,
 msgs=[dict(me=1,text=MSG,at=-1,tm="23:41"),dict(me=0,text=REP,at=-1,tm="23:41")])
f=D('cta',.3)
X(t0=e,kind="luigis",mode="ok",capY=1500,cy=1060,k="SAME FAMILY ✓",time="SUN 10 JAN · 13:00",stampOut=1.4,
 tag="BOOKED ✓",tagAt=1.8,tagCol="#1f9d55",tagY=330,tagX=200,mood={0:'cheese',1:'cheese',2:'cheese'},
 ang=[-4,1,4,0],focus=[[0,540,1180,1.5],[1.2,540,1180,1.42],[2.6,540,1060,1.04],[f-e,540,1050,1.0]])
X(t0=f,kind="end",leak=1,ps="P.S. The ball pit misses her. 🙂",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],focus=[[0,540,1140,1.2]],ang=[0,0,0,0],cy=1250);X(**cv)
cv2=dict(sc[4]);cv2.update(t0=3000,t1=3010,k=None,time=None,tag=None,focus=[[0,540,1080,1.05]],ang=[0,0,0,0],cy=1000);X(**cv2)
json.dump(dict(theme="party",cover=dict(k="GRAN'S 80TH · YOU BOOKED IT",h="She's at the <em>kids' table.</em>",size=104,y=300,t=2000.6),
 caps=dict(h1="Gran's 80th.\n*At the kids' table.*",h2="Rewind. Midnight.\n*They're closed.*",m2="At midnight?\n*Yes. It's on 24/7.*",m3="Monday, 10:00. *Ping.*\nYou call.",r1="Proper table.\n*Nobody's knees on it.*",cta="Book it on time.\n*Just tell Memopai.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
