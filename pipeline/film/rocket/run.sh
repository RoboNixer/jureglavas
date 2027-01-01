cd ~/vid/rocket; rm -f done.txt; cp set.py set_r.py; cp film.py film_r.py; export SET=set_r.py
for M in "" all; do
while true; do
 python3 film_r.py render $M > r.log 2>&1 & P=$!
 while kill -0 $P 2>/dev/null; do sleep 20; N=$(find fr -name '*.jpg' -mmin -3 | wc -l); [ $N -eq 0 ] && [ $(($(date +%s)-$(stat -c %Y r.log))) -gt 240 ] && kill -9 $P; done
 grep -q RENDERDONE r.log && break
done
echo "pass $M done $(date)" >> done.txt
done
