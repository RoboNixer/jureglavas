cd /root/vid/bins
while true; do
 python3 film.py render > r.log 2>&1 & P=$!
 while kill -0 $P 2>/dev/null; do sleep 20; N=$(find fr -name '*.jpg' -mmin -3 | wc -l); [ $N -eq 0 ] && [ $(($(date +%s)-$(stat -c %Y r.log))) -gt 180 ] && kill -9 $P; done
 grep -q RENDERDONE r.log && break
done
echo ALLDONE > done.txt
