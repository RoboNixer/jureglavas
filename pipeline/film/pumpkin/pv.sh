cd ~/vid/pumpkin; rm -rf p_* c_* pv; mkdir pv; python3 film.py test $1 ${2:-.5} 2>&1 | grep -E "^T |Error|line [0-9]+,"
for f in p_*.jpg; do t=${f#p_}; t=${t%.jpg}; cp $f pv/$(python3 -c "print('%04d'%int(float('$t')*24+1e-6))").jpg; done; FD=pv python3 comp.py $1 2>&1 | tail -3; python3 sheet.py ${3:-4} c_*.jpg
