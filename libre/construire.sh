#!/bin/bash
# Un développeur IA gratuit construit ce qui manque au film. Usage : bash libre/construire.sh <id>. Ne bloque jamais : en cas d'échec, on se rabat sur un décor existant et on le dit.
I=$1; P=projets/$I; M=${MODELES:-"opencode/big-pickle opencode/deepseek-v4.1-flash-free opencode/glm-5.3-flash-free opencode/mimo-v2.6-flash-free"}
juge() { timeout 420 python libre/film.py apercu "$I" 2>&1 | tail -14; }
vas() { timeout "$1" opencode run --auto -m "$m" ${3:+-c} "$2" </dev/null 2>&1 | sed 's/\x1b\[[0-9;]*m//g' | tail -30; }
cp $P/film.json /tmp/film.json; A=$(python -c "import json;print('; '.join(f\"{x['type']} « {x['id']} » : {x['description']}\" for x in json.load(open('$P/film.json'))['a_construire']))")
for m in $M; do
  echo "::group::$m"
  R=$(timeout 120 opencode run -m "$m" "Réponds seulement : PRET" </dev/null 2>&1 | sed 's/\x1b\[[0-9;]*m//g' | tail -5); grep -qi "pr[eê]t" <<<"$R" || { echo "$R" | cut -c1-300; echo "::endgroup::"; continue; }
  vas 2400 "Lis libre/PROJET.md puis réalise le travail de bout en bout, sans poser de question. Projet : $I. À construire ou à modifier : $A"
  R=$(juge); echo "$R"
  for k in 1 2 3; do grep -q "^OK $I" <<<"$R" && ! grep -q "CONSOLE\|ERREUR" <<<"$R" && break; vas 1000 "La vérification échoue. Corrige puis relance « python libre/film.py apercu $I » jusqu'à « OK $I » sans erreur. Résultat : $R" suite; R=$(juge); echo "$R"; done
  if grep -q "^OK $I" <<<"$R"; then python libre/construit.py "$I" oui; echo "::endgroup::"; exit 0; fi
  echo "::endgroup::"
done
python libre/construit.py "$I" non
