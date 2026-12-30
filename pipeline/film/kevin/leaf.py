exec(open('texlib.py').read())
def leaf(fn,bites):
    w,h=900,1100;Y,X=np.mgrid[0:h,0:w].astype('f4');u=(h-Y)/h;x=(X-w/2)/(w/2);r=np.random.default_rng(3)
    prof=np.interp(u,[0,.05,.2,.45,.7,.9,1],[.10,.16,.52,.80,.86,.62,.0]);an=np.arctan2(x,u-.5);edge=prof*(1+.045*np.sin(an*17)+.035*np.sin(an*29+1))-.02
    a=(abs(x)<edge).astype('f4');g=noise(h,w,60)*.5+noise(h,w,14)*.3+noise(h,w,5)*.2
    k=np.clip(abs(x)/np.maximum(edge,.05),0,1);base=np.array(C('#c9e67a'))[None,None]*(1-k[...,None]**.8)+np.array(C('#3f9a22'))[None,None]*k[...,None]**.8
    vein=np.exp(-(x/(.035+.05*(1-u)))**2)
    for s in np.linspace(.06,.85,9):
        for q in(-1,1):d=u-(s+abs(x)*.62);vein=np.maximum(vein,.75*np.exp(-(d/.010)**2)*(q*x>0)*(1-k*.7))
    c=base*(.82+.36*g[...,None]);c=c*(1-vein[...,None])+np.array(C('#eef7c2'))*vein[...,None];al=Image.fromarray((a*255).astype('u1'));d=ImageDraw.Draw(al)
    for (cx,cy,R) in bites:
        for q in range(9):t=q/9*6.28;d.ellipse((cx+R*.55*math.cos(t)-R*.55,cy+R*.55*math.sin(t)-R*.55,cx+R*.55*math.cos(t)+R*.55,cy+R*.55*math.sin(t)+R*.55),fill=0)
    im=Image.fromarray(np.clip(c,0,255).astype('u1'));im.putalpha(al.filter(ImageFilter.GaussianBlur(1.2)));im.save(fn)
leaf('leaf.png',[]);leaf('leafb.png',[(840,420,120),(790,640,85),(60,330,110),(300,20,110),(130,560,60)])
