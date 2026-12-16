import json
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.3,'h3':.3,'s1':.3,'s2':.3,'s3':.35,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
sc=[]
fl=round(L('h1')-1.2,2)
sc.append({"t0":0,"kind":"gcall","cut":0,"capY":1458,"chip":"IF YOU FORGET","ang":[-3,1,3,0],"focus":[[0,540,700,1.03],[fl,540,720,1.0],[fl+1.2,560,720,1.05]],"cy":740,
 "lay":[[0,"nina"]],"flipAt":fl,"mugAt":fl+.45,"mood":{"n":[[0,"love"],[fl+.2,"what"]],"b":[[0,"sip"],[fl+.45,"spit"]],"z":[[0,"laugh"],[fl+.4,"gasp"]],"y":[[0,"panic"]]},"talk":[[0,fl-.2,"n"]],
 "say":[{"t":"This is from YOU?! 😍","at":.12,"out":fl-.1,"x":432,"y":418,"tail":"l","fs":50}]})
a=st['h2'];hv=round(L('h2')-1.95,2)
sc.append({"t0":a,"kind":"giftshelf","mode":"grab","capY":1458,"k":"FRI 18 DEC · POST OFFICE SHUTS 17:00","time":"16:48","cy":930,"ang":[-5,2,5,0],"grabAt":.75,"wrapAt":1.75,
 "focus":[[0,540,930,1.0],[1.7,540,950,1.06],[hv-.1,540,950,1.06],[hv+.45,832,960,1.75],[hv+2.4,832,960,1.85]],"stampOut":hv})
b=st['h3']
sc.append({"t0":b,"kind":"gcall","capY":1458,"chip":"IF YOU FORGET","sec":252,"ang":[4,1,-3,0],"cy":880,"focus":[[0,540,880,1.0],[3.6,540,876,1.025]],"lay":[[0,"you"]],"flipAt":-9,"mugAt":-9,"signAt":.55,
 "mood":{"n":[[0,"stare"]],"b":[[0,"spit"]],"z":[[0,"gasp"]],"y":[[0,"panic"],[.35,"freeze"]]},"talk":[[1.9,3.1,"n"]],"say":[{"t":"Your dog’s moving.","at":1.85,"x":396,"y":440,"tail":"l","fs":54}]})
c=st['s1']
sc.append({"t0":c,"kind":"chat","clay":1,"cap":0,"leak":1,"clock":"16:00","day":"TODAY","ang":[-18,10,-6,6],"head":{"k":"REWIND · TODAY, 16 DECEMBER","h":"Text Memopai.","s":"your reminder friend in WhatsApp","at":.15},
 "msgs":[{"me":1,"text":"Tomorrow at 5, remind me: buy Nina’s present 🎁","at":.6,"tm":"16:00"},{"me":0,"text":"Got it! ✅<br>Thu 17 Dec · 17:00<br>🎁 Buy Nina’s present","at":99,"tm":"16:00"}]})
import copy
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update({"t0":round(c+2.35,3),"cut":0,"ang":[-9,7,5,4],"roll":[-3,1],"zoom":[1.16,1.26],"dx":-20,"dy":150,"z":0,"head":{"k":"ONE TEXT","h":"Got it! ✅","s":"it will ping you tomorrow at 5","at":.1}})
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
p=st['s2']
sc.append({"t0":p,"kind":"giftshelf","mode":"ping","capY":1458,"k":"THURSDAY 17 DEC","time":"17:00","cy":930,"ang":[5,2,-5,0],"grabAt":.6,"letAt":1.25,"giftAt":2.35,
 "focus":[[0,560,950,1.05],[1.2,560,950,1.12],[2.2,540,950,1.04],[3.9,480,960,1.08]],"pings":[{"time":"17:00","t":"🎁 Buy Nina’s present","at":.5,"out":2.2,"y":480}],"say":[{"t":"Phew. 😮‍💨","at":1.75,"x":600,"y":700,"tail":"l","fs":54}]})
q=st['s3'];gv=round(L('s3')-1.35,2)
sc.append({"t0":q,"kind":"gcall","leak":1,"capY":1458,"chip":"WITH Memopai","chipCol":"#12894a","sec":244,"ang":[-3,1,3,0],"cy":740,"focus":[[0,540,720,1.0],[gv,540,720,1.0],[gv+1.4,545,722,1.03]],"lay":[[0,"nina"]],"apron":1,"vase":0,"mug":0,"giveAt":gv,"sweat":0,
 "mood":{"n":[[0,"love"],[gv-.2,"glee"]],"b":[[0,"laugh"]],"z":[[0,"laugh"]],"y":[[0,"love"],[gv+.5,"stuck"]]},"talk":[[0,3.4,"n"]],"say":[{"t":"You KNOW me!! 😭","at":.35,"out":gv-.1,"x":420,"y":418,"tail":"l","fs":50},{"t":"And this one’s for YOU!","at":gv+.1,"x":150,"y":412,"tail":"l","fs":50}]})
sc.append({"t0":st['cta'],"kind":"end","leak":1,"ps":"Made by Nina. ♥","psAt":round(T('cta')['t1']-st['cta']-.5,2)})
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
sc.append({"t0":2000,"t1":2010,"kind":"gcall","lay":[[0,"cover"]],"gname":" ","chip":"","chipCol":"transparent","cy":960,"ang":[0,0,0,0],"focus":[[0,540,960,1]],"mood":{"n":[[0,"love"]],"b":[[0,"sip"]],"z":[[0,"gasp"]],"y":[[0,"panic"]]}})
J={"theme":"call","cover":{"k":"THE PRESENT SWAP","h":"She loves your gift.<br><em>She made it.</em>","size":82,"y":284,"t":2000.8},
"caps":{"h1":"She loves your present.\n*She should. She made it.*","h2":"You forgot to buy one.\n*So you wrapped her vase.*","h3":"You “froze”. Bad signal.\n*Shame about the dog.*","s2":"Thursday, 5 o’clock. Ping.\n*You buy the present.*","s3":"She really loves this one.\n*So she made you… another.*"},"scenes":sc}
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1);print(st,fl,hv,gv,TL['total'])
