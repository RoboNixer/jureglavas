import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="scilly",sx=380,capY=1462,cy=960,ang=[-6,4,6,2],focus=[[0,420,860,1.32],[2.2,480,920,1.12],[b,540,960,1.0]],
  yrs=[1651,1986,.5,4.2],k2="1651 → TODAY",cY=318,pin="ISLES OF SCILLY",pinAt=1.0,pinY=1180,
  seal=dict(t="NO PEACE TREATY",at=3.2,y=1250,fs=92,col="#ff4a5e"))
c=D('h3',.2)
X(t0=b,kind="treaty",capY=1462,cy=960,ang=[6,6,-4,2],focus=[[0,540,800,1.12],[c-b,540,900,1.0]],
  c1=dict(k="THE STORY GOES · 1651",t="DECLARATION OF WAR",d="Netherlands v. Isles of Scilly",seal="NL"),c1y=760,
  count=[0,335,.6,3.6," YEARS"],k2="NO PEACE TREATY FOR",cY=318,tag="SHOTS FIRED: 0",tagAt=1.6,tagY=1030,tagX=190,tagCol="#e8304a")
d=D('y1',.25)
X(t0=c,kind="treaty",capY=1462,cy=960,ang=[-4,4,4,2],focus=[[0,540,940,1.06],[d-c,540,980,1.0]],
  c1=dict(k="THE STORY GOES · 1651",t="DECLARATION OF WAR",d="Netherlands v. Isles of Scilly",seal="NL"),c1y=700,
  c2=dict(k="17 APRIL 1986",t="PEACE TREATY",d="Signed. Finally.",col="#1f6b3e",sign=1,seal="✓",sealCol="#2f9e5f"),c2y=1130,c2At=.15,signAt=.9,
  seal=dict(t="335 YEARS LATER",at=1.9,y=330,fs=96,col="#2fd67b"))
f=D('s1',.3)
X(t0=d,kind="lock",date="Saturday, 26 December",time="17:58",gap=.7,capY=1462,
  items=[["🏋️","#e94e3c","Bank","−€34.00 · PULSE GYM","1 Dec"],["🏋️","#e94e3c","Bank","−€34.00 · PULSE GYM","1 Nov"],["📝","#f2c14e","Notes","cancel gym!! (since March)","Mar"]],
  tag="STILL PAYING · €306",tagAt=2.6,tagCol="#e8304a",tagY=330,tagX=250)
g=D('s2',.3)
X(t0=f,kind="chat",cap=0,leak=1,desk=1,clock="18:01",day="TONIGHT · SAT 26 DEC",ang=[-14,8,-4,4],
  head=dict(k="TONIGHT · 18:01",h="Say it <em>once.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
  msgs=[dict(me=1,text="Tomorrow at 10, remind me: cancel the gym 🏋️",at=.4,tm="18:01"),
        dict(me=0,text="Got it! ✅<br>Sun 27 Dec · 10:00",at=1.5,tm="18:01")])
hh=D('s3',.3)
X(t0=g,kind="lock",date="Sunday, 27 December",time="10:04",gap=.9,capY=1462,
  items=[["🏋️","#25d366","Memopai","Cancel the gym 🏋️","10:00"],["✅","#2fd67b","Pulse Gym","Membership cancelled ✓","10:04"]],
  tag="CANCELLED ✓",tagAt=1.7,tagCol="#1fa35a",tagY=330,tagX=280)
e=D('cta',.35)
X(t0=hh,kind="scilly",mode="peace",capY=1462,cy=960,sx=360,ss=.6,goAt=1.2,ang=[6,4,-6,2],focus=[[0,520,900,1.15],[e-hh,540,960,1.0]],
  seal=dict(t="PEACE ✓",at=.8,y=1240,fs=120,col="#2fd67b"))
X(t0=e,kind="end",leak=1,ps="P.S. The gym emailed: 'We miss you!' 🙂",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="scilly",sx=380,cy=960,ang=[0,4,0,4],focus=[[0,460,900,1.15]])
out=dict(theme="fret",cover=dict(k="A TRUE STORY · 1651",h="A war nobody<br><em>remembered to end.</em>",size=104,y=290,t=2000.55,shade=1),
 caps={"h1":"1651: a war starts.\n*Then everyone forgets it.*","h2":"No shots. *No peace treaty.*\nFor 335 years.","h3":"1986: *someone finally\nsigned it.*",
 "y1":"You quit the gym in March.\n*It still takes €34 a month.*","s1":"Text it tonight,\n*like you’d text a friend.*","s2":"Tomorrow, 10:00: ping.\n*You cancel.*","s3":"Their ‘later’: 335 years.\n*Yours: one day.*"},scenes=sc)
json.dump(out,open('scenes.json','w'),ensure_ascii=False,indent=1)
