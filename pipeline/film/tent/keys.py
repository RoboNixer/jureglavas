TX="Friday at 17:00, remind me: bring the TENT!"
KT=list(range(0,len(TX)+1,3))+([len(TX)] if len(TX)%3 else [])
KEYS=['k%d'%k for k in KT]+['c1','c3','c2','l0','l1']
