#!/bin/bash
# Fabrique un épisode du modèle « stand du shotengai » à partir de episodes/<id>.json, sans Claude.
set -e
EID=$1; E=/home/claude; EPF=$(cd -P "$E/.." && pwd)/episodes/$EID.json; export TPL_EP=$EPF
FOOD=$(python3 -c "import json;print(json.load(open('$EPF'))['food'])")
STALL=$(python3 -c "import json,urllib.parse,sys;sys.path.insert(0,'$E/rigx');import foods;print(urllib.parse.quote(foods.NAMES['$FOOD']))")
FS=$(python3 -c "import sys;sys.path.insert(0,'$E/rigx');import foods;print(','.join(map(str,foods.SIZE3D['$FOOD'])))")
echo "== voix"; python3 $E/gem/tpl_voices.py $EPF
echo "== carte + interface"; python3 $E/video/tpl_card.py $EPF; python3 $E/video/tpl_ui.py $EPF
DUR=$(python3 -c "import json;print(json.load(open('$E/video/${EID}ui_times.json'))['DUR'])"); N=$(python3 -c "print(int(round($DUR*30)))")
(cd $E/three && python3 -m http.server 8765 > /tmp/h.log 2>&1 &) ; sleep 2
echo "== décor 3D ($FOOD) + interface"
BGQ="&stall=$STALL&food=$FOOD.png&fs=$FS" python3 $E/three/bgshots2.py /tmp/bg_$EID > /tmp/bg.log 2>&1 & BG=$!
(cd $E/video && python3 ui_render.py ${EID}ui.html $DUR /tmp/ui_$EID > /tmp/ui.log 2>&1) & UI=$!
cd $E/rigx && python3 tpl_audio.py
wait $BG; echo "décor OK : $(ls /tmp/bg_$EID | wc -l)"; wait $UI; echo "interface OK : $(ls /tmp/ui_$EID | wc -l)"
mkdir -p /tmp/c_$EID; Q=$(( (N + 3) / 4 ))
for k in 0 1 2 3; do a=$((k*Q)); b=$(( (k+1)*Q < N ? (k+1)*Q : N )); python3 tpl_comp.py $a $b > /tmp/c$k.log 2>&1 & done
wait
echo "montage : $(ls /tmp/c_$EID | wc -l) / $N"; [ "$(ls /tmp/c_$EID | wc -l)" -ge "$N" ] || { tail -20 /tmp/c*.log; exit 1; }
mkdir -p $E/../out
ffmpeg -loglevel error -y -framerate 30 -i /tmp/c_$EID/f%04d.jpg -i $E/rigx/${EID}_audio.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest $E/../out/$EID.mp4
ls -la $E/../out/$EID.mp4
