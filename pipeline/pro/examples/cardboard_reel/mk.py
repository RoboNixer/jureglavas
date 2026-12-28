import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.2);c=D('h3',.35);d=D('s1',.3);f=D('s2',.25);g=D('s3',.25);o=D('s4',.45);e=D('cta',.3)
X(t0=0,cut=0,kind="cutout",set="beach",hat=1,capY=1452,cy=960,k="JULY · IF YOU FORGET",time="You: at work 😩",stampOut=2.75,tipAt=3.35,mood=dict(m=[[0,"cheese"],[3.4,"wow"],[4.6,"cheese"]],k=[[0,"dead"],[3.5,"sideL"]]),
 say=[dict(t="He's much more relaxed. 🙂",at=.5,out=b-.1,x=190,y=506,tail="l",fs=52)],
 ang=[-6,3,5,0],focus=[[0,540,960,1.16],[1.5,540,960,1.06],[3.2,540,970,1.0],[b,540,970,1.03]])
X(t0=b,kind="cutout",set="beach",hat=1,cream=1,gull=.7,capY=1452,cy=960,mood=dict(m=[[0,"sideR"],[1.3,"wow"],[2.6,"cheese"]],k=[[0,"sideL"],[1.3,"wow"],[2.4,"dead"]]),
 ang=[5,1,-4,0],focus=[[0,540,1100,1.4],[1.1,540,920,1.1],[2.2,540,900,1.18],[c-b,540,900,1.24]])
X(t0=c,kind="cutout",set="bed",capY=1452,cy=960,k="THAT NIGHT",time="Bedtime story? 📖",stampOut=2.5,mood=dict(k=[[0,"cheese"],[1.2,"sideR"],[3.0,"sad"]]),
 say=[dict(t="Dad? Your turn.",at=2.75,x=170,y=560,tail="l",fs=62)],
 ang=[-5,2,3,0],focus=[[0,540,980,1.0],[2.6,520,970,1.12],[d-c,470,960,1.36]])
X(t0=d,kind="chat",cap=0,postcards=1,clock="20:04",day="TODAY · MON 28 DEC",ang=[14,8,-4,4],z=60,
 head=dict(k="⏪ REWIND · TONIGHT",h="Text it <em>tonight.</em>",s="Memopai: reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,text="Monday at 9, remind me: book 2 weeks off in July 🏖️",at=.7,tm="20:04"),dict(me=0,text="Got it! ✅<br>Mon 4 Jan · 09:00 🏖️",at=2.6,tm="20:04")])
X(t0=f,kind="lock",date="Monday, 4 January",time="09:00",gap=1.55,capY=1452,items=[["🏖️","#25d366","WhatsApp · Memopai","Book two weeks off in July","now"],["💼","#5b3fa8","Boss","Two weeks in July? Approved 👍","09:12"]],tag="YOU ASKED IN TIME ✓",tagAt=2.6,tagCol="#f0342a",tagY=330,tagX=200)
X(t0=g,kind="cutout",set="beach",real=1,capY=1452,cy=960,k="JULY · SAME BEACH",time="You: at the beach 🏖️",stampOut=1.55,mood=dict(m=[[0,"cheese"]],k=[[0,"wow"],[1.4,"cheese"]],y=[[0,"cheese"]]),
 say=[dict(t="You move! 🥹",at=1.7,x=470,y=520,tail="r",fs=62)],ang=[6,2,-5,0],focus=[[0,540,960,1.25],[1.5,540,960,1.02],[o-g,540,960,1.1]])
X(t0=o,kind="cutout",set="office",capY=1452,cy=960,k="MEANWHILE",time="Your desk 💼",stampOut=1.5,mood=dict(b=[[0,"dead"],[1.0,"sideR"],[2.2,"dead"]]),
 say=[dict(t="Great meeting. 🙂",at=1.6,x=150,y=575,tail="l",fs=54)],ang=[-6,2,4,0],focus=[[0,540,980,1.0],[1.5,540,960,1.08],[e-o,520,950,1.12]])
X(t0=e,kind="end",leak=1,ps="P.S. He's up for a promotion. 🏆",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(**dict(sc[0],t0=2000,t1=2010,say=[],k=None,time=None,tipAt=None,mood=dict(m=[[0,"cheese"]],k=[[0,"dead"]]),ang=[0,0,0,0],focus=[[0,540,800,1.02]]))
json.dump(dict(theme="parasol",cover=dict(k="TIME OFF: NOT BOOKED",h="You forgot. So they took<br><em>a cardboard you.</em>",size=74,y=290,t=2001.6),
 caps=dict(h1="You forgot to book time off.\nThey took *cardboard you.*",h2="Two cocktails.\n*Zero emails.*",h3="But at bedtime...\nshe asks *him.*",s2="It pings.\nYou *ask your boss.*",s3="Same beach.\nThis time, it's *really you.*",s4="Cardboard you?\n*Covering for you at work.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
