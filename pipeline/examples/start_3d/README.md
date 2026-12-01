# start_3d: HOW TO START MEMOPAI #1 (2026-12-01 19:00): 'Mum! Grandad set up Memopai before the kettle boiled!'
Low-poly 3D home kitchen (copy of the cloud_3d kit) + a full-screen phone screen-record of the sign-up, with a kettle as the on-screen clock.
NEW in scenes3d.js (copy into your scenes3d.js to reuse):
- `KETTLE` + `kettleSet(boil 0..1, t, click)`: 3D electric kettle on the home hob (blue LED, steam column grows with boil, click = LED off + steam burst + lid jump).
- cast `GRANDAD` (grey hair + white beard, glasses, green cardigan with buttons, deep-brown skin) and `MIA` (kid, pink top, pony, s .72).
- 2D `sitePhone3(t,screen,{x,y,s,tap:[x,y,p],press,sel,type,pop,hi,vn,rep})`: OUR OWN mock of the memopai.com flow (screens 'home' Start now, 'plans' Monthly €3.99 / Yearly €32, 'number' WhatsApp number typing + Continue to payment, 'pay' card + Pay €3.99 + Cancel anytime, 'done' You're all set + Open WhatsApp, 'chat' Memopai chat with hi / voice note / ✅ reply). Re-check memopai.com wording before reuse.
- `stepStrip3(n,label,kettle)`: top strip with 4 numbered dots + the step words + a kettle boil-meter ring; `kitchenBg(t,r,boil,ang)` dimmed orbiting kitchen behind the phone; `tapAt()`.
- label-free stills at t 2000-2005 for the grid post (`node pipeline/slides/stills.js <proj> 2000.5 ...`; stills.js now launches with swiftshader flags so 3D projects render).
Build: `bash build3d.sh $P`, `node render.js a b` + `node render.js c d` in the background (~6 min for 32 s).
Facts used (RUNBOOK 0h, memopai.com checked 2026-12-01 14:15): Start now -> Monthly €3.99 / Yearly €32 -> Your WhatsApp number -> Continue to payment (Cancel anytime) -> You're all set -> Open WhatsApp -> say hi -> tell it what to remember.
