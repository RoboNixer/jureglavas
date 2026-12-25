import json
TL=json.load(open('timeline.json'));L={l['tag']:l['t0'] for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']-.25;c=L['h3']-.2;p=L['p1']-.3;f=L['m1']-.3;g=L['m2']-.3;r=L['r1']-.35;z=L['cta']-.3
H=dict(kind="seasons",capY=1462,cy=960)
A=dict(H,m='feb',deflate=.45,tilt=-9,wave=.4,k="SAT 13 FEBRUARY",time="SANTA: STILL UP",ang=[-5,2,3,0],focus=[[0,600,1250,1.55],[b,560,1050,1.0]])
X(t0=0,cut=0,**A)
X(t0=b,**dict(H,m='mar',deflate=.62,tilt=10,wave=1,k="SAT 13 MARCH",time="STILL WAVING",ang=[5,1,-3,1],focus=[[0,640,1120,1.2],[c-b,560,1040,1.05]]))
X(t0=c,**dict(H,m='apr',deflate=.75,tilt=-12,wave=.3,ears=1,basket=1,kid=[880,1300,.62],k="SAT 3 APRIL",time="EASTER SANTA 🐰",ang=[-3,0,3,1],focus=[[0,620,1080,1.35],[p-c,600,1040,1.08]]))
X(t0=p,kind="lock",date="Saturday, 13 February",time="10:02",gap=1.1,capY=1462,items=[["🏠","#8a6cff","Neighbour · Ana","Is Santa staying for Easter? 🙂","10:02"],["📝","#f5b800","Notes","take decorations down!!","10:01"]],tag="A NOTE DOESN'T PING",tagAt=1.9,tagY=1345,tagX=200)
X(t0=f,kind="chat",cap=0,cord=1,clock="21:40",day="⏪ THIS YEAR · TONIGHT",ang=[-14,8,-5,5],head=dict(k="⏪ REWIND · TONIGHT · FRI 25 DEC",h="Set it once.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Saturday 9 Jan at 10, remind me: decorations down 🎄",at=.5,tm="21:40"),dict(me=0,text="Got it! ✅<br>Sat 9 Jan · 10:00<br>🎄 Decorations down",at=2.9,tm="21:40")])
X(t0=g,kind="lock",date="Saturday, 9 January",time="10:00",gap=1.3,capY=1462,items=[["🎄","#25d366","WhatsApp · Memopai","Decorations down 🎄","10:00"]],tag="11:40 · ALL DOWN ✓",tagAt=1.4,tagCol="#0f8f80",tagY=1345,tagX=200)
X(t0=r,**dict(H,m='jan',santa=0,you='ok',kid=[640,1300,.7],kidUp=1,k="SAT 9 JANUARY · 11:45",time="JUST A HOUSE ✓",stampOut=1.8,ang=[4,1,-3,0],focus=[[0,560,1000,1.25],[z-r,540,980,1.0]]))
X(t0=z,kind="end",leak=1,ps="P.S. Santa's in the loft. He's fine. 🎅",psAt=1.2)
X(**dict(A,t0=2000,k=None,time=None,focus=[[0,580,1100,1.15]]))
X(**dict(H,t0=3000,m='apr',deflate=.75,tilt=-12,wave=.3,ears=1,basket=1,kid=[880,1300,.62],focus=[[0,600,1080,1.1]]))
X(**dict(H,t0=4000,m='jan',santa=0,you='ok',kid=[640,1300,.7],kidUp=1,focus=[[0,560,1000,1.1]]))
X(**dict(H,t0=5000,m='mar',deflate=.62,tilt=10,focus=[[0,580,1080,1.1]]))
json.dump(dict(theme="cardboard",cover=dict(k="SATURDAY · 13 FEBRUARY",h="It's February.<br><em>Santa's still<br>on your lawn.</em>",size=92,y=250,t=2000.6,shade=1),
 caps={'h1':"It's *February.*\nSanta's still up.",'h2':"March: *daffodils.*\nHe's still waving.",'h3':"April: *bunny ears.*",'p1':"Every Saturday:\n*'next weekend.'*",'m2':"10:00. *Ping.*\nYou take them down.",'r1':"Same house.\n*Just a house again.*",'cta':"Text *Memopai*\non WhatsApp."},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
