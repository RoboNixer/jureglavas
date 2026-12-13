# Memopai PRO system (owner 2026-12-12 23:40: "professional, ultra creative", English only, no cartoons)

## Reels: premium motion design (`reels/`)
`reel.html` = DOM/CSS motion-design engine, rendered frame by frame by `render_reel.js` (Playwright -> ffmpeg, ~80 s for 17 s).
Project folder (e.g. `~/vid/<slug>`): `script.py` (narrator lines, as before) -> `python3 ../common/vo_core.py` -> `timeline.json`;
`cues.py` (`beat(...)`, `buzz/chime/whoosh`) -> `python3 ../common/score_core.py` -> `mix.wav`; `scenes.json`:
```json
{"cover":{"k":"SUNDAY · 23:47","h":"You’ll remember it <em>tomorrow.</em><br>Sure.","size":120},
 "caps":{"h1":"Be honest. You think you’ll remember it *tomorrow.*"},      // on-screen typewriter text per line, *word* = yellow
 "scenes":[{"at":"h1","dt":-0.35,"kind":"stamp", ...}, ...]}             // each scene starts at a voice line (at + dt) and lasts until the next
```
Preview: `node render_reel.js <proj> preview -1 1.5 4 ...` (-1 = cover) -> `sheet.jpg` (red = unsafe zones). Final: `node render_reel.js <proj> render` -> `final.mp4` (cover = first 0.1 s) + `cover.jpg`.

Scene kinds (grow this list every run):
- `stamp` cinematic atmosphere + timestamp chip: `atm` night|street|dawn|office|violet|dark, `obj` bedside (dark bedroom, phone glowing on the duvet, `time`, `note`)|calendar (`dayname`,`daynum`,`month`), `k` ('SUNDAY · NIGHT'), `time` ('23:47'), `tag` (red stamp e.g. 'CLOSED', `tagAt`), `capY`.
- `lock` 3D-tilted phone lock screen, notifications drop in one by one with a buzz-shake: `date`, `time`, `items` [[emoji, colour, title, text, time]], `gap`.
- `chat` dark 3D WhatsApp phone that slowly turns to camera: `msgs` [{me, text|vn, at, tm}] (Memopai 'typing…' before its replies), `head` {k, h, s, iri, at} big kinetic headline (auto-fit), `notif` [time, text] + `notifAt` (Memopai notification slides in), `ang` [rotY0, rotX0, rotY1, rotX1] (chain angles across consecutive chat scenes + `cut:0` = one continuous phone).
- `cart` (2026-12-13) 3D phone with an online-shop basket: `item` {emo,name,sub,price,added,bg}, `n`, `shop`, `clock`, `head` {k,h,s,at} + `count` [from,to,secs,unit] animated counter headline ('0 -> 24 DAYS'), `tag`/`tagAt` stamp, `done:1`+`tapAt` tap ripple -> green '✓ Order placed' (`btn`, `btnDone`), `bg`/`glow` atmosphere colours, `ang`/`roll`/`zoom`. Example `examples/basket_reel/`.
- `stat` huge Anton number + sub line (fun facts): `big`, `sub`, `atm`; since 2026-12-13 also `count` [from,to,secs,delay,suffix] (animated, en-US commas, works down too: 6,200 -> 6,199), `k` mono kicker, `src` source chip (`srcAt`), `tag`, `y`; expanding rings + slow push-in.
- `thoughts` (2026-12-13) 3D cloud of everyday thought chips drifting past the camera (`items`, `n`, `speed`), live counter (`k`, `count` [from,to] over the scene), one yellow `hero` chip that flies in at `heroAt` and sinks/blurs behind the others at `sinkAt`, `tag` ('BURIED') at `tagAt`/`tagY`. Atmospheres `teal` (deep cyan mind) and `pine` (deep green payoff) added. Example `examples/thoughts_reel/`.
- `maps` (2026-12-13 12:00 STORY) map app on the 3D phone for any 'the shop/office/pharmacy closed' story: search bar (`q`), map with roads, park, river and street labels (`streets`), pulsing blue location dot, red pin that drops and bounces (`pinAt`), place card sliding up (`cardAt`) with `place` {name, sub, st 'Closed'|'Open', stCol, when}, action buttons + photo strip; timestamp chip `k`/`time`, phone `clock`, stamp `tag` + `tagCol` (green for the payoff) + `tagY`, atmosphere `bg`/`glow`, camera `ang`/`roll`/`dy`(260)/`sc`(.86)/`mz` (map zoom). Use it twice: frame 1 'Closed' and the payoff 'Open' (loop). Example `examples/drycleaner_reel/`.
- `end` brand end card: glossy floating mascot, Memopai wordmark, memopai.com pill, '€3.99 a month · no app to download'.
Per scene: `cap:0` hides the typewriter caption, `capY`, `leak:1` light leak, `cut:0` no zoom-blur cut.
Demo: `examples/demo_reel/` ('You’ll remember it tomorrow. Sure.').

## Posts + Stories (`posts/`)
`python3 posts/render_pro.py deck.json outdir --sheet`; deck = {"slides":[{"type":..., "size":"tall"|"feed", fields...}]}.
Templates (English versions of the owner's 10 reference designs + new ones): search, warn, review, day, cmp, chat, note, peaks, brand, venn, lock, receipt (2026-12-13: thermal receipt for a habit: `k`,`h1`,`shop`,`date`,`rows` [[label,value]],`fixk`,`m1`,`m2`,`tk`,`tv`,`stamp`).
Library sheets: `examples/library/sheet_tall.jpg`, `sheet_feed.jpg`. Add a NEW template to posts.html every run that makes posts/Stories.
Shared tokens in `brand.css` (ink #13222b, violet #5b3df5, deep purple, WhatsApp green, CTA green #0f3b32, cream, yellow #ffd43b; Inter Display 800 at -0.045em, Anton, Playfair italic, Caveat, JetBrains Mono).

## v2 (2026-12-13, owner: "the reel is bad, they have to be better"): filmed-look hook shots + realistic phone
- New scene kind `film`: a photoreal shot under the timestamp chip. Either a still (`"src":"film/street.jpg"`, moved by the engine: `zoomK` [from,to], `pan` [x0,y0,x1,y1] in px, `sweep` = colour of a light sweep, `tint`) or a real clip as a frame sequence (`"frames":{"dir":"film/bed","n":96,"fps":30,"speed":0.98}`). Also takes `k`, `time`, `tag`, `tagAt`, `capY`. Keep the face around y 500-1000 and the caption below it.
- Phone: titanium frame with depth, dynamic island, status bar; macro close-ups with `zoom` [from,to], `roll` [from,to], `dx`, `dy`; the Memopai notification slides across INSIDE the tilted phone (`notifY` in phone px). Used for 'YOU TEXT.' / 'IT REMINDS YOU.'.
- Where the shots come from: Higgsfield `generate_image` (model auto, 9:16, 1 credit each; prompt = "Cinematic 35mm film still, vertical ... face in the vertical centre, top quarter and bottom third dark/empty ... no text"). Original generic people only, no real likenesses, no readable text or logos. The cloud shell cannot download Higgsfield result URLs (host not allowed), so fetch them through the Higgsfield sandbox: `sandbox_exec` with `curl` there, `convert ... -resize 1080x1920^ -gravity center -extent 1080x1920 -quality 88 s1.jpg`, then pass `image_paths:["r/s1.jpg", ...]` (<= 512 KiB per call): the files land byte-identical in this session's `tool-results/mcp-HIGSFIELD-blob-*.jpg`; copy them into `<proj>/film/`. NEVER print base64 to stdout (it gets truncated and floods the context).
- A real clip (image-to-video, `minimax_hailuo` variant `minimax-2.3-fast`, 6 s, 4 credits) comes back the same way as sprite sheets: in the sandbox `ffmpeg -ss <from> -t 3.34 -i clip.mp4 -vf "fps=12,scale=648:1152:flags=lanczos,tile=5x2" -q:v 4 sp_%d.jpg`, fetch each sheet with image_paths, slice 10 frames per sheet here, then `ffmpeg -framerate 12 -i raw/%03d.png -vf "scale=1080:1920:flags=lanczos,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,unsharp=5:5:0.6" -q:v 3 film/<name>/%04d.jpg`.
- CREDITS ARE THE OWNER'S MONEY: only spend what the budget line at the top of `daily/learnings.md` section 0 allows. With no budget line, use no Higgsfield credits and build the hook from motion design.
- Demo: `examples/demo_reel_v2/` (stills in film/, the bed clip frames are not stored).
