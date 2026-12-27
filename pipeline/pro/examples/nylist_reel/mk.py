import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d=.3:round(L[t]['t0']-d,3)
b=D('m1')
X(t0=0,cut=0,kind="resfridge",capY=1500,cy=960,k="EVERY 1 JANUARY",time="SINCE 2019",stampOut=L['h2']['t0']+1.6,slapAt=1.0,newYear=2027,
 say=[dict(t="Ooh, a new one. 🙂",x=380,y=930,fs=50,at=.05,tail='r',out=5.2)],
 mood={'y':[[0,'nerv'],[1.3,'cheese'],[3.2,'nerv']],'p':[[0,'dead']]},
 tag="A LIST CAN'T PING",tagAt=L['h2']['t0']+2.0,tagY=330,tagX=170,
 ang=[-4,2,3,0],focus=[[0,540,1000,1.12],[2.6,540,1040,1.0],[5.6,540,900,1.16],[b,530,860,1.22]])
c=D('m3');m2=L['m2']['t0']-b
X(t0=b,kind="signup",cap=0,clock="11:02",steps=[m2+1.9,m2+4.0,m2+5.4],doneAt=m2+6.15,num="7700 900123",
 heads=[[0,"NO NEW APP · IT'S IN WHATSAPP","How do I start?"],[m2,"STEP 1","memopai.com"],[m2+1.9,"STEP 2","Pick a plan"],[m2+4.0,"STEP 3","Your number"],[m2+5.4,"STEP 4","Pay. Cancel anytime."]],
 ang=[18,10,-6,4],roll=[3,-1])
d=D('m4')
MSG="“Every Sunday at 6pm, remind me: call Gran 📞”";REP="Got it! ✅<br>Every Sunday · 18:00 🔁<br>📞 Call Gran"
X(t0=c,kind="chat",cap=0,clock="11:04",day="FRI 1 JAN",ang=[-16,9,-5,5],head=dict(k="STEP 5 · SAY HI",h="Then just say it.",at=.1),
 msgs=[dict(me=1,text="Hi 👋",at=.5,tm="11:04"),dict(me=1,text=MSG,at=1.9,tm="11:04"),dict(me=0,text=REP,at=3.9,tm="11:04")])
e=D('r1')
X(t0=d,kind="chat",cut=0,cap=0,clock="18:00",day="SUN 3 JAN",ang=[-8,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="SUNDAY · 18:00",h="Ping. You call.",at=.1),notif=["18:00","📞 Call Gran"],notifAt=.25,
 msgs=[dict(me=1,text="Hi 👋",at=-1,tm="11:04"),dict(me=1,text=MSG,at=-1,tm="11:04"),dict(me=0,text=REP,at=-1,tm="11:04")])
f=D('cta')
X(t0=e,kind="resfridge",mode="ok",capY=1500,cy=960,k="SAME FRIDGE ✓",time="2027",stampOut=1.6,
 tag="ONE LIST ✓",tagAt=1.5,tagCol="#1f9d55",tagY=330,tagX=170,mood={'y':[[0,'cheese']],'p':[[0,'cheese']]},
 ang=[-4,1,4,0],focus=[[0,560,900,1.45],[1.3,560,920,1.35],[2.6,540,1040,1.02],[f-e,540,1040,1.0]])
X(t0=f,kind="end",leak=1,ps="P.S. The old lists? Recycled. ♻️",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],tag=None,slapAt=-5,focus=[[0,540,1060,1.05]],ang=[0,0,0,0],cy=1060);X(**cv)
cv2=dict(sc[4]);cv2.update(t0=3000,t1=3010,k=None,time=None,tag=None,focus=[[0,540,1000,1.05]],ang=[0,0,0,0]);X(**cv2)
json.dump(dict(theme="game",cover=dict(k="EVERY 1 JANUARY · SINCE 2019",h="Same list. <em>Every year.</em>",size=110,y=300,t=2000.6),
 caps=dict(h1="Your New Year's list.\n*Same as last year.*",h2="Call Gran. Dentist.\nBut a list *can't ping you.*",r1="Same fridge.\n*One list. It pings.*",cta="Start your year at\n*memopai.com*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
