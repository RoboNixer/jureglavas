import cv2,glob,numpy as np
CUT=[0,2.80,5.62,8.30,10.85,13.45,16.25,18.15,19.75,22.45,24.35,27.35,28.50,30.15,31.75]
f=sorted(glob.glob('fr/*.jpg'));I=[(int(p[3:7]),cv2.resize(cv2.cvtColor(cv2.imread(p),6),(162,288)).astype('f4')) for p in f]
for a,b,c in zip(I,I[1:],I[2:]):
    s=lambda k:max(i for i,q in enumerate(CUT) if k/24>=q-1e-6)
    if s(a[0])==s(b[0])==s(c[0]):
        e=np.minimum(abs(b[1]-a[1]),abs(b[1]-c[1]))*((b[1]-a[1])*(b[1]-c[1])>0);e=cv2.blur(e,(7,7));m=e.max()
        if m>16:y,x=np.unravel_index(e.argmax(),e.shape);print(s(b[0]),b[0],round(float(m)),(x,y))
