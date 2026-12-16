import json
L={l['tag']:l for l in json.load(open('timeline.json'))['lines']}
d=lambda t:L[t]['t1']-L[t]['t0']
oops=L['h1']['t1']-.35            # scene 1 starts at 0
oo3=L['s3']['t1']-L['s3']['t0']+.2
days=[["16 DEC",0,3,1.0],["19 DEC",.75,7,1.16],["22 DEC",1.5,11,1.34],["24 DEC",2.2,15,1.5]]
sc=[
 dict(t0=0,kind="kidsalon",cut=0,hair="wild",snips=[.35,.95,1.6,oops-.12],clumpAt=oops-.1,oopsAt=oops+.1,capY=1458,k="IF YOU FORGET",time="24 DEC",ang=[-8,3,5,0],cy=980,focus=[[0,480,960,1.05],[1.4,540,960,1.0],[oops-.3,540,960,1.0],[oops+.4,500,940,1.09]],say=[dict(t="Oops.",at=oops,x=330,y=590,tail="r",fs=76)]),
 dict(at="h2",dt=-.25,kind="barber",capY=1458,k="THE BARBER",time="16 DEC",days=days,fullAt=2.75,ang=[8,1,-6,0],cy=1040,yy=1370,focus=[[0,540,1080,1.14],[1.2,520,980,1.06],[2.7,520,960,1.04],[3.9,490,930,1.14]],lies=[["“tomorrow 👍”",.5,170,640],["“tomorrow 👍”",1.2,480,770],["“tomorrow 👍”",1.9,190,900]]),
 dict(at="h3",dt=-.2,kind="kidsalon",hair="done",offAt=1.15,capY=1458,k="IF YOU FORGET",time="24 DEC",ang=[6,1,-5,0],cy=980,focus=[[0,540,960,1.0],[1.1,510,960,1.05],[1.7,500,960,1.02],[1.9,500,960,1.03],[2.8,600,700,1.28]],say=[dict(t="Ta-daa!",at=1.5,out=2.3,x=170,y=560,tail="r",fs=62)]),
 dict(at="s1",dt=-.3,kind="chat",salon=1,cap=0,leak=1,clock="12:00",day="TODAY",ang=[-18,10,-6,6],head=dict(k="TODAY · 16 DECEMBER",h="Text Memopai.",s="your reminder friend in WhatsApp",at=.15),msgs=[dict(me=1,text="Every month on the 17th at 9, remind me: book my haircut ✂️",at=1.0,tm="12:00"),dict(me=0,text="Got it! ✅<br>Every month · 17th · 09:00<br>✂️ Book my haircut",at=3.0,tm="12:00")]),
 dict(at="s2",dt=-.2,kind="barber",mode="day",filled=5,order=[6,3,12,9,4,7,10,13,5,8,11,14,0,2,1],grow=1.0,capY=1458,k="THU 17 DECEMBER",time="09:00",ang=[-6,1,5,0],cy=1040,yy=1370,focus=[[0,540,1000,1.02],[1.7,520,960,1.06],[2.9,480,900,1.2]],pings=[dict(time="09:00",t="✂️ Book my haircut",at=.3,y=470)],callAt=1.2,doneAt=2.2,callY=1205),
 dict(at="s3",dt=-.25,kind="kidsalon",who="teddy",sgOff=[1.7,2.45],snips=[2.6,3.1,3.6,oo3-.15],oopsAt=oo3,capY=1458,leak=1,k="CHRISTMAS EVE",time="24 DEC",ang=[-8,2,5,0],cy=980,focus=[[0,340,855,1.46],[1.75,340,855,1.38],[2.45,500,960,1.02],[4.1,500,960,1.04],[4.9,500,950,1.08]],say=[dict(t="Oops.",at=oo3,x=440,y=590,tail="r",fs=76)]),
 dict(at="cta",dt=-.3,kind="end",leak=1,ps="P.S. Teddy says it’s a look. 🧸",psAt=1.4),
 dict(t0=2000,t1=2010,kind="kidsalon",hair="wild",clumpAt=-.9,oopsAt=-1,ang=[0,0,0,0],cy=1110,focus=[[0,520,980,1.06]],sgy=2600)]
json.dump(dict(theme="crayon",cover=dict(k="FORGOT TO BOOK A HAIRCUT?",h="Your new hairdresser<br><em>is six.</em>",size=94,y=300,t=2000.6),caps=dict(h1="Your new hairdresser is six.\n*And she just said… oops.*",h2="“I’ll book it tomorrow.”\n*Now they’re all full.*",h3="So Lola finished it.\n*She doesn’t do refunds.*",s2="9:00. Ping.\n*You call. You’re booked.*",s3="Christmas Eve. Good hair.\n*Lola’s got a new customer.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
