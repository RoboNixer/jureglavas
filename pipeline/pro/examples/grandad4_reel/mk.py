import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.25);c=D('f1',.25);d=D('s1',.3)
X(t0=0,cut=0,kind="snooze",capY=1462,cy=960,k="YOUR ARMCHAIR · DAY 4",time="Grandad. Asleep.",stampOut=3.3,
 say=[dict(t="Five more minutes. 🙂",at=.5,x=270,y=486,tail="l",fs=52)],
 ang=[-6,3,5,0],focus=[[0,520,960,1.22],[1.7,520,980,1.16],[3.0,540,1060,1.0],[b,540,1070,1.02]])
g=(c-b-.8)/3
X(t0=b,kind="snooze",capY=1462,cy=960,days=[[.12+i*g,i+1] for i in range(4)],hoov=0,ang=[5,2,-4,0],focus=[[0,600,860,1.3],[c-b,560,880,1.42]])
X(t0=c,kind="museum",capY=1462,cy=960,src="British Museum · Guinness World Record",srcAt=.6,yrs=[1846,1850,round(L["f1"]["t1"]-c-1.3,2),2.4],wakeAt=round(L['f2']['t0']-c+1.05,2),
 ang=[7,4,-5,0],focus=[[0,540,985,1.0],[3.2,540,1010,1.08],[5.6,560,1040,1.16],[L['f2']['t0']-c+1.0,540,1050,1.2],[d-c,520,1030,1.12]])
f=D('s2',.25);r=D('s3',.25);e=D('cta',.3)
txt=L['s1']['t0']-d
h=round(d+3.05,3)
X(t0=d,kind="snooze",cap=0,capY=1462,cy=960,snail=1,ang=[4,2,-5,0],focus=[[0,440,930,1.12],[1.1,415,800,1.6],[3.05,415,820,1.72]])
X(t0=h,kind="chat",cap=0,plaid=1,clock="10:02",day="TODAY · MON 28 DEC",ang=[16,9,-5,4],z=60,
 head=dict(k="TODAY · DAY 4",h="Just text it.",s="Memopai: reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,text="Today at 4, remind me: drive Grandad home 🚗",at=.55,tm="10:02"),dict(me=0,text="Got it! ✅<br>Today · 16:00 🚗",at=3.5,tm="10:02")])
X(t0=f,kind="lock",date="Monday, 28 December",time="16:00",gap=1.0,capY=1462,items=[["🚗","#25d366","WhatsApp · Memopai","Drive Grandad home","now"]],tag="YOU GRAB THE KEYS ✓",tagAt=1.5,tagCol="#0f5a4c",tagY=1345,tagX=190)
X(t0=r,kind="snooze",mode="his",capY=1462,cy=960,k="16:40 · GRANDAD'S HOUSE",time="Home ✓",stampOut=2.0,say=[dict(t="Night, Grandad. 🙂",at=.7,x=430,y=470,tail="r",fs=50)],
 ang=[-5,3,5,0],focus=[[0,540,1060,1.0],[1.6,540,1040,1.03],[e-r,470,960,1.3]])
X(t0=e,kind="end",leak=1,ps="P.S. The snail lived 2 more years. 🐌",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],stampOut=None,focus=[[0,500,810,1.1]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="exhibit",cover=dict(k="FORGOT TO DRIVE HIM HOME",h="Asleep in your chair.<br><em>Since Christmas Day.</em>",size=74,y=286,t=2000.6),
 caps=dict(h1="Forgot to drive him home.\n*He's still here.*",h2="“I'll take him after the film.”\n*Day four.*",f1="1846: a museum glued\n*a snail to a card.*",f2="Four years later...\n*it woke up.*",s2="16:00. *Ping.*\nYou grab the car keys.",s3="Fast asleep...\n*in his own chair.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
