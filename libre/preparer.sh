#!/bin/bash
# Outils pour fabriquer les images (rien n'est installé si c'est déjà là)
set -e; cd "$(dirname "$0")/.."
outils() {
  command -v ffmpeg >/dev/null && fc-list | grep -qi "Noto Sans CJK" && fc-list | grep -qi "Color Emoji" || { sudo apt-get -qq update; sudo apt-get -qq install -y ffmpeg fonts-noto-cjk fonts-noto-color-emoji >/dev/null; }
  pip install -q playwright numpy scipy soundfile pillow opencv-python-headless; python -m playwright install --with-deps chromium >/dev/null
  (cd libre && npm install --silent); (cd engine/three && npm install --silent)
}
export -f outils
for k in 1 2 3; do timeout 420 bash -ec outils && exit 0; echo "Préparation trop longue ou ratée, nouvel essai"; sudo pkill apt-get || true; sleep 5; done; exit 1
