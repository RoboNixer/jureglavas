# wheat_3d: kit v49 (2026-12-12 22:00 REMINDER FOR TOMORROW) 'Last Christmas, Gran's wheat was knee-high. And yours was a bowl of mud.'
Build: copy every *.js from `pipeline/examples/snow_3d/` except scenes3d.js, then `wheat3d.js` + `scenes3d.js` + build3d.sh here, plus three.min.js (`npm pack three@0.149.0`) and `pipeline/assets/*.png`. Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~5 min for 31.6 s.

`wheat3d.js` (new, reusable):
- `mkWheat(par,x,y,z,{ribbon,candle,col,band,s})` Croatian Christmas-wheat bowl (sown on St Lucy's Day, 13 Dec): glazed bowl with coloured band, soil, 110 blades, optional red-white-blue ribbon + candle.
  `wheatGrow(W,g,t,{droop,ribbon,candle,wind})`: g 0..1 = bare mud -> knee-high (staggered blades, sway) = any "it grew while you weren't looking" time-lapse; `droop` 0..1 = the ONE sad sprout flopping over.
- `SEEDBAG` paper sack 'WHEAT' + `seedFall(from,to,p,t)` grains pouring from a hand into a bowl (36 instanced grains).
- `XTREE2` smaller blinking Christmas tree in the HOME living corner (`xtree2(t)`), `XRUN` red table runner + 2 candlesticks for a Christmas Eve table.
scenes3d.js: cast GRAN52 (grey bun, glasses, lilac), MUM52 (= YOU: black pony, red Christmas jumper with snowflakes), KID52 (curly, green jumper) standing on `KSTOOL` between Gran and Mum so his face shows between two table props; `room(t,mood,{eve:1})` dims the HOME set for an evening table; `calPage()` 2D tear-off calendar page; `chatPhone()` bigger-text WhatsApp chat (36 px bubbles); `tag2()` projected name tags ('Gran 🌾' / 'You 🟫').
Framing: table group shot = cam (HO+2.95,2.05,3.0) looking at (HO+2.85,1.38,-1.0), fov 46: all three faces above the bowls, nothing in red.
