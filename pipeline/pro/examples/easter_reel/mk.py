import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.25,'h3':.25,'s1':.25,'s2':.35,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
sc=[];X=lambda **k:sc.append(k)
X(t0=0,kind="stairs",you="bunny",dog="pj",cut=0,capY=1462,k="IF YOU FORGET",time="25 Dec",cy=985,ang=[-5,2,4,0],flash=[round(L('h1')-.12,2)],
 mood=dict(g=[[0,"cheese"],[1.9,"sideR"]],p=[[0,"cheese"],[2.3,"sideL"]],k=[[0,"cheese"]],y=[[0,"dead"],[2.2,"nerv"]]),droopAt=2.75,
 focus=[[0,540,1010,1.0],[1.5,540,1000,1.0],[2.4,540,960,1.22],[3.9,540,980,1.12]],
 say=[dict(t="Is it Easter already?",at=2.35,out=3.75,x=140,y=476,tail="l",fs=48)])
X(t0=st['h2'],kind="stairs",you="bunny",dog="pj",capY=1462,cy=1000,ang=[6,1,-3,0],smugAt=.75,droopAt=-2,
 mood=dict(g=[[0,"cheese"]],p=[[0,"cheese"]],k=[[0,"cheese"]],y=[[0,"sideR"],[.9,"dead"]]),focus=[[0,680,1170,1.24],[.8,725,1195,1.42],[1.9,730,1200,1.5]])
X(t0=st['h3'],kind="pjrail",capY=1462,k="THE SHOP",time="Thu 17 Dec",cy=985,ang=[-5,1,5,0],days=[["Thu 17 Dec",0,8],["Sat 19 Dec",.75,4],["Tue 22 Dec",1.45,0]],soldAt=1.95,bx=560,
 lies=[["“tomorrow 👍”",.15,150,1130],["“tomorrow 👍”",.8,470,1210],["“tomorrow 👍”",1.4,300,1010]],focus=[[0,540,960,1.0],[1.7,540,960,1.0],[2.6,555,945,1.1],[3.6,555,940,1.14]])
M="Today at 5, remind me: get the family pyjamas 🎄";Rp="Got it! ✅<br>Today · 17:00<br>Get the family pyjamas 🎄"
c=st['s1']
X(t0=c,kind="chat",pjs=1,cap=0,leak=1,clock="8:04",day="TODAY",ang=[-18,10,-6,6],head=dict(k="TODAY, THU 17 DEC",h="Text Memopai.",s="your reminder friend in WhatsApp",at=.15),
 msgs=[dict(me=1,text=M,at=.35,tm="8:04"),dict(me=0,text=Rp,at=99,tm="8:04")])
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update(t0=round(c+1.9,3),cut=0,ang=[-9,7,5,4],roll=[-3,1],zoom=[1.16,1.26],dx=-20,dy=150,z=0,head=dict(k="ONE TEXT",h="Got it! ✅",s="like texting a friend, no app to open",at=.1))
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
X(t0=st['s2'],kind="pjrail",capY=1462,k="TODAY, 17 DEC",time="17:00",cy=985,ang=[4,1,-4,0],takeAt=1.35,gap=.18,dogIn=.9,loveAt=2.05,
 pings=[dict(time="17:00",t="🎄 Get the family pyjamas",at=.25,out=1.5,y=506)],focus=[[0,540,960,1.0],[1.3,540,985,1.04],[2.2,585,980,1.05],[3.1,610,975,1.07]])
q=round(L('s3')-1.75,2)
X(t0=st['s3'],kind="stairs",you="pj",dog="bunny",leak=1,capY=1462,k="SAME STAIRS",time="25 Dec",cy=985,ang=[4,1,-4,0],dogAt=q,smugAt=q+1.1,flash=[.95,round(q+1.75,2)],
 mood=dict(g=[[0,"cheese"],[q+.5,"wow"],[q+1.5,"cheese"]],p=[[0,"cheese"],[q+.7,"sideR"],[q+1.5,"cheese"]],k=[[0,"cheese"]],y=[[0,"cheese"],[q+.5,"sideR"],[q+1.5,"cheese"]]),
 focus=[[0,540,1010,1.0],[q,540,1000,1.03],[q+.9,620,1060,1.14],[q+2,600,1030,1.08]],
 say=[dict(t="Is it Easter already?",at=round(q+.95,2),x=140,y=476,tail="l",fs=48)])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. He wears it better. 🥕",psAt=round(T('cta')['t1']-st['cta']-.7,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
X(t0=2000,t1=2010,kind="stairs",you="bunny",dog="pj",k="",time="",cy=1120,ang=[0,0,0,0],smugAt=-1,mood=dict(g=[[0,"sideR"]],p=[[0,"sideL"]],k=[[0,"cheese"]],y=[[0,"nerv"]]),focus=[[0,540,960,.98]])
J=dict(theme="pyjama",cover=dict(k="YOU FORGOT THE FAMILY PYJAMAS",h="One size left:<br><em>bunny.</em>",size=104,y=286,t=2000.9),
caps=dict(h1="You forgot the pyjamas.\n*Yours say “Happy Easter.”*",h2="Even the dog\n*matches.*",h3="You said “tomorrow.”\n*Only the bunny was left.*",s2="Five o’clock. It pings.\n*You grab all five.*",s3="Same stairs. You all match.\n*The dog wanted the bunny.*"),scenes=sc)
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1);print(st,q,TL['total'])
