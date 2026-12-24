import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
T=lambda g,d=-.3:L[g]['t0']+d
b,c,d,e,f,g,h=T('h2'),T('h3'),T('h4'),T('m1',-.35),T('m2'),T('r1'),T('cta')
A=dict(kind="ticket",md="night",item="bond",cut=0,capY=1470,cy=960,ix=530,iy=1090,isc=.86,irot=-7,drop=[0,.45],match=[.6,.3],
 count=[0,106604800,.9,3.0],k2="UNCLAIMED PRIZES",cY=470,k="UK · PREMIUM BONDS",time="SEPT 2025",stampOut=.8,ang=[-6,4,5,0],
 focus=[[0,530,1080,1.12],[1.2,530,1040,1.02],[b,540,1000,.97]])
X(t0=0,**A)
X(t0=b,kind="ticket",md="night",item="bond",capY=1470,cy=960,ix=530,iy=1100,isc=.86,irot=-4,match=[-9,0],count=[0,2629312,.2,2.0],cPre="",k2="PRIZES NEVER COLLECTED",cY=470,
 age=[.3,2.4],months=[.4,.42,["1950s","1970s","1990s","2010s","2025"]],mY=650,seal=dict(t="UNCLAIMED",col="#ff3b5c",at=2.55,y=1010,fs=118),
 src="📚 MoneySavingExpert · IBTimes UK",srcAt=.5,srcY=1330,ang=[5,2,-4,0],focus=[[0,540,1080,1.08],[2.5,530,1060,1.0],[c-b,530,1060,1.03]])
X(t0=c,kind="ticket",md="wrap",item="cheque",capY=1470,cy=960,ix=520,iy=1040,isc=.82,irot=4,drop=[.1,.5],k="TOMORROW",time="FRI 25 DEC",stampOut=2.2,ang=[-5,3,4,-1],
 focus=[[0,520,1000,1.12],[1.4,520,1020,1.02],[d-c,520,1030,.98]])
X(t0=d,kind="ticket",md="fridge",item="cheque",tag=0,magnet=1,capY=1470,cy=960,ix=530,iy=960,isc=.76,irot=-3,age=[.4,2.2],months=[.25,.3,["JAN","FEB","MAR","APR","MAY","JUN","JUL"]],mY=1180,
 seal=dict(t="TOO LATE",col="#e5322d",at=2.5,y=890,fs=130),ang=[4,6,-3,3],focus=[[0,530,900,1.2],[2.3,530,940,1.0],[e-d,530,950,1.04]])
X(t0=e,kind="chat",cap=0,gift=1,clock="10:41",day="FRI 25 DEC · CHRISTMAS DAY",ang=[-14,8,-5,5],head=dict(k="TEN SECONDS",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Remind me Tuesday at 10: pay in Gran's cheque 💷",at=.45,tm="10:41"),dict(me=0,text="Got it! ✅<br>Tue 29 Dec · 10:00<br>💷 Pay in Gran's cheque",at=2.7,tm="10:41")])
X(t0=f,kind="lock",date="Tuesday, 29 December",time="10:00",gap=1.0,capY=1462,items=[["💷","#25d366","WhatsApp · Memopai","Pay in Gran's cheque 💷","10:00"],["🏦","#1d4e89","Bank","Cheque paid in: £50.00 ✓","10:04"]],
 tag="PAID IN ✓",tagAt=1.7,tagCol="#1f7a4a",tagY=520,tagX=330)
X(t0=g,kind="ticket",md="fridge",item="cheque",tag=0,magnet=1,capY=1470,cy=960,ix=530,iy=960,isc=.76,irot=-3,glow=1,seal=dict(t="PAID IN ✓",col="#1f9a55",at=.3,y=880,fs=124),k="WITH Memopai",time="TUE 29 DEC ✓",stampOut=2.2,
 ang=[4,1,-4,0],focus=[[0,530,930,1.14],[h-g,530,950,.98]])
X(t0=h,kind="end",leak=1,ps="P.S. Check your Premium Bonds too. 😉",psAt=1.3)
X(**dict(A,t0=2000,drop=[-9,.1],match=[-9,0],count=None,k=None,time=None,focus=[[0,530,1060,1.0]]))
json.dump(dict(theme="scratch",cover=dict(k="TRUE · UK · 2025",h="<em>£106 million</em> in prizes.<br>Nobody collected.",size=92,y=250,t=2000.6),
 caps={'h1':"*£100m+* unclaimed.\nSome since *the 1950s.*",'h2':"*2.6 million* prizes.\nWon... and *forgotten.*",'h3':"Tomorrow: Gran's card.\nA *£50 cheque.*",'h4':"On the fridge.\nBy summer? *Too late.*",
  'm2':"Tuesday, 10:00. *Ping.*\nYou pay it in.",'r1':"Gran's fifty.\n*Actually paid in.*",'cta':"Got a cheque?\n*Tell Memopai, on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
