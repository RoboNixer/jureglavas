import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
a1=D('h2',.3)
X(t0=0,kind="lab1879",hand=1,liftAt=1.5,liftDur=1.5,k="BALTIMORE",time="1879",ang=[-5,2,4,0],capY=1462,
  tag="HANDS: UNWASHED 🧪",tagAt=3.2,tagY=500,focus=[[0,540,1120,1.0],[1.6,560,1080,1.05],[a1,570,1000,1.16]])
b=D('h3',.2)
X(t0=a1,kind="lab1879",hand=1,liftAt=-5,biteAt=.45,k="BALTIMORE",time="1879",ang=[4,1,-4,0],capY=1462,cardAt=1.0,cardY=960,gap=.38,stampAt=3.1,
  rows=[["WHO","a chemist"],["FORGOT","to wash his hands"],["TASTED","sweet bread"],["FOUND","saccharin"]],stamp="SWEET ✓",
  focus=[[0,570,980,1.18],[1.0,560,1000,1.04],[b-a1,550,1010,1.0]])
c=D('h4',.25)
X(t0=b,kind="stat",atm="pine",k="SINCE 1879, FORGETTING PAID OFF",big="1",count=[0,1,.8,.3],sub="time. Not you. 🙃",y=520,src="Sources: RSC · CS Monitor · Mental Floss",srcAt=.6,capY=1462)
d=D('s1',.3)
X(t0=c,kind="lock",date="Saturday, 19 December",time="15:10",gap=.9,capY=1530,cut=0,items=[
  ["❤️","#e11d48","Gran","Biscuits tomorrow! Got the sugar? 🍪","15:10"],
  ["🏪","#f59e0b","Corner shop","Open today until 20:00","15:06"],
  ["🫙","#64748b","Your cupboard","Sugar: 0 g. You: ‘later’ 🙃","15:02"]])
MS=dict(me=1,vn=1,text="At 6 pm, remind me: sugar for Gran’s biscuits 🍪",at=.35,tm="15:12")
e=D('s2',.3)
X(t0=d,kind="chat",tile=1,cap=0,leak=1,clock="15:12",day="TODAY",ang=[16,9,4,4],scroll=860,
  head=dict(k="HANDS IN THE FLOUR?",h="Just say it.",s="a voice note to Memopai · no app",at=.1),
  msgs=[MS,dict(me=0,text="Got it! ✅<br>Today · 18:00<br>🍬 Sugar for Gran’s biscuits",at=2.4,tm="15:12")])
f=D('cta',.35)
X(t0=e,kind="lock",date="Saturday, 19 December",time="18:00",gap=.9,capY=1530,items=[
  ["🍬","#25d366","Memopai","Sugar for Gran’s biscuits 🍪","18:00"]],tag="SUGAR: BOUGHT ✓",tagAt=1.9,tagCol="#1f8a5b",tagY=1180,tagX=300)
X(t0=f,kind="end",leak=1,ps="P.S. Wash your hands first. 🧼",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="lab1879",hand=1,liftAt=99,ang=[0,0,0,0],focus=[[0,560,1150,1.08]])
json.dump(dict(theme="apoth",cover=dict(k="BALTIMORE · 1879",h="He forgot to wash his hands.<br><em>It made history.</em>",size=92,y=290,t=2000.9),
 caps=dict(h1="In 1879, a chemist forgot\n*to wash his hands.*",h2="His bread tasted sweet.\n*He’d found saccharin.*",h3="The last time forgetting\n*paid off.*",
  h4="No sugar. You said *‘later’.*",s1="Hands in the flour?\n*Just say it to Memopai.*",s2="18:00 ping. *Sugar: bought.*",cta="Forgetting won’t make you famous.\n*Just tell Memopai.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
