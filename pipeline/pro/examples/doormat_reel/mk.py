import json
P=[('env','Water bill',380,230,-8),('kr','Bank',560,170,12),('bl','Insurance',400,340,20),('fl','PIZZA −20%<small>this week only</small>',600,330,-14),('env','Dentist',320,430,6),('pc','Greetings from Split! ☀️',640,460,-22),('env','Council',470,470,10),('kr','Phone bill',540,250,-4)]
def L(times,opens=None,okred='Paid ✓'):
    out=[]
    for i,(k,sd,x,y,r) in enumerate(P):
        q={'kind':k,'x':x,'y':y,'rot':r,'at':times[i]}
        if k in('pc','fl'):q['txt']=sd
        else:q['sd']=sd
        if opens:q['open']=opens[i]
        out.append(q)
    q={'kind':'red','sd':'Water bill','txt':'FINAL NOTICE','x':440,'y':300,'rot':-6,'at':times[8]}
    if opens:q['open']=opens[8];q['okT']=okred
    out.append(q);return out
A={'at':'h1','dt':-0.2,'kind':'doormat','cut':0,'cap':0,'mode':'night','letters':L([-1]*8+[0.45]),'days':[[0,'SUNDAY · 21:30']],'warnAt':9,
   'tag':'LATE FEE €25','tagAt':2.4,'tagY':1500,'tagX':200,'focus':[440,300],'focusAt':0.8,'ang':[46,-6,38,-2],'push':260,'dy':370}
B={'at':'h2','dt':-0.15,'kind':'doormat','capY':1440,'mode':'night','letters':L([1.3,4.0,4.3,5.4,5.65,5.9,6.05,6.25,6.5]),
   'days':[[0,'MONDAY · 18:40'],[3.6,'TUESDAY · 19:10'],[5.0,'THURSDAY · 20:05'],[6.0,'SUNDAY · 21:30']],'warnAt':9,
   'tag':'LATE FEE €25','tagAt':6.85,'tagY':1380,'tagX':200,'ang':[36,4,44,-4],'push':200,'dy':370}
C={'at':'s1','dt':-0.2,'kind':'chat','cap':0,'leak':1,'clock':'21:32','ang':[-26,12,-12,8],
   'head':{'k':'SUNDAY · 21:32','h':'Memopai','iri':1,'s':'your reminder friend in WhatsApp','at':0.1},
   'msgs':[{'me':1,'text':'Every Saturday at 10, remind me to open the post 📬','tm':'21:32','at':2.4},
           {'me':0,'text':'Got it! ✅ Every Saturday · 10:00 🔁 📬 Open the post','tm':'21:32','at':4.6}]}
D={'at':'s2','dt':-0.15,'kind':'chat','cap':0,'clock':'10:00','ang':[-20,10,-8,6],
   'head':{'k':'SATURDAY','h':'10:00. Ping.','s':'it reminds you · you open the post','at':0.05},
   'notifAt':0.35,'notif':['10:00','📬 Open the post (Water bill!)']}
op=[0.15+i*0.17 for i in range(8)]+[1.55]
E={'at':'s2b','dt':-0.1,'kind':'doormat','cap':0,'mode':'day','letters':L([-1]*9,op),'days':[[0,'SATURDAY · 10:04']],
   'tag':'PAID ✓','tagCol':'#16a34a','tagAt':1.7,'tagY':1420,'tagX':220,'ang':[40,3,34,-1],'push':180,'dy':370}
F={'at':'s3','dt':-0.1,'kind':'doormat','cap':0,'mode':'day','green':1,'letters':[{'kind':'env','sd':'Water bill','x':440,'y':280,'rot':-5,'at':0.4,'open':1.4}],
   'days':[[0,'NEXT SATURDAY · 10:00']],'tag':'LATE FEES: €0','tagCol':'#16a34a','tagAt':2.0,'tagY':1420,'tagX':200,'ang':[46,-4,40,0],'push':160,'dy':370}
G={'at':'cta','dt':-0.3,'kind':'end','leak':1}
J={'cover':{'k':'YOUR DOORMAT · SUNDAY','h':'9 letters.<br>One says <em>final notice.</em>','size':104,'y':1230,'t':1.6},
   'caps':{'h3':'Tuesday, two more. Thursday, three. Now: a *late fee.*'},
   'scenes':[A,B,C,D,E,F,G]}
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1)
