#!/bin/bash
# EP24 (Day 9, senbei & mirin) avec le moteur habituel, sans Claude.
set -e
E=/home/claude
cd $E/video && python3 story2.py 24ui > /dev/null
DUR=$(python3 -c "import json;print(json.load(open('ep24ui_times.json'))['DUR'])"); N=$(python3 -c "print(int(round($DUR*30)))")
(cd $E/three && python3 -m http.server 8765 > /tmp/h.log 2>&1 &) ; sleep 2
echo "== décor 3D (stand de senbei) + interface"
BGQ="&stall=%E3%81%9B%E3%82%93%E3%81%B9%E3%81%84&food=senbei.png" python3 $E/three/bgshots2.py /tmp/bg24 > /tmp/bg.log 2>&1 & BG=$!
python3 $E/video/ui_render.py ep24ui.html $DUR /tmp/ui24 > /tmp/ui.log 2>&1 & UI=$!
cd $E/rigx && python3 ep24_audio.py
wait $BG; echo "décor OK : $(ls /tmp/bg24 | wc -l)"; wait $UI; echo "interface OK : $(ls /tmp/ui24 | wc -l)"
mkdir -p /tmp/c24; Q=$(( (N + 3) / 4 ))
for k in 0 1 2 3; do a=$((k*Q)); b=$(( (k+1)*Q < N ? (k+1)*Q : N )); python3 ep24_comp.py $a $b > /tmp/c$k.log 2>&1 & done
wait || { tail -20 /tmp/c*.log; exit 1; }
echo "montage OK : $(ls /tmp/c24 | wc -l) / $N"
mkdir -p $E/../out
ffmpeg -loglevel error -y -framerate 30 -i /tmp/c24/f%04d.jpg -i $E/rigx/ep24_audio.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest $E/../out/EP24_studio.mp4
ls -la $E/../out/EP24_studio.mp4
