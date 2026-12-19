import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.25,'h3':.2,'s1':.25,'s2':.3,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
sc=[];X=lambda **k:sc.append(k)
X(t0=0,kind="treestand",mode="hold",cut=0,capY=1462,k="THIS YEAR",time="19:40",cy=960,ang=[-5,2,5,0],
  tag="STAND: MISSING",tagAt=2.9,tagY=470,focus=[[0,500,1320,1.65],[1.4,520,1200,1.3],[3.0,540,1040,1.04]])
X(t0=st['h2'],kind="stat",atm="violet",cap=0,k="= 2.5 DAYS A YEAR · ONE SURVEY",big="60",count=[0,60,4.6,.3," h"],bigSize=300,sub="a year, looking for<br>things we put down 🔍",src="Pixie survey · 2017",srcAt=1.0,y=470)
X(t0=st['h3'],kind="treestand",mode="pack",capY=1462,k="LAST JANUARY",time="6 Jan",cy=960,ang=[4,1,-4,0],packAt=.25,
  say=[dict(t="I'll remember 👍",at=1.6,x=640,y=760,tail='l')],focus=[[0,440,900,1.25],[2.5,440,930,1.35]])
M="On 1 December at 6, remind me: the tree stand is in the garage, in the SHOES box 🎄";Rp="Got it! ✅<br>Wed 1 Dec · 18:00<br>Tree stand: SHOES box 🎄"
c=st['s1']
X(t0=c,kind="chat",knit=1,cap=0,leak=1,clock="16:05",day="NEXT JANUARY",ang=[-18,10,-6,6],head=dict(k="THE SECOND YOU PACK IT",h="Voice-note it.",s="Memopai, your reminder friend in WhatsApp",at=.15),
 msgs=[dict(me=1,vn=1,text=M,at=.3,tm="16:05"),dict(me=0,text=Rp,at=99,tm="16:05")])
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update(t0=round(c+2.9,3),cut=0,ang=[-9,7,5,4],roll=[-3,1],zoom=[1.12,1.2],dx=-20,dy=60,z=0,head=dict(k="NO APP TO OPEN",h="Got it! ✅",s="plain words, like telling a friend",at=.1))
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
X(t0=st['s2'],kind="treestand",mode="find",capY=1462,k="1 DECEMBER",time="18:00",cy=960,ang=[-4,1,4,0],findAt=1.6,
  pings=[dict(time="18:00",t="🎄 Tree stand: garage, SHOES box",at=.4,out=1.8,y=500)],tag="FOUND ✓",tagCol="#16a34a",tagAt=3.0,tagY=470,focus=[[0,440,920,1.1],[2.0,430,880,1.3],[3.8,430,820,1.3]])
X(t0=st['s3'],kind="treestand",mode="ok",leak=1,capY=1462,k="NEXT CHRISTMAS",time="19:40",cy=960,ang=[-4,1,4,0],starAt=.9,mood=dict(y=[[0,'cheese']],k=[[0,'wow'],[1.6,'cheese']]),
  focus=[[0,470,700,1.35],[1.4,520,820,1.15],[2.6,540,960,1.0]])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. The dog still lies under it. 🐶",psAt=round(T('cta')['t1']-st['cta']-.9,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
X(t0=2000,t1=2010,kind="treestand",mode="hold",cy=1060,ang=[0,0,0,0],focus=[[0,540,1080,1.0]])
json.dump(dict(theme="boxlabel",cover=dict(k="YOU LOST THE TREE STAND",h="So this year…<br><em>you’re the stand.</em>",size=104,y=286,t=2000.9),
 caps=dict(h1="You put it somewhere safe.\n*So you’re the stand.*",h3="“I’ll remember\n*where it went.*”",s2="1 December. It pings.\n*You go and get it.*",s3="It stands on its own.\n*You do the star.*"),
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
