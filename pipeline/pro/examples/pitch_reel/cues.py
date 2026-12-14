CAPFIX={'Memo Pie':'Memopai'}
beat(0,DUR,turn=T('s1'),seed=1420,key=47)
crickets(0,T('s1'))
A=T('h1')-.2
for o in (.9,1.9,2.9): add(sfx,clank(),A+o,.32); add(sfx,impact(.4),A+o+.02,.12)
add(sfx,impact(.5),A+3.4,.2)
B=T('h2')-.2
for i in range(3): buzz(B+.35+i*.62,.35)
add(sfx,whoosh(.5),T('s1')-.25,.3)
D=T('s2')-.1; chime(D+2.2)
buzz(T('s3')+.4,.4); chime(T('s3')+.45)
add(sfx,whoosh(.55),T('s4')-.2,.3); sparkle(T('s4')+1.3)
add(sfx,whoosh(.6),T('cta')-.4,.3); chime(T('cta'))
