#!/bin/bash
# Voix de secours gratuites quand le quota Gemini est épuisé. Chatterbox d'abord, Qwen3-TTS s'il ne marche pas.
# Usage : bash libre/secours.sh film <id>   |   bash libre/secours.sh episode <episode.json> <dossier>
cd "$(dirname "$0")/.."; export HF_HUB_DISABLE_XET=1; M=$1; shift
[ $M = film ] && C="libre/voix_film.py secours" || C="libre/voix.py secours"
echo "== voix de secours : Chatterbox"
bash libre/installer_voix.sh && MOTEUR_VOIX=chatterbox ~/voix-env/bin/python -u $C "$@" && exit 0
echo "== voix de secours : Qwen3-TTS"; set -e
python3 -m venv ~/voix-env2 || { pip install -q virtualenv; python3 -m virtualenv ~/voix-env2; }; ~/voix-env2/bin/pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu; ~/voix-env2/bin/pip install -q qwen-tts==0.1.1 faster-whisper scipy soundfile pillow
~/voix-env2/bin/python -u $C "$@"
