# house_3d: kit v26 (2026-12-07 12:00 IN THIS TOWN #14, 'when you forget something, your HOUSE follows you until you do it')
Build: copy every *.js here + build3d.sh into the project (full 3D file set incl. giant3d.js + the new walkhouse3d.js), plus three.min.js (`npm pack three@0.149.0`). build3d.sh concatenates walkhouse3d.js before scenes3d.js.

`walkhouse3d.js`:
- `mkWalkHouse({col,roof,door,w,h,d,leg,eyes,chim,shoe,legc})`: low-poly house on two legs: lit window EYES with pupils + brows, door + a mouth line, porch awning, chimney, red shoes. Hidden by begin3d (pushed to PHONES).
- `walkHouse(H,{x,z,ry,t,walk,wsp,sit:0..1,mood:'sad'|'happy'|'wide',look:[x,y],s,hop,rock,lean,lit})`: waddle walk (legs swing, body rocks + bobs), `sit` folds the legs and drops the house onto its plot (combine with scene `squashH(H,p)` for the landing).
- Ready-made: `OURS` (yellow, red roof), `H1`/`H2`/`H3` (blue/pink/green), `WHOUSES=[...]`, `KENNEL` (small walking dog kennel, no chimney).
- `XTREE` + `xtreeAt(c,t,{dx,dy,dz,tilt,s})`: decorated Christmas tree carried at a character's side.
- Cast `DAD14` (slick black hair + moustache, navy coat, briefcase via holdL:'bag'), `MUM14` (long blonde hair, teal top), kid `ELA` (pony, yellow hoodie, s .72).
Scene helpers (scenes3d.js): `acceptCard(p,tap)` = 2D WhatsApp invite card 'Mum wants me to remind you' + Accept -> ✓ Accepted with tap ripple (the remind-other-people step), `walkers(t)` townsfolk followed by their houses, `walkersHome(t,r)` houses sit down one by one.
GOTCHAS: the town house at local (-9.2,1) is hidden = the empty plot (PX=OX-7.4, PZ=1). A walking house is ~4 units tall: keep the camera 9-13 units away or it fills the frame; when the camera looks +z, world +x is screen LEFT. Don't name a const `HOUSES` (taken).
