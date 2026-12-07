# beard_3d: kit v27 (2026-12-07 20:00 IN THIS TOWN 2 #15, 'when you forget something, your HAIR grows. And grows. Until you do it')
Build: copy every *.js here + build3d.sh into the project, plus three.min.js (`npm pack three@0.149.0`). build3d.sh concatenates hair3d.js after walkhouse3d.js, before scenes3d.js.

`hair3d.js` (new):
- `mkRope(col,w,h,n)`: a hair/beard rope of n flat box segments (0.22 units each, max n*.22 long) + a tuft tip. Hidden by begin3d (pushed to PHONES).
- `ropeAlong(R,pts,len,{t,sway,ground})`: lays the rope along any world polyline up to arc length `len` (animate len to grow/shrink); `sway` = S-wiggle after arc length `ground`.
- `hairTrail(c,R,len,{t,anchor:'chin'|'back',sway})`: beard from the chin / hair from the back of the head, down to the ground, then `len` units trailing BEHIND the character (follows ry). len can go negative down to the drop length = the rope fully zips back (use with addBeard for a normal beard left over).
- `HAIRCOL` = white/red/grey/black/brown.
Scene file: `beardAcross(t,len)` = Grandpa's beard laid across the whole road with a curl at the far kerb; `walkers(t,shr)` townsfolk dragging hair, `shr` shrinks them one by one; cast GPA15 (bald + white beard + glasses, cardigan), NIKO (kid), MUM15 (curly), HORV15 (long-haired neighbour, the callback), SING[3] carol singers in robes, SCARF (red scarf on GPA15.body); XTREE scaled 2.6 = the town Christmas tree.
GOTCHAS: a long line on the ground only reads if the camera looks ALONG it (camera on the far pavement looking back at the owner); with fov ~50 the visible half-width at 9 units is only ~2 units, so aim the camera at the character, not at the road centre. Cover: put the face at y >= 850 (fov 66, look y 1.75) so the 3-line title never covers it.
