#!/bin/bash
# out/<id>.mp4 à partir de episodes/<id>.json. Usage : bash libre/fabriquer.sh <id> [images|montage|tout] (les voix viennent de voix.py)
set -e
cd "$(dirname "$0")/.."; N=$1; E=${2:-tout}; EP=episodes/$N.json; D=libre/work/$N; mkdir -p out
if [ $E != montage ]; then
  python libre/controle.py "$EP" || true; python libre/son.py "$EP" "$D"; python libre/carte.py "$EP" "$D/carte.png"; rm -rf "$D/img"
  F=$(python -c "import json;print(round(json.load(open('$D/chrono.json'))['duree']*30))"); P=$(nproc); Q=$(( (F+P-1)/P )); echo "== $F images"
  for k in $(seq 0 $((P-1))); do python libre/rendu.py "$EP" "$D" $((k*Q)) $(((k+1)*Q)) & done; wait
  [ "$(ls "$D/img" | wc -l)" -eq "$F" ] || { echo "::error::Il manque des images"; exit 1; }
fi
if [ $E != images ]; then
  ffmpeg -loglevel error -y -framerate 30 -i "$D/img/f%05d.jpg" -i "$D/son.wav" -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -movflags +faststart -shortest "out/$N.mp4"
  ffmpeg -loglevel error -y -ss 1 -i "out/$N.mp4" -frames:v 1 -vf "scale=640:-2" -q:v 4 -update 1 "out/$N.jpg"; cp "$EP" "out/$N.json"; ls -la "out/$N.mp4"
fi
