cd ~/vid/tent; rm -f done.txt
while true; do
 SET=set_r.py python3 -W ignore film_r.py render > r.log 2>&1 & P=$!
 while kill -0 $P 2>/dev/null; do sleep 15; N=$(find fr -name '*.jpg' -mmin -3 | wc -l); [ $N -eq 0 ] && [ $(($(date +%s)-$(stat -c %Y r.log))) -gt 200 ] && kill -9 $P; done
 grep -q RENDERDONE r.log && break
done
echo done > done.txt
