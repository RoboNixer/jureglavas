import sys;sys.argv=['x']
exec(open('film.py').read())
from PIL import Image
def big(p):
    shoot(p,1080,1350,16);a=np.asarray(Image.open(p),'f4')/255*1.10*np.array([.985,1,1.045]);a=np.clip(a,0,1)**1.36;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.14,0,1)*255).astype('u1')).save(p,quality=94)
cam.sensor_fit='VERTICAL'
poly_reset();use('A');mob(1);show_('frame','plight','label','rope','cot','mobile');walls('sq',0,0);day(1,(0,0,1.30),(.42,1,-.40));piclight(1);look((-.02,-2.0,1.12),(-.02,0,1.02),38,fs=9);big('g1.jpg')
show_('frame','plight','old','rope','cot','mobile');walls('old',1,1);look((-.02,-2.0,1.12),(-.02,0,1.02),38,fs=9);big('g3.jpg')
