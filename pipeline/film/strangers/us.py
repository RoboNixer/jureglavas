exec(open('photo.py').read().split("if __name__")[0])
U=[np.zeros((H,W),'f4')]
def tone(a,m,c,sx,sy,k=.30,seed=1,rimk=.9):   # backlit cloth: nearly black, a little of its own colour, soft folds, dark seam where parts overlap
    c=hx(c);k*=.40;f=.55+.9*noise(W,H,60,170,seed,4);g=np.clip(1.25-np.abs(yy-900)/900,.6,1.2);col=(c**1.3*k)[None,None]*(f*g)[...,None]+np.array([.018,.022,.034])
    a=mix(a,a*.45,np.clip(cv2.GaussianBlur(m,(0,0),6)-.1,0,1)*U[0]);a=mix(a,col.astype('f4'),m);U[0]=np.maximum(U[0],m);return a
def fuzz(m,seed,s=5,k=9):   # woolly edge
    n1,n2=(noise(W,H,s,s,seed,2)-.5)*k,(noise(W,H,s,s,seed+1,2)-.5)*k;return cv2.remap(m,xx+n1.astype('f4'),yy+n2.astype('f4'),1)
def us():
    hz=800;sx,sy=612,735
    a=np.repeat(grad([(0,'#1f6fb4'),(.20,'#4fa3d8'),(.38,'#a4d3e2'),(.48,'#ffe0a4'),(.54,'#ffeec0'),(1,'#fff3d2')])[:,None],W,1)
    c=np.clip((noise(W,H,520,90,33,6)-.50)*3.2,0,1)*np.clip((hz-20-yy)/260,0,1);d=np.hypot(xx-sx,yy-sy);wm=np.exp(-d/420)[...,None];a=mix(a,(hx('#ffffff')*(1-wm)+hx('#fff0c4')*wm).astype('f4'),c*.85);c2=np.clip((noise(W,H,430,60,41,6)-.60)*4,0,1)*np.clip((hz-30-yy)/260,0,1);a=mix(a,np.broadcast_to(hx('#8fb2c9'),a.shape),c2*.45)
    a=a+np.exp(-d/170)[...,None]*hx('#ffdf90')*.40;a=mix(a,np.broadcast_to(hx('#fffdf0'),a.shape),np.clip((74-d)/6,0,1))
    r=np.arange(H-hz)[:,None]/(H-hz);sea=np.repeat(grad([(0,'#9fd0d6'),(.10,'#3f9fb4'),(.45,'#1f7f98'),(1,'#1a6a80')],H-hz)[:,None],W,1);w=noise(W,H-hz,220,13,5,6);sea=sea*(.72+.6*w[...,None]);gl=np.exp(-((xx[hz:]-sx)/(110+520*r))**2)*np.clip((w-.47+.06*(1-r))*8,0,1);sea=mix(sea,np.broadcast_to(hx('#fffbe2'),sea.shape),np.clip(gl,0,1)*.95);rr=np.random.default_rng(6);sp=(rr.random((H-hz,W))>.9975).astype('f4');sp=cv2.GaussianBlur(sp,(0,0),1.6)*9*np.exp(-((xx[hz:]-sx)/(200+500*r))**2);sea=sea+np.clip(sp,0,1)[...,None]*.9;a[hz:]=sea
    # one breaking wave, wet sand
    f=1040+9*np.sin(xx[0]/210)+5*np.sin(xx[0]/57);wv=np.clip(1-np.abs(yy-f[None]-10)/16,0,1)*np.clip(noise(W,H,90,14,71,5)*2.6-.55,0,1);a=mix(a,np.broadcast_to(hx('#fffdf2'),a.shape),wv)
    fy=1150+20*np.sin(xx[0]/170+2)+8*np.sin(xx[0]/49);m=np.clip((yy-fy[None])/6,0,1);sand=np.repeat(grad([(0,'#b79a72'),(.25,'#c9a877'),(1,'#8f6f4c')],H-1100)[:,None],W,1);s2=np.zeros_like(a);s2[1100:]=sand;s2=s2*(.80+.36*noise(W,H,34,10,31,5))[...,None]+(np.exp(-((xx-sx)/240)**2)*np.clip(1-(yy-1130)/260,0,1))[...,None]*hx('#ffe6a8')*.55;a=mix(a,s2.astype('f4'),m);fo=np.exp(-((yy-fy[None]-3)/10)**2)*(.45+.55*noise(W,H,36,9,2));a=mix(a,np.broadcast_to(hx('#fffdf4'),a.shape),np.clip(fo*1.1,0,1))
    a=cv2.GaussianBlur(a.astype('f4'),(0,0),1.6);SC,Y0=425,1400
    def new():return Cv(600,Y0,SC)
    X,M=.245,-.235;T=lambda a,q,c,**k:tone(a,q if isinstance(q,np.ndarray) else q.out(),c,sx,sy,**k)
    q=new();[q.limb([(x,.02),(x+dx,-.30)],[.09,.13]) for x,dx in((X-.08,-.0),(X+.10,.05),(M-.07,-.05),(M+.07,.0))];a=mix(a,a*np.array([.42,.40,.50],'f4'),cv2.GaussianBlur(q.out(),(0,0),11)*.85)
    # legs, boots
    q=new();q.limb([(X-.075,.62),(X-.09,.34),(X-.10,.05)],[.075,.060,.046]);q.limb([(X+.085,.62),(X+.10,.34),(X+.115,.05)],[.075,.060,.046]);a=T(a,q,'#3a5a90',seed=2);q=new();[q.limb([(x,.25),(x,.03),(x+s*.05,.01)],[.060,.054,.036]) for x,s in((X-.10,-1),(X+.115,1))];a=T(a,q,'#e0a020',seed=3)
    q=new();q.limb([(M-.065,.50),(M-.075,.28),(M-.075,.04)],[.060,.048,.036]);q.limb([(M+.065,.50),(M+.07,.28),(M+.085,.04)],[.060,.048,.036]);q.limb([(M-.075,.03),(M-.115,.012)],[.038,.028]);q.limb([(M+.085,.03),(M+.125,.012)],[.038,.028]);a=T(a,q,'#4a3a50',seed=4)
    # my parka (long, mustard), hood down, hair blowing to the right
    q=new();q.poly((X-.185,1.345),(X-.09,1.44),(X+.09,1.44),(X+.185,1.345),(X+.175,1.05),(X+.225,.56),(X+.10,.53),(X-.05,.545),(X-.205,.535),(X-.17,1.05));a=T(a,q.out(7),'#ffb01e',k=.36,seed=5);q=new();q.limb([(X-.13,1.38),(X-.02,1.30),(X+.10,1.33),(X+.13,1.40)],[.050,.075,.070,.045]);a=T(a,q,'#ffb01e',k=.42,seed=6,rimk=.5)
    q=new();q.limb([(X-.01,1.60),(X,1.45),(X+.02,1.33)],[.085,.090,.04])
    for k in range(9):z=1.60-.028*k;q.limb([(X+.04,z),(X+.13,z-.03+.012*(k%3)),(X+.22+.02*(k%4),z-.02+.03*((k*2)%3)),(X+.30+.035*((k*3)%4),z+.03*((k*5)%4)-.03)],[.035,.022,.012,.003])
    a=T(a,q,'#a0582a',k=.40,seed=8,rimk=1.0)
    q=new();q.el(X,1.655,.098,.105);q.poly((X-.098,1.585),(X+.098,1.585),(X+.10,1.67),(X-.10,1.67));a=T(a,fuzz(q.out(),51,7,5),'#18b0a4',k=.42,seed=9);q=new();q.limb([(X-.090,1.585),(X,1.575),(X+.090,1.585)],[.026,.028,.026]);a=T(a,fuzz(q.out(),53,7,5),'#18b0a4',k=.34,seed=10,rimk=.6);q=new();q.el(X,1.785,.052,.050);a=T(a,fuzz(q.out(1),55,6,11),'#fff0d0',k=.62,seed=11,rimk=1)
    # Mum: red coat, grey bob, cream hat, scarf in the wind
    q=new();q.poly((M-.165,1.17),(M-.08,1.255),(M+.08,1.255),(M+.165,1.17),(M+.150,.92),(M+.215,.47),(M+.09,.44),(M-.04,.455),(M-.205,.445),(M-.150,.92));a=T(a,q.out(7),'#ff2a35',k=.38,seed=12)
    q=new();q.limb([(M-.055,1.40),(M-.090,1.33),(M-.080,1.275)],[.062,.056,.036]);q.limb([(M+.055,1.40),(M+.098,1.33),(M+.112,1.285)],[.062,.056,.030]);q.limb([(M,1.42),(M,1.29)],[.085,.085]);a=T(a,fuzz(q.out(),57,9,8),'#dcd6d0',k=.46,seed=13)
    q=new();q.limb([(M-.08,1.265),(M,1.245),(M+.09,1.265)],[.050,.055,.050]);q.limb([(M+.02,1.25),(M+.11,1.17),(M+.17,1.06),(M+.26,1.02)],[.045,.045,.045,.040]);a=T(a,fuzz(q.out(),59,8,5),'#ffd45e',k=.40,seed=14)
    q=new();q.el(M,1.475,.094,.098);q.poly((M-.094,1.41),(M+.094,1.41),(M+.095,1.49),(M-.095,1.49));a=T(a,fuzz(q.out(),61,7,5),'#fff4e4',k=.52,seed=15);q=new();q.limb([(M-.086,1.41),(M,1.40),(M+.086,1.41)],[.025,.027,.025]);a=T(a,fuzz(q.out(),63,7,5),'#ff9ab0',k=.44,seed=16,rimk=.6);q=new();q.el(M,1.598,.050,.048);a=T(a,fuzz(q.out(1),65,6,11),'#ff9ab0',k=.66,seed=17)
    # arms round each other + ice creams held up
    q=new();q.limb([(X-.155,1.325),(X-.29,1.245),(M+.04,1.165),(M-.115,1.11)],[.056,.052,.046,.040]);a=T(a,q,'#ffb01e',k=.40,seed=18);q=new();q.limb([(M-.13,1.105),(M-.155,1.09)],[.034,.026]);a=T(a,q,'#e7b08c',k=.42,seed=19)
    q=new();q.limb([(X+.155,1.32),(X+.275,1.17),(X+.335,1.37)],[.054,.046,.036]);a=T(a,q,'#ffb01e',k=.38,seed=22);q=new();q.limb([(M-.140,1.14),(M-.265,1.01),(M-.325,1.19)],[.050,.043,.033]);a=T(a,q,'#ff2a35',k=.38,seed=23)
    for x,z in((X+.345,1.415),(M-.335,1.235)):
        q=new();q.poly((x-.030,z+.095),(x+.030,z+.095),(x+.005,z-.03),(x-.005,z-.03));a=T(a,q.out(1),'#e0a050',k=.55,seed=24);q=new();q.el(x-.002,z+.002,.031,.032);a=T(a,q,'#e7b08c',k=.42,seed=25);q=new();q.el(x,z+.115,.040,.034);q.el(x+.004,z+.155,.029,.027);q.el(x+.009,z+.185,.014,.018);a=T(a,q.out(1.5),'#ffffff',k=.80,seed=26)
    m=U[0];e=cv2.GaussianBlur(m,(0,0),3.2);rim=np.clip((1-e)*2.2,0,1)**1.3*m*np.clip(1.5-d/640,.12,1);a=mix(a,np.broadcast_to(hx('#ffdf9a'),a.shape),rim*.85)
    a=a+np.exp(-d/360)[...,None]*hx('#ffdf9c')*.20;return a
u=fin(us(),.012);a=np.asarray(u,'f4')/255;a=np.clip((a-.5)*1.10+.49,0,1);u=Image.fromarray((a*255).astype('u1'));u.save('us.jpg',quality=95)
