import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('f1',.25);c=D('f2',.25);d=D('m1',.35);f=D('s1',.35);g=D('s2',.25);r=D('s3',.25);e=D('cta',.3)
X(t0=0,cut=0,kind="mission",capY=1462,cy=960,led="7 DAYS",clk=15132,
 say=[dict(t="Earth to you. Come in. 🙂",at=.5,x=196,y=500,tail="r",fs=54)],
 ang=[-6,3,5,0],focus=[[0,540,1010,1.15],[1.3,540,1000,1.12],[2.7,540,972,.98],[b,540,975,1.02]],mood=dict(d=[[0,"dead"]]))
X(t0=b,kind="probe",capY=1462,cy=960,src="Voyager 2 · April 1978",srcAt=.3,days=[1,7,round(L['f1']['t1']-b-2.6,2),2.3],k2="No message from Earth",cY=390,
 mood=dict(p=[[0,"sideL"],[2.6,"nerv"]]),ang=[8,3,-5,0],focus=[[0,430,900,1.22],[2.2,540,960,1.0],[c-b,560,980,1.08]])
X(t0=c,kind="probe",capY=1462,cy=960,spareAt=2.45,say=[dict(t="Is it... me? 🥺",at=.35,x=280,y=500,tail="r",fs=58)],
 mood=dict(p=[[0,"sad"]]),ang=[-5,2,4,0],focus=[[0,540,960,1.02],[d-c,556,975,1.2]])
X(t0=d,kind="mission",mode="alone",capY=1462,cy=960,led="7 DAYS",clk=20471,taps=[.75,1.05,2.75,3.0],
 say=[dict(t="Is this thing working?",at=2.3,x=262,y=436,tail="r",fs=50)],
 ang=[5,2,-3,0],focus=[[0,540,980,1.04],[2.0,540,1000,1.16],[f-d,540,1005,1.24]])
X(t0=f,kind="chat",cap=0,radar=1,clock="21:04",day="TODAY",ang=[16,9,-5,4],z=60,
 head=dict(k="FIX IT IN 10 SECONDS",h="Just <em>say it.</em>",s="Memopai: reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="“Every Wednesday at 7, remind me: ring Mum ☎️”",at=.6,tm="21:04"),dict(me=0,text="Got it! ✅<br>Every Wednesday · 19:00",at=3.9,tm="21:04")])
X(t0=g,kind="lock",date="Wednesday",time="19:00",gap=1.0,capY=1462,items=[["☎️","#25d366","WhatsApp · Memopai","Ring Mum","now"]],tag="YOU RING HER ✓",tagAt=1.75,tagCol="#d92f3a",tagY=1345,tagX=250)
X(t0=r,kind="mission",mode="ok",capY=1462,cy=960,joy=.25,clk=1,k="WEDNESDAY · 19:01",time="WE HAVE CONTACT!",
 ang=[-5,3,5,0],focus=[[0,540,960,1.2],[.9,540,970,.98],[e-r,540,968,1.02]])
X(t0=e,kind="end",leak=1,ps="P.S. Dad kept the colander on. 🙂",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,say=[],focus=[[0,540,800,1.04]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="dymo",cover=dict(k="DAY 7 · YOU HAVEN'T RUNG",h="Mum's opened<br><em>mission control.</em>",size=88,y=300,t=2000.9),
 caps=dict(h1="A week without a call.\n*So: mission control.*",f1="1978: Voyager 2 hears\n*nothing. For a week.*",f2="So it decided... it was\n*its own radio.*",m1="She thought it was...\n*her phone.*",s2="19:00. *Ping.*\nAnd you ring.",s3="Mission control?\n*Goes wild.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
