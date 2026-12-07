# passport_3d: LOW-POLY 3D POLICEMAN (2026-12-07 16:00) 'His passport was valid. The airport called the police.'
Kit v27 on top of `jungle_3d` (build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js callback3d.js library3d.js jungle3d.js airport3d.js scenes3d.js`; three.min.js from `npm pack three@0.149.0`).
Feature shown: ONE-OFF reminder for yourself, months ahead ('Remind me 1 June at 9: renew my passport ✈️', sent Sun 15 Mar) -> 09:00 ping -> he renews it himself.
- NEW `airport3d.js`: AIR check-in hall at x=1100 (`begin3d('air',{bg:0x9fd0f0})`, scene helper `hall(t,o)`):
  - floor-to-ceiling GLASS back wall (z=-7, mullions only) onto a real 3D apron: tarmac, runway, terminal, control tower, cloud sky; parked jet `PLANE3` + `planeGo(p)` taxi + take-off.
  - 3 check-in desks at z=-2.5 (agent behind at z=-3.2 ry=0, traveller in front z=-1.45 ry=PI), monitors 'CHECK-IN 12', luggage belts, red ALARM beacon, departures board (`closed` flips every row to CLOSED), stanchions, pillars, palms, benches, signs, clock.
  - X-RAY machine along x (local 3.8..7.4, z=1.8) with a screen that flips to 'VALID ✓' (`xr`), tray `XBAG`, passport `PASS3` (scale 2 on the belt), second passport `PASSC`.
  - `airMood(t,{alarm,cops,closed,xr})`, `paxWalk(t)` two extras pulling suitcases across the hall.
  - Cast: TRAV (mustard coat, beard), AGENT (navy uniform, red scarf, long hair), PAX1, PAX2.
- Framing: the X-ray machine needs the camera ~8 units away (fov 40); close shots of the desk work at 3-4 units.
- Hook experiment: first POLICEMAN that opens on a character's quoted line at 0.05 s (agent close-up), narrator claim second.
