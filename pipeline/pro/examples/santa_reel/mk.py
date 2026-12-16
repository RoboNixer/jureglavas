import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.3,'h3':.3,'s1':.3,'s2':.3,'s3':.35,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
sc=[]
sc.append({"t0":0,"kind":"lawn","mode":"funeral","cut":0,"capY":1458,"k":"IF YOU FORGET","time":"SUN 20 DEC","cy":930,"ang":[-5,2,4,0],"focus":[[0,540,960,1.12],[1.5,540,950,1.02],[3.4,560,980,1.05]]})
a=st['h2'];le=L('h2')
sc.append({"t0":a,"kind":"sill","mode":"pull","capY":1458,"k":" ","time":" ","cy":930,"ang":[4,1,-4,0],"pullAt":.95,"sinkAt":1.7,"flatAt":round(le+.1,2),
 "days":[[0,"WED 16 DEC","18:00"],[round(le-1.9,2),"THU 17 DEC","18:00"],[round(le-1.45,2),"FRI 18 DEC","18:00"],[round(le-1.0,2),"SAT 19 DEC","18:00"],[round(le-.55,2),"SUN 20 DEC","17:00"]],
 "focus":[[0,540,1120,1.28],[1.5,540,1080,1.16],[2.3,540,960,1.0],[le,540,900,1.04]],
 "say":[{"t":"Just 20 minutes 👍","at":1.5,"out":round(le-1.6,2),"x":170,"y":975,"tail":"r","fs":46}]})
b=st['h3'];lh=L('h3')
sc.append({"t0":b,"kind":"canal","capY":1458,"k":"CHESTERFIELD CANAL, UK","time":"1978","cy":930,"ang":[-3,1,3,0],"drainAt":2.4,"dryAt":round(lh-.35,2),
 "focus":[[0,284,640,1.32],[1.7,300,660,1.26],[2.7,540,905,.9],[lh-.5,540,905,.91],[lh+.3,540,935,.95]],
 "say":[{"t":"Er… Dave?","at":round(lh-.15,2),"x":480,"y":820,"tail":"r","fs":58}]})
c=st['s1']
M="In 20 minutes, remind me: plug Santa back in 🔌";Rp="Got it! ✅<br>Today · 18:20<br>🔌 Plug Santa back in"
sc.append({"t0":c,"kind":"chat","cord":1,"cap":0,"leak":1,"clock":"18:00","day":"TODAY","ang":[18,10,6,6],"head":{"k":"TODAY, 16 DECEMBER","h":"Text Memopai.","s":"your reminder friend in WhatsApp","at":.35},
 "msgs":[{"me":1,"text":M,"at":.6,"tm":"18:00"},{"me":0,"text":Rp,"at":99,"tm":"18:00"}]})
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update({"t0":round(c+2.4,3),"cut":0,"ang":[9,7,-5,4],"roll":[3,-1],"zoom":[1.16,1.26],"dx":-20,"dy":150,"z":0,"head":{"k":"ONE TEXT","h":"Got it! ✅","s":"it will ping you in 20 minutes","at":.1}})
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
p=st['s2']
sc.append({"t0":p,"kind":"sill","mode":"ping","capY":1458,"k":"WED 16 DEC","time":"18:20","stampOut":1,"cy":930,"ang":[-4,1,4,0],"plugAt":1.75,"focus":[[0,540,1020,1.06],[1.6,540,1060,1.14],[2.2,540,960,1.0],[3.4,540,880,1.06]],
 "pings":[{"time":"18:20","t":"🔌 Plug Santa back in","at":.35,"out":1.75,"y":560}]})
q=st['s3'];ls=L('s3');sl=round(ls+.1,2)
sc.append({"t0":q,"kind":"lawn","mode":"up","leak":1,"capY":1458,"k":"WITH MEMOPAI","time":"18:25","cy":930,"ang":[4,1,-4,0],"slyAt":sl,"focus":[[0,480,900,1.0],[1.4,500,920,1.02],[2.2,600,980,1.14],[ls+.1,600,990,1.16],[ls+.8,570,1000,1.17]],
 "say":[{"t":"But I learned<br>the song. 🥺","at":1.9,"out":sl-.05,"x":590,"y":590,"tail":"r","fs":48}]})
sc.append({"t0":st['cta'],"kind":"end","leak":1,"ps":"P.S. Hide the plug. 🔌","psAt":round(T('cta')['t1']-st['cta']-.5,2)})
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
sc.append({"t0":2000,"t1":2010,"kind":"lawn","mode":"funeral","k":"","time":"","cy":930,"ang":[0,0,0,0],"focus":[[0,540,900,1.0]]})
J={"theme":"cardboard","cover":{"k":"YOU UNPLUGGED HIM","h":"Your Santa’s<br><em>having a funeral.</em>","size":88,"y":300,"t":2000.9},
"caps":{"h1":"A funeral on your lawn.\n*It’s Santa’s.*","h2":"Just for 20 minutes.\n*That was Wednesday.*","h3":"1978. A forgotten plug.\n*And the canal… left.*","s2":"20 minutes later. Ping.\n*You plug him back in.*","s3":"No funeral. Bit of a shame.\n*Lily had learned the song.*"},"scenes":sc}
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1);print(st,le,lh,ls,TL['total'])
