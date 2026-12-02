# quiz_show (2026-12-02 18:00 FUN FACT 2)
TV QUIZ-SHOW look: look3 cast inside a game-show studio. Kit in look3.js:
- `quizShow3(t,{lights,beams,glowL,glowR,mood:'win'|'lose'})` studio (bulb arch, beams, LED towers, glossy floor hz 1360)
- `quizCrowd3(t,{cheer})` audience heads in the foreground (y>1700)
- `scoreBoard3(x,y,s,{l,r,a,b,rows:[[label,'L'|'R',p]],flash,t})` scoreboard + round pills (keep row labels short: <= 10 chars)
- `podium3(x,y,s,{name,col,lit,buzz})` podium with buzzer; draw characters (feet y 1740, s 1.0) BEFORE podiums (y 1360)
- `diary3(x,y,s,{open,lines})` pocket diary (use in holdR, s .85), `missedCalls3(x,y,s,{n,name,p})` lock screen with missed calls
Scene helper `stage(t,o)` in scenes.js draws studio + scoreboard + both contestants + podiums + crowd (o.sbY:-3000 hides the board for a clean cover).
Contest format = a scoreboard the viewer wants to see settled; payoff reuses frame-1 framing with the score closer.
