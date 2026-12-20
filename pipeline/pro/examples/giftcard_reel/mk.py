import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.25,'h3':.2,'s1':.25,'s2':.3,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
sc=[];X=lambda **k:sc.append(k)
X(t0=0,kind="giftdrawer",mode="full",cut=0,capY=1462,k="IN THIS DRAWER",time="€0",count=[0,210,1.0,2.0,'€'],cy=960,ang=[-4,6,4,2],openAt=.1,
  tag="UNSPENT: 5",tagAt=3.3,tagY=470,focus=[[0,560,1200,1.5],[1.2,560,1100,1.25],[3.4,540,980,1.0]])
X(t0=st['h2'],kind="stat",atm="violet",cap=0,k="IN THE US ALONE · UNUSED GIFT CARDS",big="23",count=[0,23,3.6,.3," bn"],bigSize=300,sub="dollars, sitting<br>in drawers 🎁",src="Bankrate survey · 2023",srcAt=1.0,y=470)
X(t0=st['h3'],kind="lock",date="Saturday, 3 January",time="21:40",gap=.55,capY=1530,items=[["❤️","#e11d48","Gran","Did you use the voucher? ❤️","21:40"],["📚","#f59e0b","Book Nook","Your gift card is waiting!","Fri"],["📝","#64748b","Your notes","This weekend: gift card 👍","Mon"]])
M="Saturday at 11, remind me: spend Gran's Book Nook gift card 🎁";Rp="Got it! ✅<br>Sat 26 Dec · 11:00<br>Book Nook gift card 🎁"
X(t0=st['s1'],kind="chat",desk=1,cap=0,clock="18:05",day="CHRISTMAS DAY",ang=[-16,9,-5,5],head=dict(k="THE SECOND YOU OPEN IT",h="Text Memopai.",s="your reminder friend in WhatsApp · no app",at=.15),
 msgs=[dict(me=1,text=M,at=.3,tm="18:05"),dict(me=0,text=Rp,at=1.7,tm="18:05")])
X(t0=st['s2'],kind="giftdrawer",mode="take",capY=1462,k="SATURDAY",time="11:00",cy=960,ang=[4,5,-3,2],takeAt=1.5,
  pings=[dict(time="11:00",t="🎁 Spend Gran's Book Nook gift card",at=.3,out=1.6,y=500)],tag="SPENT ✓",tagCol="#16a34a",tagAt=2.3,tagY=470,focus=[[0,560,1200,1.25],[1.5,560,1250,1.4],[3.0,560,1100,1.2]])
X(t0=st['s3'],kind="giftdrawer",mode="done",capY=1462,k="SATURDAY",time="16:30",cy=960,ang=[-3,5,3,2],rcAt=.1,
  say=[dict(t="Gran: What did you get? ❤️",fs=44,at=1.1,x=200,y=520,tail='l')],focus=[[0,560,900,1.3],[2.6,560,1000,1.05]])
X(t0=st['cta'],kind="end",ps="P.S. Four cards to go. 🎁",psAt=round(T('cta')['t1']-st['cta']-.6,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]["t1"]=TL["total"]
X(t0=2000,t1=2010,kind="giftdrawer",mode="full",openAt=-5,cy=1000,ang=[0,0,0,0],focus=[[0,540,1040,1.0]])
json.dump(dict(theme="paper",cover=dict(k="GRAN'S GIFT CARDS",h="€210 in a drawer.<br><em>All unspent.</em>",size=104,y=300,t=2000.9,card=1),
 caps=dict(h1="€210 of Gran’s gift cards.\n*All unspent.*",h3="“I’ll use it\n*this weekend.*”",s2="Saturday, 11:00. It pings.\n*You go and spend it.*",s3="Gran asks what you bought.\n*For once, you know.*"),
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
