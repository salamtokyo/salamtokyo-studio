#!/bin/bash
# Chatterbox sur processeur, dans son propre environnement (~/voix-env) : mêmes versions que le paquet officiel, sans l'interface web.
set -e; cd "$(dirname "$0")/.."; bash libre/paquets.sh; P=~/voix-env/bin; [ -x $P/python ] || python3 -m venv ~/voix-env || { pip install -q virtualenv; python3 -m virtualenv ~/voix-env; }
$P/python -c "import chatterbox.mtl_tts" 2>/dev/null && exit 0
$P/pip install -q "setuptools<81" wheel
$P/pip install -q torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
$P/pip install -q "numpy>=1.26,<2" librosa==0.11.0 s3tokenizer transformers==5.2.0 diffusers==0.29.0 "resemble-perth>=1.0.0" conformer==0.3.2 safetensors==0.5.3 spacy-pkuseg pykakasi==2.3.0 pyloudnorm omegaconf faster-whisper scipy soundfile pillow
$P/pip install -q --no-deps chatterbox-tts==0.1.7
$P/python -c "import chatterbox.mtl_tts; print('voix de secours : installées')"
