# antlers_3d: kit v48 (2026-12-12 20:00 IN THIS TOWN 2 #25, 'when you forget something, you grow REINDEER ANTLERS. Until you do it')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back_3d/back3d.js` + `tree_3d/tree3d.js` + `bubble_3d/bubble3d.js` + `spin_3d/spin3d.js` + `penguin_3d/penguin3d.js` + `antlers3d.js` + `scenes3d.js` + build3d.sh here, plus `pipeline/assets/*.png` and three.min.js (`npm pack three@0.149.0`). Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~5 min for 38 s.

`antlers3d.js` (new):
- `antlers(c,size,t,{nose,lights,wob,grow})` reindeer antlers on ANY character's head (call after P(c,...)): size 0..2.4 (grow them a step per day = escalation in one picture), `nose` glowing red nose with a pulsing halo, `lights` blinking fairy bulbs on the tines, `wob` springy sway (3 = big wobble when they turn), `grow` 0..1 spring 'boing' sprout. hideAntlers() is automatic in begin3d.
- `BOWL3` + `bowlAt(x,z,fill,{pour:t,s})` blue cat-food bowl, biscuit mound by fill, biscuits falling in while `pour`.
- `catPlain()` (runs at load) hides shrink3d's CAT saddle/stirrups = an ordinary orange cat (catP as before).
- Cast LUKA48 (teen, blue hoodie, spiky hair, brown skin), SIS48 (little sister, yellow, pony).
Framing: antlered characters are ~4 units tall: look at y 2.0-2.2 and use pre(...,k 2.0-2.3), or the antlers crop at the top. Hide walkers that come closer than the hero (folk() skips z > NZ+1). Dusk town (townLight 'dusk'). Sound gag: own-synth `jingle()` sleigh bells every 1.2 s + `boing()` on each growth + `meow()` (cues.py).
