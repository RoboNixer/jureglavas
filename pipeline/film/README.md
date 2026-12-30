# FILM style = THE ONLY VIDEO STYLE (owner, 2026-12-29 02:47: "From now on all videos should be in this profesional style")
Every English Memopai reel, every slot, every series. Cartoons (`pipeline/pro` kits, look3, low-poly, Gary, puppets) are retired for video. Model films: `cake/mums_birthday_cake.mp4` (best structure) and `phone/the_phone.mp4` (approved look). Rejected: `test_rose_and_frank.mp4` (dolls + TTS dialogue).

## How a run makes one film (0 Higgsfield credits)
1. `bash pipeline/film/setup.sh` (~1-3 min, must end with FILM_SETUP_OK).
2. Copy `pipeline/film/cake/` to `~/vid/<slug>/` (skip the mp4). Write the story, then a NEW set, camera plan and lighting: never the same room, hero object and colour mood as the last 3 films. Reuse helpers from set2.py / room.py (sky by `hour(h)`, candles, crockery, phones, cards, trees, balloons).
3. `narr.py` (see NARRATION) -> `tex2.py` + `node ui.js` -> `film.py test t1,t2,...` and LOOK at one still from EVERY shot, fix, repeat. Animate only after the stills are right.
4. Render with `nohup python3 film.py render > r.log 2>&1 &` and poll in calls under 10 minutes. ~10 s a frame at 600x1068 on 2 cores. BUDGET: at most ~500 rendered frames (~80 min): slow shots at 12 fps, comp.py makes the in-betweens. It resumes: frames that exist are skipped. Work on score.py and captions meanwhile.
5. `score.py` -> `comp.py` -> final.mp4. Check safecheck.py, a 2 fps contact sheet, loudness (-14 LUFS, peak under -0.5 dB) and that the voice is clear over the music.
6. Save the project (py/js/html, no frames) in `pipeline/film/<slug>/` and list new reusable props here.
## NARRATION (owner, 2026-12-29 03:20: "make the voices better, less gaps between the sentences and words, more interesting so its a interesting talk") - overrides vo.py and the slow one-line-per-shot reading in cake/ and phone/
Use `narr.py`, never vo.py: `script.py` = `LANG='en'; VOICE=None; PARTS=[(tag, text, mood, beat)]`, then `python3 pipeline/film/narr.py <projdir>` -> l_<tag>.wav for score.py + talk.wav + parts.json (start and end of every part). Do this BEFORE fixing CUT: the talk sets the length of the shots, the shots don't stretch the talk.
- **Write a talk, not captions.** Someone telling a friend what happened: a question to the listener ("You know what my mum did last year?"), a reaction ("Her own cake!"), "and the worst part?", contractions, one concrete funny detail, sentences of different lengths. Banned: a row of separate 3-6 word statements ("She waited all day. We all forgot.").
- 2-3 connected sentences per part, 4-6 parts, 60-85 words for 24-32 s. Moods: hook, tell, low (the quiet line), up (surprise, payoff).
- **Pauses (owner, 03:45: "a little more pause after a sentence ends where the pause is needed"):** narr.py gives every sentence end a real breath (.34-.45 s) and keeps commas and words tight (max ~.12 s). Put `|` after a sentence for a longer pause (.65 s) before a punchline, an answer or a reveal ("And the worst part? | Every single one of us..."); at most 2-3 per film. Beat between parts .34 s; ONE long beat (.75 s) after the `low` line. No other dead air: she talks across the cuts. Target 18-25% silence.
- **Voices chosen by the owner:** English = warmer blend `af_heart*0.6+bf_emma*0.4`, Croatian = the younger man, speaker 5 (both are the defaults in narr.py; leave VOICE=None).
- Several shots per part, a cut every 1.5-3 s, so the picture keeps up with the talk. Music ducks under the voice.
- In every script, the CTA is one spoken sentence, not a list of fragments.

Length 18-35 s; shorter films render faster. Hands, backs, shadows and traces of people are fine; no doll or cartoon faces, and no real person's likeness.
3D puppet film in Blender Cycles (`pip install bpy`, Python 3.13), 0 Higgsfield credits (owner: "just Claude, no Higgsfield").
Order: vo.py (voices) -> node ui.js (phone screens) -> film.py test t1,t2 | film.py render 0 999 1 (12 fps, ~10.5 s a frame, ~50 min for 23 s) -> mix.py -> comp.py.
pup.py = puppets (face, lids, brows, mouth, arms), room.py = living room + lights, film.py = shots and acting.
## What the owner's 9 reference videos teach
1. The first line makes the viewer ask a question; the ending answers it (hook = question, payoff = answer).
2. It starts mid-scene with someone talking. No narrator setup, no intro.
3. One place, two people, one feeling. Under 12 lines, 1-8 words each.
4. A misunderstanding flips halfway (dirty spot = dog's last paw print; ID check = a birthday gift).
5. Close-ups of faces and 1-2 s of silence after the emotional line.
6. The product is the thing the story turns on, shown once, on a phone.
7. Last line answers or rhymes with the first. One call to action, over the last shot.
8. 1-4 word captions, one short label at the top for the first seconds.

## Owner feedback 2026-12-28
Rose and Frank (puppets + dialogue, test_rose_and_frank.mp4): REJECTED, "very bad". No dolls, no TTS dialogue. He wants it like his reference videos, with that sound and music that builds up.
Test 2 = `phone/` ("This phone hasn't rung in 61 Sundays"): realistic objects, almost wordless, one place changing through time.
Sound recipe (score.py, real instruments from GeneralUser-GS.sf2 with tinysoundfont): lonely piano -> theme -> 8-beat climb (strings, horn, choir, timpani, faster ticking) -> hard stop, 1 s of silence -> phone buzz -> ring -> full orchestra on the payoff.
Render: Cycles 600x1068, 5 samples, 24 fps, ~6.5 s a frame, ~65 min for 25 s.

## Owner feedback 2026-12-28, 14:00
"The Phone" (phone/the_phone.mp4): LOOK APPROVED ("like this is good"). Next step he asked for: "make the stories more clear and more emotional". (Switched on 2026-12-29: see the top of this file.)
What was unclear in The Phone: nobody says who 'she' and 'him' are until shot 3, and nobody is ever seen texting Memopai, so the reminder comes from nowhere.
Story rules from now on:
1. Line 1 names the person and the problem in plain words ("My mum baked her own birthday cake.").
2. Told in the first person by someone who is part of it ("we all forgot"), never a narrator judging a stranger.
3. The picture alone tells it: numbers, name cards, a clock. Chips LAST YEAR / THIS YEAR for the time jump.
4. Show the text to Memopai and its answer, then the reminder arriving (real features only: here, remind several people, each taps Accept once).
5. One quiet, painful moment with the music cut off, then the same place again, put right.
6. End on a small trace of the person (her glasses on the kids' drawing), not on the logo alone.
Test 3 = `cake/` ("My mum baked her own birthday cake", 35 s), shown to the owner again on 2026-12-29; he answered 'all videos in this style'. Order: vo.py -> tex2.py + node ui.js -> film.py test t1,t2 | film.py render (~500 frames, ~8 s each, about 70 min on 2 cores; slow shots at 12 fps, the in-betweens are made in comp.py) -> score.py -> comp.py.
Setup: pip install bpy, tinysoundfont --no-deps, opencv-python-headless; ~/tts/gu.sf2 comes from raw.githubusercontent.com (setup.sh does all of this).
New in set2.py: number candles that melt (candles()), party hats, name cards, bunting, balloons, gifts, flowers, reading glasses, standing drawing, three phones on three surfaces; hour(h) = sky and light for any time of day.

## Reusable: `orchid/` ("My neighbour's been watering a plastic orchid for a year", 2026-12-29 13:00, first film with narr.py and the first funny one)
Order: tex3.py + node ui.js -> narr.py -> film.py test | render (720x1280, 6 samples, ~8 s a frame) -> mk_score.py (writes score.py) -> score.py -> comp.py; stills.py + deck.json = the grid post pictures. Files that must lie next to it: pup.py and mascot.png from `cake/`.
- set3.py (real scale in metres, sill top z=0): winter window with frosted panes (frost.png), snow that falls (`snow(t)`), firs, red cottage with lit windows, string lights as bokeh, linen curtains; `hour(h)` = sky, sun and fill for any hour (h may run past 24 for a time-lapse).
- `Orchid(...)`: `set(opens, dead, wind, t)` opens buds one by one, or dries the plant out (stem bends, leaves go limp over the rim, flowers drop and lie on the sill). `Flower` alone works as a prop. `leafmat()` = petals the light shines through, tinted per object.
- `can(tip, tilt, pour, z0, t)` copper watering can with a refractive water stream and splashes; `PUD` puddle; `sheet(png,w,h)` = any handwritten note standing up; brass key with ribbon, shop swing tag on a string, paper bag, plant food bottles, tape measure.
- tex3.py: `hw()` handwriting (Caveat), notes, shop tag, petals with veins, frost with alpha.
- score.py sounds: `water(t0,t1,g)`, `thud`, `dong` (doorbell), ticking that speeds up; pizzicato + clarinet + bassoon = the 'up to something' music for a funny film.
- comp.py: captions as (from, to, text, y) so each line sits on an empty part of the picture.

## Reusable: `chess/` ("My grandad waited four months for me to make one move", 2026-12-29 14:00, first split-screen film)
Order: tex4.py + node ui.js -> narr.py -> film.py test t1,t2a,t2b | render (720x1280, 6 samples, ~8-9 s a frame) -> score.py -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`. `pip install chess`.
- set4.py (metres, table top z=0): GARDEN outdoors with a stone chess table, teal chair, hedge, stone cottage with lit windows, tree. `season(u)` = Aug (0) -> Dec (1) at five in the afternoon: sun, sky, grass, leaves, snow, window light.
- Chess set turned on the lathe (`PR` profiles, real Staunton shapes, knight from a curve): `game(q, fall)` plays ANY game written in SAN (`OPERA`), q = number of moves done; captured pieces go to the side, `fall` tips the king over.
- `pile(s, new)` snow that builds up on the table and on every piece (`blob` caps); `flakes(t,k)`; `leaves(q, only, s)` maple leaves that spin down one by one and get buried by snow.
- `lantern(loc, lit, t)` iron lantern with a flickering candle and warm spill, chalkboard sign on legs (`chalk()` in tex4.py, `sign(k,s)`), enamel mug, biscuits, `phone(names)` for any number of phones.
- film.py: a shot can have two halves ('a' = top 720x560, 'b' = bottom 720x720), comp.py stacks them with a white seam at y 840: the HALF-HALF split. The top half's subject must sit in its lower two thirds (app tabs), the bottom half's in its upper three quarters.
- score.py: `tock()` = a weighted chess piece on stone (one on every sixteenth of the music in the split), `ring()` phone, birds, shrugging bassoon.

## Reusable: `drill/` ("My gran's been asking for her drill back for two years", 2026-12-29 16:00 CHAT STORY, the thread is the spine of the film)
Order: node ui.js -> narr.py -> `set4.py masks` (one mask per tool) -> `tex4.py 1.34` (board.png: every painted outline is cut from the real tool, so it always fits; the argument = size of the tally marks) -> film.py test | render (720x1280, 6 samples, ~12.5 s a frame, 492 frames) -> mk_score.py -> score.py -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`.
- set4.py: `drill(colour, tape.png)` = a detailed cordless drill with a strip of handwritten tape (any colour, stands on its battery); `hammer` with a crocheted grip, `saw`, `screwdriver`, `spanner`, `pliers`, `brush`, `trowel` with painted daisies, `level`; cobalt pegboard, window-pane sunlight (`gobo`: bars seen only by shadow rays), dust in the sun, a drawer that slides (`DR.location.y`), green felt.
- `TEA`: two mugs, teapot, two slices of cake with forks, steam (`steam(t)`: noise on see-through sheets), folded reading glasses. HALLWAY (x=40): oak floor, coral wall, teal door, parcels, umbrella, a cobweb with a spider that comes down its thread.
- A long chat that really scrolls: ui.js takes the whole thread as one tall picture, `scroll(p, last)` moves the UVs under a fixed header. `flat(loops)` = any cut-out metal or wooden plate from a 2D outline with holes; `loft(sections)` = any rounded tool body.
- mk_score.py: nylon-guitar waltz + clarinet + solo violin (the 'family' sound); sounds `chalk`, `slide` (wooden drawer), door creak, `whoosh`.

## Reusable: `porch/` ("My dad's porch light is after that record", 2026-12-29 18:00, first match-cut film)
Order: tex5.py + node ui.js -> narr.py -> film.py test t1,t2 | render [from to] (720x1280, 6 samples, ~8 s a frame) -> score.py (reads the synth helpers from chess/score.py) -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`. score.py has the absolute path of chess/score.py on line 1: adjust it.
- set5.py: four sets at x = 0 / 20 / 40 / 60 in four collections; `use('A'..'D')` shows one.
- `Bulb(at,parent)`: old carbon-filament bulb; `.lit(k,W,t)` k 1 -> 0 fades white, orange, red, dark. `glassm()` = noise-free thin glass (jars, windows, drops, boxes).
- A: vintage fire engine front, brick wall, helmets. B: porch with gooseneck lamp, red panelled door (letterbox, knob, number via `digit()`), lit window with curtains, wellies, bay tree, umbrella, wet stone; `porch(t,k,moon,win,W)` in film.py = lamp on/off, moonlight. C: kitchen worktop with green tiles, `kitchen(day,...)` day/night, food box with roast potatoes, `sticky(png,parent)` curling note, keys with a heart fob, mug, lemons. D: armchair table, `clockset(h,m)` alarm clock with real hands, crossword, glasses, tea, window with raindrops, `dad(h,m,'up'|'asleep')`.
- comp.py: `rain(a,t,amt)` 2D rain lit by the picture, chips with a running clock. score.py: `rain()`, `snap()` switch, `jangle()` keys, filament hum, music box ('mbx').
- ui.html: chat list screen (`list`), a second person's chat (`dad1`, `dad2`).

## Repo tip
`git clone --filter=blob:none --no-checkout --depth 1 --branch memopai-media <url>` then sparse-checkout `/pipeline/film/`, `/pipeline/pro/posts/`, `/pipeline/*.sh`, `/pipeline/*.py`, `/pipeline/RUNBOOK.md`, `/daily/*.md`; add files elsewhere with `git add --sparse`. A full checkout is over 7 GB.
## Reusable: `doorpost/` ("According to our door, my daughter went straight from three to twelve", 2026-12-29 19:00, first film with PEOPLE, as shadows)
Order: tex5.py + node ui.js -> narr.py -> film.py test | render (720x1280, 6 samples, ~11-12 s a frame) -> score.py -> comp.py; stills.py + deck.json = the grid post pictures. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`.
- **Shadow people (tex5.py `stand()`, `run()` -> sil.json, set5.py `person(name, x, flip)`)**: silhouettes built from limbs, blurred and thresholded so the joins are smooth, any height, age, hair (pigs, pony, bun, bob, headphones), skirt, school bag, arms, tiptoe, book on the head. In the set they are cards only the SUN sees (invisible to the camera, excluded from the fill light by shadow linking), so the shadow bends over the skirting board and the post and disappears when the sun goes in. This is how to show a real person acting without a doll or a face.
- set5.py (metres, wall y=0, floor z=0): coral hallway wall with skirting, oak planks, cream door post and jamb, a child's room out of focus behind it (`KID` bunting, blocks, balloon | `TEEN` fairy lights, poster, guitar), light switch; `light(sun, az, el, c, fill, cool, t)` = low sun through an invisible window grid with leaves moving, `cool` = a cloud.
- `decal(png,w,h,x,z)` + `reveal(o,r)` = crayon marks that get drawn from left to right; tex5.py `crayon()`, `line()`, `text()` make any crayon writing with alpha. Many decals over each other need transparent_max_bounces 20.
- `pencil(tip, tilt)` pencil on a string that draws or hangs still (`pencil(None, 0, sway)`); `shoe('sn'|'we', L, colour, sole colour)` trainers and wellies in any size; wax crayons `cray()`; teal table with the phone.
- score.py sounds: `scratch()` crayon on wood, `step()` small running feet, `whoosh()`; music box that counts, ten notes up the scale for ten months.

## Reusable: `snowman/` ("There's a snowman living in our freezer", 2026-12-29 20:00, first film with a REAL-OBJECT character)
Order: tex6.py + sil6.py + node ui.js -> narr.py -> asr.py (checks what the voice really says, see below) -> film.py test t1,t2 [small] | render (720x1280, 6 samples; freezer ~18 s a frame, garden 9, phones 7) -> score.py (reads the synth helpers of chess/score.py, path on line 1) -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`.
- **set6.py `Snowman(R, parent, loc, snow, ...)`**: a snowman of any size from a list of (radius, height): coal eyes, carrot, pea buttons, twig arms, striped knitted scarf; `.show(eyes=, nose=, scarf=...)` switches parts on one by one (stop-motion dressing). Works at 12 cm and at 1.6 m.
- FREEZER: butter-yellow retro fridge-freezer, `door(a)` opens on its hinge, `freezer(k, room, day)` = inside light / warm kitchen lamp / daylight, frost and icicles, letter magnets, magnets, a drawing that slips (`drawing(angle, fall)`); `flick(t,t0)` = the light stutters on. `stock(month)` = which packs stand where.
- Packs from flat pictures: `pack()` crinkled plastic bag full of peas/berries, `carton()`, ice-cream tub, ice-cube tray, ice lolly, foil egg, cocktail umbrella, glowing pumpkin, witch's hat, bunny ears, sunglasses.
- **tex6.py `kid(im, text, ...)`**: a six-year-old's block letters (own strokes, uneven size, tilt and baseline) for signs; `card()` cardboard; crayon drawing `crayon()`, `scrib()`, `circ()`.
- GARDEN `garden('thaw'|'morn'|'dusk')`: wet lawn with wellies and the last lump of snow | sunny snow with footprints (`h_snow`) | blue dusk with lit windows; firs, fence, brick house, mittens, carrots. Three shadow people on the snow (sil6.py `body()`, front view with bobble hats, `leo0..3` = a jump).
- comp.py: `mist()` cold air that rolls out when the door opens, `flakes()` snow in three depths, `rain()`; captions with a dark pill on white pictures.
- **Check the voice (asr.py)**: `pip install sherpa-onnx`, whisper base.en from the k2-fsa GitHub releases (200 MB, 20 s) and read each part back. narr.py can put a sentence pause in the wrong place ("So ... I asked"), most often when two very short sentences follow each other: join them with a comma.

## Reusable: `golddress/` ("My gran's gold dress has spent the last three New Year's Eves in a shop window", 2026-12-29 22:00, first SEQUIN film)
Order: tex.py + node ui.js -> narr.py -> film.py test t1,t2 [scale] (.5 = 4 s a still) | render (720x1280, 6 samples, ~14 s a frame for the window, 7-10 for the rest) -> score.py (reads score_chess.py = a copy of chess/score.py) -> comp.py (`FD=pv python3 comp.py t1,t2` = preview the finished look on test stills while the film renders). Files that must lie next to it: pup.py from `cake/`, mascot.png, caveat.ttf from `orchid/`, score_chess.py.
- **set7.py `sequin(name, colour, dark, size)`**: any surface covered in sequins that flash as the camera moves (Voronoi cells, one random normal per cell). `grid(name, f(u,v), ...)` = any surface from a function, with UVs. `gown(a, v, twist, flare)` / `regown()` = a long evening gown that can spin; `loft(T)` = tailor's dress form (woman or man) from a table of widths; `stand()`.
- `HIM` = a tuxedo on a dress form: satin lapels, wing collar, bow tie, studs, `ARM` round her waist with a white glove or `ARM2` hanging. `patch()` = cloth laid on the front of the jacket.
- Window: velvet curtain, checker floor, strings of bulbs, hat boxes, `hat()` party hats, `flute()` champagne, paper streamers, `hangsign(png, form)` card on a ribbon round a neck, `SH` swinging "we're shut" sign.
- Work table: gift box with tissue and a folded sequin dress (`fold`), green cutting mat, strap being mended with needle and red thread, repair ticket, spools; velvet with loose sequins for phones (`blights(x)` moves the lights along with the object, or the phone shots go black).
- Gran's room: parquet, art-deco wallpaper, wall clock `clockset(h,m)`, record player, `slipper(parent, c1, c2, c3)` tartan slippers, **`spots()` = mirror-ball light**: a point light that shines through a Voronoi pattern, rotate the mapping and the dots travel over the room. **sil.py `dancers(t)`** = two dancing shadows rebuilt on every frame.
- comp.py: `glints()` star flashes on the brightest sequins, `fireworks()` reflections in the glass, `snow()`. score.py: `waltz()`, Auld Lang Syne `lang()`, `boom()` firework, `toot()` party horn, `clink()`, `strike()` clock.

## Reusable: `voyager/` ("My best friend texted me in March... by December my answer was out there with Voyager", 2026-12-30 10:00, first film in SPACE)
Order: `npm pack astraeus three-globe` (planet maps, see below) -> tex7.py (after `node ui.js`, it also pre-saturates the screens) -> narr.py -> film.py test t1,t2 [small] | render (720x1280, 8 samples; **space ~3-5 s a frame, the cheapest set we have**, kitchen 7-13, cafe 7) -> score.py -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`. score.py reads the synth helpers of chess/score.py (path REPO on line 1).
- Maps: from the npm package `astraeus` (src/assets/textures): earth-bmng-july-4k, moon-lroc-2k (NASA), mars-2k, jupiter-2k, saturn-2k (Solar System Scope, **CC BY 4.0: credit in every caption**); clouds.png from `three-globe`. Copy them into the project folder.
- set7.py: `usphere` + `planetm` + `halo` (atmosphere lit only on the sunny side) = Moon, Mars, Jupiter, Saturn with rings, Earth with clouds, one collection each; `sky(k, rot, amb)` = 8k star sky with a milky way (rot turns it: put the blue band behind the subject); `sun_(k, rim)`.
- **Voyager 1** built from code (dish, ten-sided bus with foil and blankets, golden record, science boom, three batteries, magnetometer boom, antennas): `vo(at, axis, spin, s)`, axis = where the dish points. `signal('in'|'out', r, at, axis, ...)` = glowing radio rings.
- `drift(k, d, t)`: a phone that keeps tumbling in the same spot of the frame while the planets change behind it (match cuts). `dim(k)` its battery.
- KITCHEN `kitchen(day, spring, screen, at, rot, night)`: red gingham cloth, enamel jug with daffodils and toast (March) | mandarins, fir twig, candle glass, fairy lights (December). CAFE: marble table, two cappuccinos with latte art (`cup(x,y,rz,mat,'heart'|'planet')`), a napkin with any drawing (tex7.py: `wob`, `circ`, `txt` = wobbly pen), gingerbread stars.
- comp.py: `zoomblur()` streaks for a fast flight, the middle stays sharp. score.py: `ping()` radio ping with echo, `whoosh(t,d,g,lo,hi,pan)`, `boom()`, `clink()`, and a three-note question in the celesta that is only answered when the friend answers.
- **Animatic first**: `anim.py` renders every 6th frame at 360x640 in 2 minutes; run it through comp.py and look at the whole film with captions and chips BEFORE the long render. It found 9 problems here.

## Reusable: `bath/` ("Every New Year's Eve, our dog moves into the bath", 2026-12-30 08:00, first film with an ANIMAL: a dog with real strands of fur, always seen from behind)
Order: node ui.js -> narr.py -> asr.py -> film.py test t1,t2 [scale] | render (648x1152, 5 samples; bathroom 16-19 s a frame, park 6-9, phones 3-6; 570 frames = 2 h 20 min) -> score.py (reads the synth helpers of chess/score.py, path on line 1) -> comp.py -> gl.py lists frames that jump. Files that must lie next to it: pup.py and mascot.png from `cake/`. `pip install shapely`.
- **set7.py `fur(name, ellipsoids, count, length, flow, material, parent, ...)`**: grows combed, clumped, wavy strands (bpy `hair_curves`, numpy) on any group of ellipsoids; `furmat(name, root, tip)`. Works for dogs, slippers, bobbles, rugs, cats.
- **`Dog(parent, loc, wet)`**: sitting dog from behind; `.pose(turn, nod, tilt, ear, flick, wag, sink, breath, tuck)` = head, ears that prick up, wagging tail, sinking into the bath; `.hat` party hat, `.col` collar. `wet=True` = short, dark, clumped fur. No face is ever shown: no doll.
- Bathroom: `tiles(...)` hand-made glazed tiles (each one tilted a little, so each catches the light), `shell()` + `rim` roll-top bath with claw feet, brass tap and globe lamps, `duck()`, `slipper()`, `flute()`, checkered floor, wet paw prints `paw()`, socks and a blanket over my legs for a shot filmed lying in the bath.
- **`window(bursts)`**: fireworks behind frosted glass, drawn with numpy for each frame, and the window light takes their colour. A picture that changes on every frame must be a NEW bpy image each time: updating pixels in place is ignored by persistent_data.
- set7b.py park: `firtree()` = a real-looking fir from ~6,000 strands with snow on the tips, instanced (use these from now on, not the cone firs); `park(u)` 0 = golden afternoon, 1 = sunset, 2 = night; `Burst()` + `fire({i: age})` rockets in the sky that light the snow; `lead(a, b, sag)`, collar on the snow, brass name tag `tag()`, paw prints pressed into the snow, bench with phone, torch and glove; `bone()` biscuits.
- Light linking (a lamp that lights only the dog) works, but `col` is a global: a lamp added at the end of the file lands in the LAST set's collection and is hidden with it. Link it with `CB.objects.link()`.
- comp.py: in-betweens now move only the pixels that change (mask `w_`), otherwise optical flow tears holes into still patterned areas.

## Reusable: `dover/` ("My dad's been waiting for me in Dover since March", 2026-12-30 12:00, first film with PAINTED BACKDROPS and a false place)
Order: `paint.py dover paris rome` (12 s each) -> tex.py + node ui.js -> narr.py -> mkset.py (glues golddress/set7.py helpers + body8.py into set8.py, path on line 2) -> laundry.py (40 s) -> film.py test t1,t2 [scale] | render (720x1280, 6 samples; garage ~20 s a frame, bedroom 7, phones and cards 4) -> score.py -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`, score_chess.py = chess/score.py, `np/package/land-10m.json` from `npm pack world-atlas`.
- **paint.py = a painter**: any flat PIL picture is repainted with 200,000 real bristle strokes (`repaint(im, name, mask=)`) -> picture + height map for the bump. `mask` leaves part of the canvas bare (half-finished Rome with pencil lines). Works for any "somebody painted this" prop. In the set use the `_t.jpg` copies (richer), AgX washes pictures out.
- body8.py GARAGE (metres, sheet at y=0): whitewashed brick, joists, strip light, shelf with paint tins, ladder; `sheet(png, height)` = a bedsheet pegged on a rope with real folds, `onsheet(px,py)` = a point on it (fairy lights along the painted Eiffel tower); sand, `deck()` deckchairs with a hanging card, straw hat, bucket and spade, sandcastle, `signpost()`, crate + cassette radio; cafe table with cups and croissants, beret; step ladder, `tin()`, `brush()`. `garage('dover'|'paris'|'rome','day'|'eve'|'dusk')`.
- **`bike(name, colour, ...)`** = retro exercise bike (flywheel, crank, km display) and `ride(a)` = two legs in joggers and trainers that really pedal (two-bone IK; frame it so the hips stay out of the picture).
- **laundry.py = cloth simulation**: T-shirts, jeans, jumpers, scarf, towel (`outline()`) dropped one by one over any object, 3 s each, saved as laundry.npz. Hide them one after another for "the pile gets smaller".
- BEDROOM: mustard wall, striped rug, window light, wall map of any place from real coastlines (tex.py `XY(lon,lat)`), pins with flags and threads that travel along a route (`progress(dad, me)`), night with duvet and red LED clock.
- `wood_()` = real wood grain for boards, benches, floors (the old `kind='wood'` waves look like corrugated iron on big surfaces).
- score.py sounds: `sea()`, `gull()`, bicycle `bell()`, `whirr()` flywheel, tape stop (the music slows down and dies).
- **A picture that gets painted while we watch**: `paint.py romef` + rome_reveal.py -> `front(v)` in body8.py moves a ragged brush edge across the sheet (painted picture over bare cotton with pencil lines). Render every frame of it (no in-betweens).

<<<<<<< Updated upstream
## Reusable: `calendar/` ("My mum hid twelve presents in my kitchen this year. I found two.", 2026-12-30 13:00, first film with a WALL CALENDAR whose pages really turn)
Order: `tex.py` (pages, tickets, notes; it uses paint.py for the twelve painted pictures, 1 s each) + node ui.js -> narr.py -> mkset.py (glues golddress/set7.py helpers + body9.py into set9.py, path on line 1) -> film.py test t1,t2 [scale] | anim (every 6th frame at 360x640, 5 min) | render (864x1536, 6 samples; the fan 13-17 s a frame, closed calendar 8-12, phones 7) -> score.py (reads score_chess.py = chess/score.py) -> comp.py; stills.py + deck.json = the grid post. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`, score_chess.py, paint.py from `dover/`.
- **`Page(i, png)`** = one sheet of paper that hangs, lifts and goes over the top: `.set(angle, bend, wave, t)`; `.add(obj, u, s, offset, tilt)` sticks anything on it (coin, ticket, note, parcel) and it travels with the paper. `pages(cur, lift, bend)` = turn one page, `fan(k, t)` = all twelve pages open like a fan with a wrapped parcel on each (k 1 -> 0 falls shut one by one). Works for any calendar, notepad, menu, sketchbook.
- tex.py `page(i, year)`: real month grids for any year (python `calendar`), a painting on top, big month word; `ticket()`, a torn used ticket with a ragged edge and a stamp, `note()` in Mum's handwriting. `x_*` copies are pre-saturated for AgX.
- Props: `coin()` chocolate coin in gold foil, `biscuit()` iced heart, `parcel(c, ribbon, w, h, d)`, foil egg, wrapped sweet, `tape()` strips. Shelf dressings `shelf('feb'|'easter'|'bday'|'oct'|'dec')`: snowdrops and mug | daffodil jug and painted eggs | cake with seven candles, balloons, present | pumpkins and leaves | fir twig, mandarins, fairy lights. Lemon wall, cobalt tiles, sun through an invisible window with leaves (`day(e, c, dx, dz, t)`).
- **THEATRE**: `seat(x, y, num)` red velvet seats with brass frames and number plates, rows behind, stage lights; `coats(on, quiet)` = Mum's scarf and handbag on C12, C13 empty in a spotlight | my scarf and popcorn next to hers. An empty seat with things next to it shows a missing person without a person.
- `S.view_settings.look='AgX - Punchy'` keeps bright sets colourful (Medium High Contrast washes them out).
- score.py: a waltz that gets stuck on one bar, an orchestra tuning up (oboe A, open fifths) behind an empty seat, sounds `paper()` a stiff sheet turning, `coin()`, `munch()`.
=======
## Reusable: `kevin/` ("My son had a pet cricket called Kevin. Kevin was our smoke alarm.", 2026-12-30 14:00, first film whose CHARACTER is a real object with a name and a sound)
Order: tex.py + leaf.py + sil9.py + node ui.js -> narr.py -> asr.py -> film.py test t1,t2 [scale] | anim (every 6th frame at 360x640, 7 min) | render (648x1152, 5 samples; hallway ~9 s a frame, phones 5) -> score.py -> comp.py. Files that must lie next to it: pup.py and mascot.png from `cake/`, caveat.ttf from `orchid/`. `cs.py FD t0 t1 step out.jpg` = contact sheet of any frame folder through comp.py; `pv.py t1,t2` = finished look of test stills.
- set9.py HALLWAY (metres, wall y=0): bubblegum-pink wall, white skirting, oak floor; `hall('day'|'night', t, az, el, colour)` = sun or moon through an invisible window with leaves.
- **`kevin(t, red, green, chirp, press)`**: a detailed smoke alarm (slots, test button with print, LED that lights the wall red or green) with googly eyes that jiggle, paper cricket legs and antennae (`strip()` = a strip of paper along any line). Works for any "object with a face".
- **Cardboard house** with door and windows cut out (front.png with alpha, stacked 5 times = visible thickness), felt-tip flowers, scallop roof, light inside; `ladder(0..1)` of lolly sticks up a wall, `rstick()`; sardine-tin pool with moving water and a cocktail umbrella; saucer; `leaf()` ruffled lettuce leaf (leaf.png | leafb.png with bites) and a whole lettuce head; matchbox letterbox; signs in a child's letters (texlib.py has K, V, P, J now); `stars(n)`; `hand(p)` = cardboard pointing hand on a broomstick.
- **`cricket(on, at, rz, t, nod, s)`** = a real great green bush-cricket: wings, six legs, long antennae that feel around, it nibbles.
- B: red shopping basket from above with lettuce, bananas, tomatoes, `pack()` = 9V battery on a blister card. C: bedside table at 3 am with a red LED clock and curling sticky notes.
- sil9.py `boy('leaf'|'up')` = shadow of a small boy; `person(name, x)`.
- score.py sounds: `chirp()` low-battery chirp, `beep()` the alarm that sings a tune, `cri()` a real cricket, lift music for the shop.
>>>>>>> Stashed changes
