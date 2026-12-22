#!/bin/bash
# Range /tmp/a/{script,video} dans le dépôt et met l'appli à jour. Usage : bash libre/ranger.sh <id> <message> [essai]
set -e; cd "$(dirname "$0")/.."; export ID=$1
git config user.name studio-bot; git config user.email studio-bot@users.noreply.github.com
for k in 1 2 3 4 5 6; do      # plusieurs vidéos peuvent finir en même temps : on repart à chaque fois du dépôt à jour
  git fetch -q origin main; git reset -q --hard origin/main; mkdir -p out; cp /tmp/a/video/* out/
  [ -d /tmp/a/script ] && cp /tmp/a/script/*.json episodes/
  [ "$3" = essai ] && python3 -c "import json,os;p='out/'+os.environ['ID']+'.json';e=json.load(open(p));e['essai']=True;json.dump(e,open(p,'w'),ensure_ascii=False)"
  python3 libre/index.py; git add out episodes; git commit -qm "$2"
  if git push -q origin HEAD:main; then gh api -X POST "repos/$GITHUB_REPOSITORY/pages/builds" >/dev/null || true; exit 0; fi
  sleep $((RANDOM%10+2))
done; exit 1
