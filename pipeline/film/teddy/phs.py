# the five photos on the string (and mum's phone screen): square pictures of the film's own sets, every one with the three ice creams in it
exec(open('film.py').read().split("FAST=[")[0])
import cv2
def sq(n,w=600,h=600):
    shoot('_ph.jpg',w,h,12);a=cv2.imread('_ph.jpg').astype('f4');l=a.mean(2,keepdims=True);a=np.clip((l+(a*np.array([.95,1,1.04],'f4')-l)*1.3)*1.35,0,255);cv2.imwrite(n,(255*(a/255)**1.12).astype('u1'))
def L45(l):cam.sensor_height=36;look(*l)
pose(1.0);CNA.P.location=(.22,-.14,.80);tree(CNA.P,True);CNA.set();gerald((-.14,-.06,.80),ac=('hat','scarf'),head=(.10,0,-.10),**HOLD);puttower(2.2,14);L45(((.05,-1.25,.93),(.05,0,1.09),44,1.25,11));sq('ph0.png')
pose(1.9);CNA.P.location=(.30,-.10,.80);tree(CNA.P,True);L45(((-.0,-1.40,.90),(.0,0,1.12),44,1.25,11));sq('cam_.png',720,400)
cv2.imwrite('cam.png',cv2.resize(cv2.rotate(cv2.imread('cam_.png'),cv2.ROTATE_90_CLOCKWISE),(720,1540)))
pose(11.9);tree(BELT,True);[tree(h,False) for h in(HB1,HB2)];c_=Cones(B,(.06,.46,.52),1.45);c_.P.rotation_euler=(0,0,pi);c_.set();L45(((30.36,1.25,1.10),(30.44,.2,.98),40,None,8));sq('ph1.png');tree(c_.P,False)
pose(13.2);CNC.P.location=(0,-.06,.345);tree(HCC,False);L45(((60.24,-1.55,1.0),(60.20,.0,.66),42,None,9));sq('ph2.png')
pose(14.2);L45(((90.02,-1.75,.93),(90.06,0,.93),42,None,9));sq('ph3.png')
pose(24.5);L45(((.0,-1.9,1.25),(.0,.3,1.20),38,2.0,8));sq('ph4.png')
