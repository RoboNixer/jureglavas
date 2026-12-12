beat(0,DUR,turn=T('s1'),seed=1212,key=55)
add(sfx,whoosh(.3),.55,.25)
add(sfx,whoosh(.35),T('h2')-.2,.3)
add(sfx,whoosh(.35),T('s1')-.2,.3)
add(sfx,whoosh(.35),T('p1')-.2,.3)
buzz(T('p1')+3.0,.5);chime(T('p1')+3.15)
add(sfx,whoosh(.35),T('p2')-.2,.3)
chime(T('cta'))
def thwump(g=.9):
    k=int(.22*SR);return lp(noise(.22),650)*env(k,.002,.09)*g
add(sfx,thwump(),1.1,.5)
add(sfx,thwump(.7),T('p2')+.85,.45)
