#!/bin/bash
# Outils pour fabriquer les images (rien n'est installé si c'est déjà là). ~/outils est gardé en cache par GitHub.
set -e; cd "$(dirname "$0")/.."; mkdir -p ~/outils
[ -e ~/.cache/ms-playwright ] || { mkdir -p ~/outils/chrome ~/.cache; ln -s ~/outils/chrome ~/.cache/ms-playwright; }
navigateur() { python -c "from playwright.sync_api import sync_playwright as s
with s() as p: p.chromium.launch().close()" >/dev/null 2>&1; }
bash libre/paquets.sh
outils() {
  pip install -q playwright numpy scipy soundfile pillow opencv-python-headless
  navigateur || { python -m playwright install chromium >/dev/null; navigateur || python -m playwright install --with-deps chromium >/dev/null; }
  (cd libre && npm install --silent --cache ~/outils/npm --prefer-offline); (cd engine/three && npm install --silent --cache ~/outils/npm --prefer-offline)
}
export -f outils navigateur
for k in 1 2 3; do timeout 420 bash -ec outils && exit 0; echo "Préparation trop longue ou ratée, nouvel essai"; sudo pkill apt-get || true; sleep 5; done; exit 1
