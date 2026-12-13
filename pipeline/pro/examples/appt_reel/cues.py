beat(0,DUR,turn=T('s1'),seed=1813,key=52)

add(sfx,whoosh(.3),0.1,.35);add(sfx,knock(),0.62,.7)
# live counter tick every 2 s while the counter is on screen
for k in range(1,16):
    t=k*2.0
    if (T('h2')-.15<=t<T('h3')-.15) or (T('s3')-.15<=t<T('cta')-.3): add(sfx,clack(),t,.5)
add(sfx,whoosh(.45),T('h2')-.2,.3);add(sfx,whoosh(.4),T('h2')+2.3,.25)
add(sfx,impact(.5),T('h3')-.1,.4)
add(sfx,whoosh(.5),T('s1')-.25,.3)
chime(T('s1')+6.0)
buzz(T('s2')+.6,.4);chime(T('s2')+.65)
add(sfx,knock(),T('s3')+.35,.7);ding(T('s3')+.4)
chime(T('cta'))
