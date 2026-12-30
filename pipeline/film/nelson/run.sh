#!/bin/bash
# render with a watchdog: no new frame for 150 s = kill and go on where it stopped
cd "$(dirname "$0")"
while true; do
  python3 film.py render "$@" >> r.log 2>&1 & P=$!
  while kill -0 $P 2>/dev/null; do sleep 15
    L=$(stat -c %Y fr/* 2>/dev/null | sort -n | tail -1); N=$(date +%s); S=$(ps -o etimes= -p $P 2>/dev/null | tr -d ' ')
    if [ -n "$S" ] && [ "$S" -gt 200 ] && [ $((N-${L:-0})) -gt 150 ]; then echo "HANG, restart" >> r.log; kill -9 $P; fi
  done
  wait $P && break
done
echo RENDER_DONE >> r.log
