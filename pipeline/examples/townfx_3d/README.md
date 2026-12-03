# townfx_3d: kit v17 (2026-12-03 22:30): the IN THIS TOWN opener, plus a better look and more life
Owner (live, 2026-12-03): "In this town videos should start with 'in this town' and then from top, and make the graphics and animations and everything better."

Demo: `opener_demo.mp4` (11 s, upside-down town at dusk). Line 1 is the narrator: "In this town, when you forget something, you turn upside down. For an hour." It plays over a TOP-DOWN drone shot that spirals down over the roofs while townsfolk flip in the street below, then swoops into the street and lands on the hero. The kid line comes second.

Build: copy `lib3d.js stage3d.js home3d.js police3d.js town3d.js cloud3d.js shrink3d.js stone3d.js float3d.js` from `../float_3d/` and `upside3d.js` from `../upside_3d/`, then add this folder's `townfx3d.js`. The `build3d.sh` here already concatenates `... upside3d.js townfx3d.js scenes3d.js`. For three.min.js, run `npm pack three@0.149.0` and take `package/build/three.min.js`.

`townfx3d.js` (everything is opt-in; load it after town3d/upside3d):
- `droneOpen(t,r,{dur:4.4,h:44,end,look,spin,fov})`: top-down drone descent, then a swoop that lands on `end`/`look`. Returns the progress k. Time the rule picture (people flipping, floating, glowing) to happen below the camera at r≈1-2.5 s.
- `townTitle(p,{l1:'IN THIS TOWN...',l2:'forget something = you <rule> <emoji>',y:560})`: kinetic title (words drop in on a spring, gold underline, rule chip). Use p = C((r-.15)/3.2).
- `townFX(t,mode)`: call it after townLight AND after the camera is set (right after droneOpen/cam3), because the rim light follows CAM. Adds depth fog per mode, a brighter key light and a rim light. The sky and stars are excluded from the fog.
- `grade(mode,.55)`: 2D split-tone + sun leak + vignette, after cam3. Keep a ≤ .6 (.9 looked pink).
- `townLife(t,{cars,birds,smoke,sway,motes,snow,birdZ,motesZ,carZ})`: moving traffic (centre lane, clear of the parked cars), a circling bird flock, chimney smoke, swaying trees, dust motes or snow. Set `cars:0` in low street-level shots next to the road, or a passing car blocks the camera.
- `squash(c,p)`: squash-and-stretch on a landing. `lookAtCam(c)`: the ry that turns a character to the camera.

GOTCHAS: lamp posts stand at town local x=±5.2 (z 14, 5, -4, -13, -22 on the right). A low camera at local x≈4.2, z≈-13 sits inside a lamp post and shows a big dark slab; the end camera here is [PX+7.6,1.15,HZ+8.2]. Render time: the 11 s demo took ~4 min.
