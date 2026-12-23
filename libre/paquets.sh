#!/bin/bash
# ffmpeg + polices. Les paquets sont gardés dans ~/outils/debs (cache GitHub) : on évite les serveurs lents.
pret() { command -v ffmpeg >/dev/null && fc-list | grep -qi "Noto Sans CJK" && fc-list | grep -qi "Color Emoji"; }
pret && exit 0; D=$HOME/outils/debs; mkdir -p "$D/partial"
if ls "$D"/*.deb >/dev/null 2>&1; then sudo dpkg -i "$D"/*.deb >/dev/null 2>&1; sudo fc-cache -f; pret && { echo "paquets : cache"; exit 0; }; fi
for k in 1 2 3; do
  sudo timeout 300 apt-get -qq update; sudo timeout 400 apt-get -qq -o Dir::Cache::archives="$D" -o APT::Keep-Downloaded-Packages=true install -y ffmpeg fonts-noto-cjk fonts-noto-color-emoji >/dev/null
  sudo chown -R "$(id -u)" "$D"; sudo fc-cache -f; pret && { echo "paquets : installés, $(ls "$D"/*.deb 2>/dev/null | wc -l) gardés"; exit 0; }; sleep 5
done; exit 1
