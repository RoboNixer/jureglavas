import sys;sys.argv=['x'];exec(open('film.py').read())
os.makedirs('fr_s',exist_ok=True)
for i in range(0,int(END*FPS),6):pose(i/FPS);shoot(f'fr_s/{i:04d}.jpg',360,640,3)
