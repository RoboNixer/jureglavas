# dentist_3d: LOW-POLY 3D POLICEMAN (2026-12-09 16:00) 'He showed up to the dentist on time. So the dentist called the police.'
Kit v33 on top of `passport_3d` (build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js callback3d.js library3d.js jungle3d.js airport3d.js dental3d.js scenes3d.js`; three.min.js from `npm pack three@0.149.0`).
Feature shown: ONE-OFF reminder a week ahead + SNOOZE ('Remind me Wednesday at 8: dentist at 9 🦷' -> 08:00 ping -> 'snooze' -> 08:10 ping -> he goes himself).
- NEW `dental3d.js`: DENT clinic at x=1300 (`begin3d('dent',{bg:0xbfe3d6})`, scene helper `clinic(t,o)` -> `dentMood(t,{cops,xr,lamp,swing,aim})`):
  - mint tiled room, back wall z=-4 with a real window HOLE onto a snowy street (houses, lamp, falling snow `DSNOW`), X-ray light box x 2.4 (`xr` flips 'X-RAY · SCANNING…' -> 'SAME TEETH ✓'), '🦷 SMILE CLINIC' sign, clock, toothbrush poster, sink cabinet, EXIT door x 6.2.
  - reclining DENTAL CHAIR at the origin facing +z, spittoon, tool tray, swinging chair LAMP `DLAMP` with a SpotLight + light cone (`lamp:1` = interrogation lamp, `swing`, `aim`).
  - waiting room on the left: orange chairs, fish tank with swimming fish `DFISH`, plants, magazines.
  - `patSit(t,o)` = PATI seated in the chair (y -.08, lean -.3, sitPose) + paper BIB; for anyone else copy the 3 lines in shot I.
  - props `BIB`, `DRILL3`, `PCARD` (patient card 'NAME: CHIEF · LAST VISIT 2017 ❌', pinTo a hand).
  - Cast: DENTI (dentist: white coat, teal scrubs, black bun, glasses), PATI (patient: green tracksuit hoodie, ginger slick hair, moustache).
- Framing: a full chair + two people needs the camera ~4-6 units away (fov 46-50); a standing character at x+.95 z>.5 blocks the camera, keep visitors behind the chair line (z<0) or to the left.
