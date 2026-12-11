# stars_3d: kit v42 (2026-12-11 08:00 REMINDER OF THE DAY, FIRST 3D reminder of the day: 'Dad! The whole street's watching the shooting stars... and you're asleep!')
Build: copy every *.js from `pipeline/examples/santarun_3d/`'s build list (hop_3d/*.js + grey_3d/grey3d.js + tall_3d/tall3d.js + back_3d/back3d.js + tree_3d/tree3d.js + santarun_3d/santarun3d.js) + `meteor3d.js` + `scenes3d.js` + build3d.sh here, plus three.min.js (`npm pack three@0.149.0`) and `pipeline/assets/*.png`. Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~3 min for 27 s.

`meteor3d.js` (new):
- `meteors(t,{rate,seed,rad,len,dz})` a meteor SHOWER drawn in 2D but projected from 3D (radiant point `rad` in world coords, streaks fly away from it), so it moves correctly with crane/tilt/orbit moves. Call after cam3/finish3. `dz:-1` flips the main direction (use when the camera looks toward +z). Put the radiant ~20-40 units in front of the camera for visible streaks.
- `SKYSTAR` clean star-field sky texture (no city-window skyline) + `skyStars()` after `townLight(t,'night')` = for shots that look UP into the sky (the old SKYN shows yellow window rectangles when you tilt up).
- `BLANKETS` 6 tartan picnic blankets + `blanketAt(i,x,z,ry)`; `lie(c,o)` any mkChar lying on its back, face up (feet at x,z; head toward -z rotated by o.ry; arms `aL/aR:-2.9` = hands behind head).
- `zzz(worldPoint,t,{sz,a})` rising 'Z z z' anchored to a 3D point (window, sleeping kid).
- Cast DAD42 (purple jumper, glasses, stubble, brown skin), KID42 (orange coat, black pony with green tie; use s:.72-.8).
Gotchas: hide `CARDS` (back3d) and `LIBSIGN` (tall3d) and the tree at TOWN local (6.4,0.5) when shooting the right-row house at z=1 (front at local x 6.86, door z 1.9, lower window z -0.2).
Framing: house + kid + neighbours = cam [OX-1.6,2.5,2.7] look [OX+4.6,1.9,-0.3] fov 52; sky-up = cam [OX+.2,.9,3.8] look up -z, fov 60; doorstep = cam [OX+2.9,1.8,4.1] look [OX+6.1,1.6,1.7].
