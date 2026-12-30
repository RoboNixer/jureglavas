import soundfile as sf,numpy as np
x,sr=sf.read('talk.wav');n=int(.01*sr);e=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x),n))/n);q=e<.012;i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]:j+=1
    if q[i] and j-i>=7:print(f'{i/100:.2f}-{j/100:.2f}',end='  ')
    i=j
