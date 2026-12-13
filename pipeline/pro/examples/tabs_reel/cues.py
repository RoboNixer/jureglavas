beat(0,DUR,turn=T('s1'),seed=2213,key=54)
# tab pops in the hook: rising plucks + a soft click
for i,dt in enumerate([2.1,3.4,3.7,4.0,4.3]):
    add(sfx,pluck(62+i*2,.22,.22),T('h1')-.2+dt,.5);add(sfx,clack(),T('h1')-.2+dt,.25)
add(sfx,whoosh(.45),T('h2')-.2,.3)
for dt in [.3,1.6,2.6]: add(sfx,clack(),T('h2')-.15+dt,.3)
add(sfx,whoosh(.5),T('s1')-.2,.3)
for dt in [1.2,1.8,2.4,3.0,3.6]: add(sfx,whoosh(.18,.4),T('s1')-.15+dt,.18)
chime(T('s1')-.15+4.05)
# tabs close: click + falling plucks
for i,dt in enumerate([.4,1.0,1.6,2.2,2.8]):
    add(sfx,clack(),T('s2')-.15+dt,.5);add(sfx,pluck(70-i*2,.2,.2),T('s2')-.15+dt,.4)
ding(T('s2')-.15+3.3)
buzz(T('s3')+.35,.4);chime(T('s3')+.45)
chime(T('cta'))
