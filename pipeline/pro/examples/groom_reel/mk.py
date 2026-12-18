import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.25,'h3':.2,'s1':.25,'s2':.3,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
sc=[];X=lambda **k:sc.append(k)
CARD=["Biscuit","ready Wed 4pm"]
X(t0=0,kind="groomer",dog="xmas",cut=0,capY=1462,k="MUM’S DOG",time="Fri 18 Dec",cy=960,ang=[-5,2,5,0],note="Day 3!",card=CARD,
  tag="NOT COLLECTED",tagAt=3.1,tagY=470,focus=[[0,540,900,1.22],[1.8,540,920,1.12],[3.6,540,960,1.0]])
X(t0=st['h2'],kind="stat",atm="violet",cap=0,k="A 1959 STUDY · DISTRACTED",big="18",count=[0,18,5.6,.3," s"],bigSize=300,sub="and what they just heard<br>is mostly gone 🧠",src="Peterson &amp; Peterson · 1959",srcAt=1.0,y=470)
X(t0=st['h3'],kind="lock",date="Wednesday, 16 December",time="17:40",gap=.5,capY=1462,items=[["🐶","#e0457a","Paws & Bubbles","Biscuit is ready to collect! 🐾","16:02"],["📞","#22c55e","Mum (4)","Missed calls · Got Biscuit?? 🐶","17:38"]])
M="Wednesday at half three, remind me: pick up Mum’s dog at the groomer 🐶";Rp="Got it! ✅<br>Wed · 15:30<br>Mum’s dog 🐶"
c=st['s1']
X(t0=c,kind="chat",suds=1,cap=0,leak=1,clock="18:12",day="MONDAY",ang=[-18,10,-6,6],head=dict(k="THE SECOND SHE SAYS IT",h="Voice-note it.",s="Memopai, your reminder friend in WhatsApp",at=.15),
 msgs=[dict(me=1,vn=1,text=M,at=.3,tm="18:12"),dict(me=0,text=Rp,at=99,tm="18:12")])
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update(t0=round(c+2.3,3),cut=0,ang=[-9,7,5,4],roll=[-3,1],zoom=[1.12,1.2],dx=-20,dy=60,z=0,head=dict(k="NO APP TO OPEN",h="Got it! ✅",s="plain words, like telling a friend",at=.1))
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
X(t0=st['s2'],kind="groomer",dog="plain",capY=1462,k="WEDNESDAY",time="15:30",cy=960,ang=[4,1,-4,0],card=CARD,leadAt=1.9,
  pings=[dict(time="15:30",t="🐶 Pick up Mum’s dog",at=.7,out=1.9,y=500)],focus=[[0,540,960,1.0],[1.6,560,980,1.06],[3.0,560,1000,1.12]])
X(t0=st['s3'],kind="groomer",dog="plain",leak=1,capY=1462,k="WEDNESDAY",time="15:34",cy=960,ang=[-4,1,4,0],leadAt=-1,hopAt=[.4,1.3],note="Bye Biscuit!",noteSize=50,spare=1,
  tag="COLLECTED ✓",tagCol="#16a34a",tagAt=1.0,tagY=470,focus=[[0,560,1000,1.12],[1.4,540,960,1.0],[3.2,540,940,1.06]])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. He kept one bow. 🎀",psAt=round(T('cta')['t1']-st['cta']-.9,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
X(t0=2000,t1=2010,kind="groomer",dog="xmas",cy=1060,ang=[0,0,0,0],note="Day 3!",card=CARD,focus=[[0,540,980,1.0]])
json.dump(dict(theme="groom",cover=dict(k="YOU FORGOT TO COLLECT HIM",h="Mum’s dog. Day 3.<br><em>At the groomer’s.</em>",size=100,y=286,t=2000.9),
 caps=dict(h1="Ready on Wednesday.\n*It’s Friday.*",h3="Mum told you on the phone.\n*Then the kettle boiled.*",s2="Half past three. It pings.\n*You go.*",s3="Mum gets her dog back.\n*Without the antlers.*"),
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
