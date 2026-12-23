#!/bin/bash
# Usage : bash libre/film.sh images <id> <part> <parts> | montage <id>
set -e; cd "$(dirname "$0")/.."; I=$2; D=libre/work/film-$I; python libre/film.py prepare "$I"; F=$(python -c "import json;print(round(json.load(open('$D/chrono.json'))['duree']*30))")
if [ $1 = images ]; then
  K=$3; N=$4; Q=$(( (F+N-1)/N )); A=$((K*Q)); Z=$(( (K+1)*Q < F ? (K+1)*Q : F )); P=$(nproc); S=$(( (Z-A+P-1)/P )); mkdir -p /tmp/seg; rm -rf $D/img; echo "== images $A à $Z sur $F"; [ $A -lt $F ] || { touch /tmp/seg/vide; exit 0; }
  for p in $(seq 0 $((P-1))); do a=$((A+p*S)); z=$((a+S < Z ? a+S : Z)); [ $a -lt $Z ] && { for e in 1 2 3; do timeout $((600+(z-a)*9)) python libre/film.py images "$I" $a $z && break; echo "nouvel essai $a-$z"; done; } & done; wait
  [ "$(ls $D/img | wc -l)" -eq $((Z-A)) ] || { echo "::error::Il manque des images"; exit 1; }
  ffmpeg -loglevel error -y -framerate 30 -start_number $A -i "$D/img/f%05d.jpg" -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p "/tmp/seg/s$K.mp4"
else
  ls /tmp/seg/s*.mp4 | sort -V | sed "s/.*/file '&'/" > /tmp/seg/liste; mkdir -p out; V=$(( F/30 > 100 ? 62000*8/(F/30) : 6000 )); [ $V -gt 6000 ] && V=6000   # sous 80 Mo, même pour une vidéo longue
  ffmpeg -loglevel error -y -f concat -safe 0 -i /tmp/seg/liste -i $D/son.wav -c:v libx264 -preset medium -crf 21 -maxrate ${V}k -bufsize $((V*2))k -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -movflags +faststart "out/$I.mp4"
  ffmpeg -loglevel error -y -ss 1 -i "out/$I.mp4" -frames:v 1 -vf "scale=640:-2" -q:v 4 -update 1 "out/$I.jpg"; cp projets/$I/film.json "out/$I.json"; ls -la "out/$I.mp4"
fi
