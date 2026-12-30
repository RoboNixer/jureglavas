import sys;sys.argv=['x']
exec(open('film.py').read().split("if __name__")[0])
import time;STOP=16*60+36
for a,b in((15.6,20.0),(22.75,27.4),(35.0,37.5),(20.0,22.75),(29.2,30.5),(39.4,40.2),(5.6,7.2),(4.2,5.08),(3.4,4.2),(7.2,10.6),(10.7,15.6),(37.4,43.1)):
    for i in range(int(a*24),int(b*24)+1):
        p=f'fr/{i:04d}.jpg'
        if not os.path.exists(p):
            if time.localtime().tm_hour*60+time.localtime().tm_min>=STOP:sys.exit()
            pose(i/24);shoot(p,864,1536,6);print('F',i,flush=True)
