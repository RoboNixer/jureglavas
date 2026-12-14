beat(0,DUR,turn=T('s1'),seed=2214,key=50)
A=T('h1')-.2
add(sfx,impact(.3),A+3.0,.15)
B=T('h2')-.15
add(sfx,whoosh(.4),B+1.9,.2)
add(sfx,whoosh(.5),T('s1')-.25,.3)
add(sfx,whoosh(.5),T('s1')+2.2,.3)
D=T('s2')-.1; chime(D+2.0)
buzz(T('s3')+.35,.4); chime(T('s3')+.4)
add(sfx,whoosh(.55),T('s4')-.2,.3); sparkle(T('s4')+1.2); buzz(T('s4')+2.25,.35)
add(sfx,whoosh(.6),T('cta')-.4,.3); chime(T('cta'))
