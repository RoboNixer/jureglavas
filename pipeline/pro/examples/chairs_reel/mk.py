import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('m1',.3)
X(t0=0,cut=0,kind="buckets",mode="wrong",capY=1462,cy=960,k="SUNDAY LUNCH · NEXT DOOR",time="SUN 27 DEC · 13:00",stampOut=b-1.0,
 say=[dict(t="No rush, love. 🙂",at=.5,out=b-.1,x=520,y=640,tail="l",fs=50)],
 mood={0:'nerv',1:'dead',2:'nerv'},
 ang=[-4,2,3,0],focus=[[0,400,900,1.45],[1.6,480,940,1.25],[3.2,540,960,1.02],[b,540,960,1.0]])
c=L['m2']['t0']-.25
MSG="Remind Leo at 11: carry Sandra's 6 chairs back across the road 🪑";REP="Got it! ✅ I'll ask Leo to accept.<br>Today · 11:00 🪑"
X(t0=b,kind="chat",cap=0,linen=1,clock="09:00",day="TODAY · SUN 27 DEC",ang=[-16,9,-5,5],
 head=dict(k="⏪ REWIND · 09:00",h="Remind Leo.",s="your son never reads your texts",at=.1),
 msgs=[dict(me=1,text=MSG,at=.5,tm="09:00"),dict(me=0,text=REP,at=2.8,tm="09:00")])
d=round(L['m2']['t0']+1.6,3)
X(t0=round(c,3),kind="thread",cap=0,dk=1,atm="ledroom",group=dict(name="Memopai",sub="reminder friend",av="🔔"),
 k="LEO'S PHONE · 09:01",time="He taps <em>Accept.</em> Once.",ang=[7,6,-2,2],roll=[1.5,0],
 msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Leo 👋 Your mum asked me to remind you:",rem="🪑 Carry Sandra's 6 chairs back · today 11:00",tapAt=.9),at=.2,tm="09:01",typ=0)])
f=D('cta',.3)
X(t0=d,kind="buckets",mode="ok",capY=1462,cy=960,leoAt=[.3,4.2],clock=[13,0],
 pings=[dict(time="11:00",t="🪑 Leo: carry Sandra's 6 chairs back",at=.1,y=320,out=2.2)],
 tag="CHAIRS BACK ✓",tagAt=2.5,tagCol="#12894a",tagY=1235,tagX=420,
 ang=[3,1,-3,0],focus=[[0,560,700,1.45],[2.4,545,820,1.15],[3.6,540,960,1.0],[f-d-1.2,330,1000,1.2],[f-d,300,1010,1.3]])
X(t0=f,kind="end",leak=1,ps="P.S. The bucket's back in the shed. 🪣",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],stampOut=None,focus=[[0,540,880,1.0]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="led",cover=dict(k="SUNDAY LUNCH",h="Their chairs? At yours.<br>Lunch? On a <em>bucket.</em>",size=70,y=300,t=2000.6,board=1),
 caps=dict(h1="Their chairs are at yours...\n*lunch is on a bucket.*",m2="11:00. *Ping.*\nLeo carries them back.",r1="And Grandad comes down...\n*off the ladder.*",cta="Borrowed something?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
