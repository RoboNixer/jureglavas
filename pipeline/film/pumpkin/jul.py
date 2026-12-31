import sys;sys.argv=['x']
exec(open('film.py').read().replace("5.0,'jul'","5.0,'jul'"))
pose(5.0);look((.004,-.112,.036),(.000,0,.0135),50,fs=9);cam.lens*=1.2;shoot('jul.jpg',864,915,12)
from PIL import Image;Image.open('jul.jpg').save('jul.png')
