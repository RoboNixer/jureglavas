import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
a1=D('h2',.3)
X(t0=0,kind="orbit",path="M860 330 C 770 600, 630 780, 580 930 S 620 1080, 700 1120",k="MARS",time="1999",flyAt=.15,flyDur=4.4,burnAt=4.3,count=[0,125000000,.5,3.2],k2="NASA · LOST AT MARS",cY=520,
  ang=[-6,3,5,0],capY=1462,focus=[[0,860,360,1.3],[1.7,820,430,1.25],[3.3,690,800,1.12],[a1,620,1000,1.0]])
b=D('h4',.3)
X(t0=a1,kind="orbit",k="MARS",time="1999",flyAt=.1,flyDur=2.5,burnAt=2.45,pathAt=.1,pathDur=.8,labs=1,labAt=.6,units=[["TEAM A","POUNDS"],["TEAM B","NEWTONS"]],unitAt=.25,uY=530,
  tag="SIGNAL LOST 📡",tagAt=2.9,tagY=1240,tagX=300,src="Sources: Reuters · IEEE Spectrum · Guinness",srcAt=.8,srcY=1390,capY=1462,ang=[5,2,-4,0],focus=[[0,640,1080,1.08],[b-a1,600,1040,.98]])
c=D('s1',.3)
X(t0=b,kind="lock",date="Sunday, 20 December",time="19:40",gap=.9,capY=1530,cut=0,items=[
  ["❤️","#e11d48","Gran","Landing Christmas Eve, 18:00 ✈️ You’re collecting me? 😘","19:40"],
  ["👍","#25d366","You","Of course! I’ll remember 😇","19:41"],
  ["📝","#64748b","Your notes","Gran: airport… sometime? 🙃","19:42"]])
MS=dict(me=1,text="Thursday at 5, remind me: pick up Gran from the airport ✈️",at=.35,tm="19:43")
d=D('s2',.3)
X(t0=c,kind="chat",cap=0,leak=1,clock="19:43",day="TODAY",ang=[16,9,4,4],scroll=860,cab=1,
  head=dict(k="NO NEW APP",h="Just text it.",s="in WhatsApp, like a friend",at=.1),
  msgs=[MS,dict(me=0,text="Got it! ✅<br>Thu 24 Dec · 17:00<br>✈️ Pick up Gran from the airport",at=2.6,tm="19:43")])
f=D('cta',.35)
X(t0=d,kind="lock",date="Thursday, 24 December",time="17:00",gap=.9,capY=1530,items=[
  ["✈️","#25d366","Memopai","Pick up Gran from the airport ✈️","17:00"]],tag="GRAN: COLLECTED ✓",tagAt=1.9,tagCol="#1f8a5b",tagY=1180,tagX=300)
X(t0=f,kind="end",leak=1,ps="P.S. Gran’s sign said: in metric. 📏",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="orbit",flyAt=-1.2,flyDur=4.4,burn=0,ang=[0,0,0,0],focus=[[0,560,980,1.08]])
json.dump({"theme":"led",
 "cover":{"k":"MARS · 1999","h":"NASA lost a $125M spacecraft.<br><em>One tiny detail.</em>","size":92,"y":290,"t":2001.6,"board":1},
 "caps":{"h1":"NASA lost a $125M spacecraft\n*over one tiny detail.*",
  "h2":"Pounds vs newtons.\n*Nobody converted.*",
  "h4":"Gran lands at 18:00.\n*You: ‘I’ll remember.’*",
  "s1":"Text Memopai, like a friend.",
  "s2":"17:00 ping. *You’re at arrivals.*",
  "cta":"Don’t lose Gran at arrivals.\n*Just text Memopai.*"},
 "scenes":sc},open('scenes.json','w'),ensure_ascii=False,indent=1)
