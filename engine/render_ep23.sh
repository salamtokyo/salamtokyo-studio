#!/bin/bash
# Refait EP23 avec le moteur habituel (décor 3D + Yusuf/Amira + montage + son), sans Claude.
set -e
E=/home/claude
cd $E/video && python3 story2.py 23ui2 > /dev/null
(cd $E/three && python3 -m http.server 8765 > /tmp/h.log 2>&1 &) ; sleep 2
echo "== décor 3D + interface (en parallèle)"
python3 $E/three/bgshots2.py /tmp/bg23b > /tmp/bg.log 2>&1 & BG=$!
python3 $E/video/ui_render.py ep23ui2.html 64.24 /tmp/ui23b > /tmp/ui.log 2>&1 & UI=$!
cd $E/rigx && python3 ep23b_audio.py
wait $BG; echo "décor OK : $(ls /tmp/bg23b | wc -l) images"; tail -2 /tmp/bg.log
wait $UI; echo "interface OK : $(ls /tmp/ui23b | wc -l) images"
echo "== personnages + montage (4 morceaux en parallèle)"
mkdir -p /tmp/c23b
python3 ep23b_comp.py 0 482 > /tmp/c0.log 2>&1 & P0=$!
python3 ep23b_comp.py 482 964 > /tmp/c1.log 2>&1 & P1=$!
python3 ep23b_comp.py 964 1446 > /tmp/c2.log 2>&1 & P2=$!
python3 ep23b_comp.py 1446 1927 > /tmp/c3.log 2>&1 & P3=$!
wait $P0 $P1 $P2 $P3 || { tail -20 /tmp/c*.log; exit 1; }
echo "montage OK : $(ls /tmp/c23b | wc -l) images"
mkdir -p $E/../out
ffmpeg -loglevel error -y -framerate 30 -i /tmp/c23b/f%04d.jpg -i $E/rigx/ep23b_audio.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest $E/../out/EP23_studio.mp4
ls -la $E/../out/EP23_studio.mp4
