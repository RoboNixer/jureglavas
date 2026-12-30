# pv.sh t1,t2,... scale cols : stills through comp.py -> sheet.jpg
cd ~/vid/champ; rm -rf p_* c_* pv; mkdir pv; python3 film.py test $1 $2 2>&1 | grep -E "^T |Error|line [0-9]"
for f in p_*.jpg; do t=${f#p_}; t=${t%.jpg}; cp $f pv/$(python3 -c "print('%04d'%int(float('$t')*24))").jpg; done; FD=pv python3 comp.py $1; python3 sheet.py $3 c_*.jpg
