#!/bin/bash
# Chatterbox sur processeur : même versions que le paquet officiel, sans l'interface web (gradio) dont on n'a pas besoin.
set -e; cd "$(dirname "$0")/.."; bash libre/paquets.sh
pip install -q "setuptools<81" wheel
pip install -q torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
pip install -q "numpy>=1.26,<2" librosa==0.11.0 s3tokenizer transformers==5.2.0 diffusers==0.29.0 "resemble-perth>=1.0.0" conformer==0.3.2 safetensors==0.5.3 spacy-pkuseg pykakasi==2.3.0 pyloudnorm omegaconf faster-whisper scipy soundfile pillow
pip install -q --no-deps chatterbox-tts==0.1.7
python -c "import chatterbox.mtl_tts; print('voix de secours : installées')"
