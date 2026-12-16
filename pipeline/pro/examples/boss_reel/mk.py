import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.25,'h3':.25,'s1':.25,'s2':.3,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
sc=[]
X=lambda **k:sc.append(k)
X(t0=0,kind="xdinner",boss=1,cut=0,capY=1458,k="IF YOU FORGET",time="25 Dec",cy=985,ang=[-5,2,4,0],notes=[-1,1.45,3.0],
 mood=dict(b=[[0,"keen"]],g=[[0,"dead"],[3.05,"cross"]],y=[[0,"nerv"]]),
 focus=[[0,540,880,1.13],[1.5,545,960,.99],[2.7,500,930,1.04],[4.3,500,905,1.08]],
 say=[dict(t="Quick question…",at=.75,out=2.85,x=420,y=488,tail="l",fs=54)])
lp=round(L('h2')-1.25,2)
X(t0=st['h2'],kind="sledge",capY=1458,k="NEXT DAY",time="26 Dec",cy=985,ang=[5,1,-5,0],loopAt=lp,loopDur=1.25,
 mood=dict(b=[[0,"keen"]],y=[[0,"glad"],[lp,"yell"],[lp+1.3,"dead"]]),
 focus=[[0,560,960,1.12],[lp-.4,540,940,1.04],[lp+.3,540,900,.98],[lp+1.6,540,960,1.08]],
 say=[dict(t="Just circling back!",at=round(lp+.2,2),x=350,y=478,tail="l",fs=56)])
dk=round(L('h3')-.55,2)
X(t0=st['h3'],kind="ooo",mode="miss",capY=1458,k="WHY?",time="23 Dec, 17:00",cy=985,ang=[-4,1,5,0],laterAt=1.5,darkAt=dk,
 mood=dict(b=[[0,"keen"]]),focus=[[0,560,1010,1.0],[1.3,540,1040,1.06],[dk,560,980,1.0],[dk+1.1,580,940,1.06]])
M="Tomorrow at 4 pm, remind me: set my out-of-office 🌴";Rp="Got it! ✅<br>Tomorrow · 16:00<br>Set my out-of-office 🌴"
c=st['s1']
X(t0=c,kind="chat",cracker=1,cap=0,leak=1,clock="22:04",day="TODAY",ang=[-18,10,-6,6],head=dict(k="TONIGHT, WED 16 DEC",h="Text Memopai.",s="your reminder friend in WhatsApp",at=.15),
 msgs=[dict(me=1,text=M,at=.35,tm="22:04"),dict(me=0,text=Rp,at=99,tm="22:04")])
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update(t0=round(c+2.05,3),cut=0,ang=[-9,7,5,4],roll=[-3,1],zoom=[1.16,1.26],dx=-20,dy=150,z=0,head=dict(k="ONE TEXT",h="Got it! ✅",s="plain words, no app to open",at=.1))
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
X(t0=st['s2'],kind="ooo",mode="set",capY=1458,k="TOMORROW, 17 DEC",time="16:00",cy=985,ang=[4,1,-4,0],setAt=1.75,
 mood=dict(b=[[0,"keen"],[1.8,"yell"]]),pings=[dict(time="16:00",t="🌴 Set my out-of-office",at=.25,out=1.3,y=506)],
 focus=[[0,560,1000,1.0],[1.5,600,980,1.08],[2.2,560,1010,1.0],[3.4,540,1040,1.06]])
pk=round(L('s3')-.95,2);sh=pk+1.75
X(t0=st['s3'],kind="xdinner",boss=0,leak=1,capY=1458,k="SAME CHRISTMAS",time="25 Dec",cy=985,ang=[4,1,-4,0],peekAt=pk,shutAt=round(sh,2),
 mood=dict(b=[[0,"keen"],[pk+1.15,"nerv"]],g=[[0,"glad"],[pk+.4,"dead"],[sh+.35,"glad"]],y=[[0,"glad"],[pk+.3,"calm"],[sh+.35,"glad"]]),
 focus=[[0,540,980,1.0],[pk,545,920,1.02],[pk+.9,540,870,1.05],[sh+.6,530,930,1.02]],
 say=[dict(t="Quick question?",at=round(pk+.3,2),out=round(pk+1.05,2),x=420,y=476,tail="l",fs=54),dict(t="4 January, Brian.",at=round(pk+1.1,2),x=150,y=476,tail="l",fs=56)])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. January, Brian. 💼",psAt=round(T('cta')['t1']-st['cta']-.6,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
X(t0=2000,t1=2010,kind="xdinner",boss=1,k="",time="",cy=1040,ang=[0,0,0,0],notes=[-1,-1],mood=dict(b=[[0,"keen"]],g=[[0,"dead"]],y=[[0,"nerv"]]),focus=[[0,540,960,1.0]])
J=dict(theme="inbox",cover=dict(k="NO OUT-OF-OFFICE",h="Your boss came<br><em>for Christmas.</em>",size=92,y=290,t=2000.9),
caps=dict(h1="You forgot “out of office.”\n*So your boss came over.*",h2="Next day, you went sledging.\n*He was just… circling back.*",h3="“I’ll switch it on later.”\n*Then you went home.*",s2="Tomorrow at four, it pings.\n*You switch it on.*",s3="Same Christmas.\n*And Brian can wait.*"),scenes=sc)
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1);print(st,lp,dk,pk,sh,TL['total'])
