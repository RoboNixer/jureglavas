# giant_3d: kit v25 (2026-12-06 20:00 IN THIS TOWN 2 #13, 'when you forget something, a GIANT one floats over your head until you do it')
Build: copy every *.js here + build3d.sh into the project (full 3D file set incl. ghost3d.js + the new giant3d.js), plus three.min.js (`npm pack three@0.149.0`).

`giant3d.js`:
- `mkCookie(burnt,par)`: faceted low-poly cookie (chips; burnt = charred).
- `GIANT.cookie / .milk / .bin / .gift`: giant floating props (hidden by begin3d). `giantOver(g,c,t,p,{h,base,tilt,spin,ph})` floats one over character c's head; p 0..1 springs it in (pass `base:7` for milk, `2.2` for the bin).
- `smoke3(x,y,z,t,a)`: 8-puff rising smoke/steam pool. `TRAY3` + `trayAt(c,t)`: baking tray of 6 golden cookies held in front of c (with steam).
- `CROIS` + `croisAt(x,y,z,t,s)`: giant croissant (the bakery-sign callback).
- `apron3(c,col)`: apron on any character. Cast `GRAN13` (white bun, glasses, raspberry cardigan, apron), `IVO` (kid, red beanie, blue top).
Scene helpers (scenes3d.js): `walkers(t,r,'pop'|'all'|'clear')` = pavement walkers whose giant milk/bin/present pop in (drone opener) or poof away (payoff); `voiceBubble(y,p,t)` = WhatsApp voice-note bubble with waveform + transcript.
GOTCHAS: Gran's gate (town local x 5.8, z 2.4) had a lamp post (5.2, 5) and the parked red car (2.2, 2) in every shot; scenes3d.js hides those two TOWN children at load. Shoot the gate from ACROSS the road (camera x ≈ OX-1.8, z ≈ GZ+2.6, fov 52): from up the street the tree + lamp cover her and she lands in the red right column. Captions moved to capMid(1450) so they don't sit on faces in the medium shots.
