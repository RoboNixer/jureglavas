cd ~/vid/books; rm -f done.txt
for M in "" sub all; do
while true; do
 SET=set19_r.py python3 film_r.py render $M > r.log 2>&1 & P=$!
 while kill -0 $P 2>/dev/null; do sleep 20; N=$(find fr -name '*.jpg' -mmin -4 | wc -l); [ $N -eq 0 ] && [ $(($(date +%s)-$(stat -c %Y r.log))) -gt 180 ] && kill -9 $P; done
 grep -q RENDERDONE r.log && break
done
echo "pass $M done $(date)" >> done.txt
done
