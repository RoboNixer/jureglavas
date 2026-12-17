import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.22,'h3':.22,'s1':.25,'s2':.4,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
sc=[];X=lambda **k:sc.append(k)
X(t0=0,kind="yulecat",cut=0,capY=1462,k="ICELANDIC LEGEND",time="24 Dec",cy=985,ang=[-5,2,5,0],dipAt=2.3,mood=dict(c=[[0,"lick"]],d=[[0,"cheese"]]),look=[[0,0,0],[1.2,0,0],[1.7,-1,1]],
 focus=[[0,540,1000,1.0],[1.6,540,985,1.0],[3.0,520,985,1.07],[4.7,530,985,1.11]],say=[dict(t="Lovely evening!",at=2.95,x=140,y=556,tail="l",fs=42)])
X(t0=st['h2'],kind="yulelounge",socks=0,capY=1462,k="DAD’S SOCKS",time="10 years old",cy=985,ang=[5,1,-4,0],mood=dict(c=[[0,"lick"]],d=[[0,"cheese"],[1.1,"sideR"]]),look=[[0,0,-.3],[.8,0,1]],
 focus=[[0,540,1010,1.08],[.9,540,1010,1.06],[2.2,540,985,1.0]])
X(t0=st['h3'],kind="shoptill",capY=1462,k="THE SHOP",time="Thu 10 Dec",cy=985,ang=[-5,1,5,0],days=[["Thu 10 Dec",0],["Mon 14 Dec",1.62]],chz=[[.35,760,.86],[2.0,440,.95]],
 mood=dict(y=[[0,"sideR"],[.7,"dead"],[1.62,"sideL"],[2.5,"nerv"]]),say=[dict(t="I came for…<br>something?",at=.75,out=3.0,x=580,y=440,tail="r",fs=46)],focus=[[0,540,985,1.0],[1.5,560,980,1.06],[1.7,540,985,1.0],[3.5,520,1000,1.08]])
M="Today at half past five I’m at the shop. Remind me: Dad’s socks 🧦";Rp="Got it! ✅<br>Today · 17:30<br>Dad’s socks 🧦"
c=st['s1']
X(t0=c,kind="chat",belt=1,cap=0,leak=1,clock="10:04",day="TODAY",ang=[-18,10,-6,6],head=dict(k="VOICE-NOTE MEMOPAI",h="Just say it.",s="your reminder friend in WhatsApp",at=.15),
 msgs=[dict(me=1,vn=1,text=M,at=.3,tm="10:04"),dict(me=0,text=Rp,at=99,tm="10:04")])
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update(t0=round(c+1.95,3),cut=0,ang=[-9,7,5,4],roll=[-3,1],zoom=[1.12,1.2],dx=-20,dy=60,z=0,head=dict(k="NO APP TO OPEN",h="Got it! ✅",s="plain words, like talking to a friend",at=.1))
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
X(t0=st['s2'],kind="shoptill",capY=1462,k="TODAY, 17 DEC",time="17:30",cy=985,ang=[4,1,-4,0],chz=[[-1,800,.86]],grabAt=2.35,mood=dict(y=[[0,"sideR"],[1.5,"wow"],[2.75,"cheese"]]),
 pings=[dict(time="17:30",t="🧦 Dad’s socks",at=1.3,out=2.6,y=506)],focus=[[0,540,985,1.0],[1.4,560,980,1.05],[2.4,500,990,1.04],[3.6,500,1010,1.1]])
q=round(T('s3')['t1']-st['s3']-1.4,2)
X(t0=st['s3'],kind="yulelounge",socks=1,leak=1,capY=1462,k="CHRISTMAS EVE",time="24 Dec",cy=985,ang=[-4,1,4,0],chzAt=q,mood=dict(c=[[0,"sad"],[1.15,"cross"],[q+.4,"yum"]],d=[[0,"cheese"]]),look=[[0,0,.8],[1.2,0,.6],[1.6,0,.2]],
 focus=[[0,540,1010,1.08],[1.1,540,985,1.0],[q-.2,540,985,1.02],[q+.7,540,900,1.16]])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. He prefers cheddar. 🧀",psAt=round(T('cta')['t1']-st['cta']-.7,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
X(t0=2000,t1=2010,kind="yulecat",k="",time="",cy=1120,ang=[0,0,0,0],dipAt=-2,look=[[0,-1,1]],mood=dict(c=[[0,"lick"]],d=[[0,"cheese"]]),focus=[[0,500,985,.96]])
json.dump(dict(theme="yule",cover=dict(k="ICELANDIC LEGEND",h="No new socks?<br><em>He eats Dad.</em>",size=104,y=286,t=2000.9),
 caps=dict(h1="A giant cat eats you…\n*unless you got new clothes.*",h2="And you?\n*You forgot Dad’s socks.*",h3="You went. Twice. You came\n*home with cheese.*",s2="Half past five. It pings.\n*Dad’s socks!*",s3="Dad’s safe. Cat’s furious.\n*But he did get the cheese.*"),
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
