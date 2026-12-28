import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.2);c=D('h3',.3);d=D('s1',.3);f=D('s2',.25);g=D('s3',.25);e=D('cta',.3)
X(t0=0,cut=0,kind="grapes",mode="onion",capY=1462,cy=960,k="NEW YEAR'S EVE · 00:00",time="If you forget 🍇",stampOut=3.0,bells=[.25,.5],
 mood=dict(y=[[0,"full"],[4.4,"nerv"],[4.9,"full"]],g=[[0,"dead"],[3.6,"sideL"],[4.8,"dead"]]),
 say=[dict(t="Romantic, this. 🙂",at=.5,out=b-.15,x=470,y=640,tail="r",fs=54)],
 ang=[-6,3,5,0],focus=[[0,540,1010,1.18],[1.6,540,980,1.04],[4.6,520,980,1.08],[b,510,980,1.13]])
la,sn,dr=1.55,2.75,3.75
X(t0=b,kind="grapes",mode="lift",capY=1462,cy=960,liftAt=la,sniffAt=sn,dropAt=dr,
 mood=dict(y=[[0,"sideR"],[la+.2,"love"],[sn+.3,"nerv"],[dr+.2,"sad"]],g=[[0,"sideL"],[la+.2,"wow"],[dr+.1,"dead"]],h=[[0,"cheese"],[sn,"wow"],[sn+.45,"nerv"]]),
 say=[dict(t="Was it the onions? 🙂",at=dr+.35,x=420,y=640,tail="r",fs=54)],
 ang=[5,1,-4,0],focus=[[0,540,980,1.0],[la,540,980,1.02],[sn,540,960,1.15],[dr,540,960,1.17],[dr+.5,540,980,1.02],[c-b,540,980,1.05]])
X(t0=c,kind="grapes",mode="shelf",capY=1462,cy=960,k="NEW YEAR'S EVE · 17:40",time="Too late 😬",stampOut=1.9,dropAt=2.55,mood=dict(y=[[0,"cheese"],[1.3,"sideL"],[2.55,"wow"],[3.2,"sad"]]),
 ang=[-6,2,4,0],focus=[[0,540,980,1.0],[2.3,540,1020,1.05],[2.9,540,1080,1.2],[d-c,540,1080,1.24]])
X(t0=d,kind="chat",cap=0,vine=1,clock="22:00",day="TODAY · MON 28 DEC",ang=[14,8,-4,4],z=60,
 head=dict(k="⏪ REWIND · TONIGHT",h="Text it <em>tonight.</em>",s="Memopai: reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 10, remind me: buy the grapes 🍇",at=.7,tm="22:00"),dict(me=0,text="Got it! ✅<br>Tue 29 Dec · 10:00 🍇",at=2.4,tm="22:00")])
X(t0=f,kind="lock",date="Tuesday, 29 December",time="10:00",gap=1.5,capY=1462,items=[["🍇","#25d366","WhatsApp · Memopai","Buy the grapes","now"]],tag="YOU BOUGHT THEM ✓",tagAt=1.75,tagCol="#7a24b8",tagY=330,tagX=220)
X(t0=g,kind="grapes",mode="ok",hearts=1,liftAt=1.5,capY=1462,cy=960,k="NEW YEAR'S EVE · 00:00",time="With grapes 🍇",stampOut=1.6,
 mood=dict(y=[[0,"cheese"],[2.4,"love"]],h=[[0,"cheese"],[2.7,"love"]],g=[[0,"cheese"]],p=[[0,"love"]]),
 say=[dict(t="Got one! 💃",at=2.2,x=300,y=510,tail="r",fs=62)],ang=[6,2,-5,0],focus=[[0,540,1000,1.2],[1.4,540,980,1.02],[2.6,540,960,1.1],[e-g,540,940,1.2]])
X(t0=e,kind="end",leak=1,ps="P.S. Gran's got a date on Saturday. 💜",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(**dict(sc[0],t0=2000,t1=2010,say=[],k=None,time=None,bells=None,mood=dict(y=[[0,"full"]],g=[[0,"dead"]]),ang=[0,0,0,0],focus=[[0,540,860,1.04]]))
json.dump(dict(theme="vineyard",cover=dict(k="12 GRAPES AT MIDNIGHT",h="You forgot the grapes.<br><em>So it's onions.</em>",size=78,y=290,t=2001.6),
 caps=dict(h1="12 grapes at midnight.\nYou've got *pickled onions.*",h2="And right then...\n*he lifts the tablecloth.*",h3="“I'll get them tomorrow.”\n*Sold out.*",s2="Ping. You *buy the grapes.*\nThe onions stay home.",s3="Same table. Real grapes.\nThis time... *he stays.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s.get('mode'),s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
