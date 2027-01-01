cd ~/vid/parcel; python3 mkset.py; rm -rf p_[0-9]* c_[0-9]* pv; mkdir pv; python3 film.py test $1 ${2:-.5} 2>&1 | grep -E "Error|line [0-9]+,"
for f in p_[0-9]*.jpg; do t=${f#p_}; t=${t%.jpg}; cp $f pv/$(python3 -c "print('%04d'%int(float('$t')*24+1e-6))").jpg; done; FD=pv python3 comp.py $1 2>&1 | tail -3; python3 sheet.py ${3:-4} c_[0-9]*.jpg; date
