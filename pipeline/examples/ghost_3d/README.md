# ghost_3d: kit v24 (2026-12-06 12:00 IN THIS TOWN #12, 'when you forget something, you turn INVISIBLE until you do it')
Build: copy every *.js here + build3d.sh into the project (full 3D file set incl. roof3d.js + the new ghost3d.js), plus three.min.js (`npm pack three@0.149.0`).

`ghost3d.js`:
- `ghost(c,a)`: fades ONE character (clones its materials once, so shared ML() colours of other characters are untouched; the face material is made transparent in place). a 1 = solid, 0 = gone. Meshes flagged `userData.keep` never fade, so an invisible person = floating hat + glasses + scarf that still walks/bobs. Ghost state persists between shots: reset with `ghost(c,1)` in every shot's base() (done in scenes3d.js `base`).
- `ghostKit(c,{hat,pom,scarf,glasses})`: bobble beanie (+ pompom), round glasses, knitted scarf with a tail, all keep-items. Returns c. Townsfolk T1/T3/T4/HUSB get kits in their own colours.
- `ghostPuff(j,x,y,z,p)`: sparkle ring when someone vanishes or comes back (tinted poof() pool from snow3d.js).
- `FBALL` + `ball3(x,y,z,t,{spin})` low-poly football; `dogHat(on)` red bobble hat on REX.
- Cast `MUM12` (brown skin, long dark hair, mustard coat, red bobble hat, round glasses, teal scarf), `TEO` (kid, black spiky hair, green football kit, white shorts).
Scene helpers (scenes3d.js): `walkers(t,r,'out'|'in')` = pavement walkers that vanish/return one by one with puffs; `teoBall()`.
Gotchas: the left pavement walkers (x = OX-3.9) cross the BENCH2 spot, so don't run walkers() in a low bench shot (T3's kit overlapped Mum's). Box characters need the camera 6-8 units away for full bodies (5 was too close in the bakery shot).
