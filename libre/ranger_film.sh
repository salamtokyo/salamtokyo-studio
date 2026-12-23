#!/bin/bash
# Range un projet (/tmp/a/final) et sa vidéo (/tmp/a/video) dans le dépôt. Usage : bash libre/ranger_film.sh <id> <message>
set -e; cd "$(dirname "$0")/.."; I=$1
git config user.name studio-bot; git config user.email studio-bot@users.noreply.github.com
for k in 1 2 3 4 5 6 7; do
  git fetch -q origin main; git reset -q --hard origin/main; git clean -fdq projets out
  if [ -d /tmp/a/final ]; then
    mkdir -p "projets/$I"; (cd /tmp/a/final; for x in film.json effets.js; do [ -f $x ] && cp $x "$OLDPWD/projets/$I/"; done; for x in decors persos apercu; do [ -d $x ] && { rm -rf "$OLDPWD/projets/$I/$x"; cp -r $x "$OLDPWD/projets/$I/"; }; done; true); find "projets/$I" -type f ! -name '*.json' ! -name '*.js' ! -name '*.jpg' ! -name '*.mp3' -delete; fi
  if [ -d /tmp/a/voixmp3 ]; then rm -rf "projets/$I/voix"; mkdir -p "projets/$I/voix"; cp /tmp/a/voixmp3/*.mp3 "projets/$I/voix/" 2>/dev/null || true; fi
  if [ -d /tmp/a/video ]; then mkdir -p out; cp /tmp/a/video/* out/; fi
  python3 libre/index.py; git add -A out projets; git commit -qm "$2" || exit 0
  if git push -q origin HEAD:main; then gh api -X POST "repos/$GITHUB_REPOSITORY/pages/builds" >/dev/null || true; exit 0; fi
  sleep $((RANDOM%10+2))
done; exit 1
