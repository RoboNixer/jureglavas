import sys,os
os.environ['FD']='an';sys.argv=['c'];src=open('comp.py').read();exec(src[:src.index("FR=sorted(glob")])
SH=Image.new('RGB',(1728,1200))
ts=[0,1.25,2.5,4.75,6.5,7.5,8.25,9,9.5,10,12.25,14.75,16.25,18.5,21.5,23.75,25.5,26.75,28.25,30.5,32.25,33.25,34.5,38]
for i,t in enumerate(ts):SH.paste(frame(int(t*24+1e-6)).resize((216,384)),(i%8*216,i//8*400))
SH.save('gate.jpg',quality=90)
