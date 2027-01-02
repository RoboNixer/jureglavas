TX="Tomorrow at 9, remind me: book the time off!"
KT=list(range(0,len(TX)+1,4))+([len(TX)] if len(TX)%4 else [])
KEYS=['k%d'%k for k in KT]+['c1','c2']
