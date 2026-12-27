import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
A=dict(kind="nye",mode="miss",capY=1462,cy=960,ang=[-7,4,5,1],k="NEW YEAR'S EVE",time="00:00:07 · <em>you missed it</em>",
 mood={'y':[[0,'dead']],0:[[0,'cheese']],1:[[0,'cheese']],2:[[0,'cheese']]},
 say=[dict(t="You missed it again, love. 🙂",at=0.5,x=400,y=760,tail="r",fs=40)],
 focus=[[0,330,880,1.32],[1.6,420,900,1.15],[3.0,540,960,1.02],[b,560,960,1.0]],
 seal=dict(t="3 YEARS IN A ROW",at=2.8,y=1330,fs=80,col="#ff4a5e"))
X(t0=0,**A)
c=D('s1',.3)
X(t0=b,kind="tardrop",capY=1462,cy=960,src="Pitch drop experiment · Queensland · since 1927",srcAt=.3,srcY=470,
 count=[1988,2000,.9,3.2],k2="WAITING FOR ONE DROP",cY=560,dropAt=L['h3']['t0']-b+1.4,camOff=L['h3']['t0']-b+1.1,
 ang=[6,4,-4,2],focus=[[0,540,980,1.05],[L['h3']['t0']-b,540,960,1.18],[c-b,540,1000,1.3]],
 seal=dict(t="THE CAMERA FAILED.",at=L['h3']['t0']-b+2.0,y=1300,fs=88,col="#ff4a5e"))
d=D('s2',.3)
X(t0=c,kind="chat",party=1,cap=0,leak=1,knit=1,clock="18:02",day="TONIGHT · SUN 27 DEC",ang=[-14,8,-4,4],
  head=dict(k="TONIGHT · NO ALARM TO SET",h="Just <em>say it.</em>",s="Memopai = your reminder friend in WhatsApp",at=.1),
  msgs=[dict(me=1,text="New Year's Eve at 23:45, remind me: oven off, back to the sofa 🥂",at=.6,tm="18:02"),
        dict(me=0,text="Got it! ✅<br>Thu 31 Dec · 23:45<br>🥂 Oven off, back to the sofa",at=2.4,tm="18:02")])
f=D('s3',.3)
X(t0=d,kind="lock",date="Thursday, 31 December",time="23:45",gap=1.0,capY=1462,
  items=[["🥂","#25d366","WhatsApp · Memopai","Oven off. Back to the sofa 🥂","23:45"]],
  tag="23:50 · YOU CARRY THE TRAY ✓",tagAt=2.0,tagCol="#0f8f80",tagY=1345,tagX=170)
g=D('cta',.35)
X(t0=f,kind="nye",mode="ok",capY=1462,cy=960,ang=[5,3,-5,0],k="NEW YEAR'S EVE",time="00:00 · <em>you made it</em> ✓",stampOut=2.4,
 mood={'y':[[0,'cheese']]},say=[dict(t="Look who made it! 🥳",at=0.9,x=560,y=690,tail="l",fs=40)],
 yx=450,yy=1075,focus=[[0,480,900,1.2],[g-f,560,960,1.0]])
X(t0=g,kind="end",leak=1,ps="P.S. The sausage rolls made it too. 🥐",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(**dict(A,t0=2000,t1=2010,say=[dict(t="You missed it again, love. 🙂",at=-1,x=400,y=760,tail="r",fs=40)],k=None,time=None,seal=None,focus=[[0,400,740,1.1]]))
json.dump(dict(theme="fret",cover=dict(k="NEW YEAR'S EVE · 00:00",h="You missed midnight.<br><em>Holding the sausage rolls.</em>",size=88,y=290,t=2000.8),
 caps={"h1":"You waited all year for midnight.\n*You missed it.*","h2":"Scientists waited *12 years*\nfor one drop of tar.","h3":"It finally fell...\n*the camera wasn’t working.*",
 "s1":"No alarm to set.\n*Just text it, like a friend.*","s2":"23:45. *Ping.*\nOven off. Back to the sofa.","s3":"Ten, nine, eight...\n*you’re in the hug.*","cta":"Don’t miss midnight this year.\n*Text Memopai on WhatsApp.*"},scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print('ok',len(sc))
