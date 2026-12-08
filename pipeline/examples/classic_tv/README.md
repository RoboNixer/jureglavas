2026-12-08 18:00 FUN FACT 2 'Mum! Our car's stuck up on the lift... with all of Gran's presents!' — look3 garage + NEW 1970s TV-LISTINGS / TV-WALL look.
Fact: It's a Wonderful Life (1946) lost money in cinemas; in 1974 its copyright was not renewed (clerical error), TV stations aired it without paying every Christmas -> classic (rights reasserted 1993). LOC Copyright blog, Mintz, Mental Floss, Slate.
Kit added to look3.js (end of file):
- garage3(t,{lift:0..1,car:(x,y)=>..,dusk}) workshop with snowy roll-up door, pegboard tools, calendar DEC 24, radio, tyre stack, swinging lamps, 2-post lift (car wheels y = 1520 - lift*430). GAR3 coords, psnowBox().
- loadedCar3(x,y,s,{t,col,tag,wob}) pcar + roof rack of presents + wobbling mini tree + red hanging tag.
- retroTV3(x,y,s,{t,fn,on,legs,col}) 1970s wood TV; bwFilm3(t,w,h) ORIGINAL b/w snowy small-town film frame (never a real film's scene).
- office74(t,{ring,chair}) 1974 office (ringing rotary phone, empty spinning chair, blinds, clock, 1974 calendar); renewForm3(x,y,s,{stamp,title,rot}).
- tvGuide3(x,y,s,{fill,title,sub}) TV-listings page, same title stamps into each channel; tvWall3(t,{fn,crowd}) neon TV & RADIO shop window, 9 TVs.
Tips: garage wide = cam(540,1130,1.0); cover shot 1100 = cam(540,750,1.0) so the car sits under the cover lines.
