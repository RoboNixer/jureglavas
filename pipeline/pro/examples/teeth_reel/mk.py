import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('m1',.3)
X(t0=0,cut=0,kind="teeth",mode="left",capY=1462,cy=960,k="BOXING DAY",time="SAT 26 DEC · 11:10",stampOut=b-1.0,goAt=1.4,
 say=[dict(t="Bye, Gran! 👋",at=1.0,out=b-.1,x=560,y=520,tail="l",fs=50)],
 ang=[-4,2,3,0],focus=[[0,540,820,1.55],[1.2,540,780,1.35],[2.6,540,700,1.05],[b,540,690,1.0]])
c=L['m2']['t0']-.25
MSG="Remind Gran at 10:30: pack your teeth, glasses + tablets 🦷👓💊";REP="Got it! ✅ I'll ask Gran to accept.<br>Today · 10:30 🦷"
X(t0=b,kind="chat",cap=0,knit=1,clock="08:15",day="TODAY · SAT 26 DEC",ang=[-16,9,-5,5],
 head=dict(k="⏪ REWIND · 08:15",h="Remind Gran.",s="you're at the sales by ten",at=.1),
 msgs=[dict(me=1,text=MSG,at=.5,tm="08:15"),dict(me=0,text=REP,at=2.6,tm="08:15")])
d=round(L['m2']['t0']+1.75,3)
X(t0=round(c,3),kind="thread",cap=0,dk=1,atm="sunday",group=dict(name="Memopai",sub="reminder friend",av="🔔"),
 k="GRAN'S PHONE · 08:16",time="She taps <em>Accept.</em> Once.",ang=[7,6,-2,2],roll=[1.5,0],
 msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Gran 👋 Your grandchild asked me to remind you:",rem="🦷 Pack teeth, glasses + tablets · today 10:30",tapAt=.9),at=.2,tm="08:16",typ=0)])
f=D('cta',.3)
X(t0=d,kind="teeth",mode="packed",capY=1462,cy=960,goAt=f-d-1.3,
 pings=[dict(time="10:30",t="🦷 Pack your teeth, glasses + tablets",at=.15,y=320,out=2.3)],
 tag="PACKED ✓",tagAt=1.3,tagCol="#12894a",tagY=1150,tagX=560,
 ang=[3,1,-3,0],focus=[[0,540,820,1.3],[1.8,540,800,1.2],[3.0,535,750,1.6],[f-d,555,745,1.78]])
X(t0=f,kind="end",leak=1,ps="P.S. The teeth went home too. 🦷👋",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],goAt=None,focus=[[0,540,800,1.3]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="game",cover=dict(k="BOXING DAY",h="Gran went home.<br>Her <em>teeth</em> didn't.",size=96,y=300,t=2000.6),
 caps=dict(h1="Gran goes home today...\n*her teeth stay for New Year.*",m2="10:30. *Ping.*\nShe packs.",r1="And Gran smiles...\n*all the way home.*",cta="Someone leaving today?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
