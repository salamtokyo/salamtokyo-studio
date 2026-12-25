"""Écrit libre/catalogue.json (pour la machine) et libre/CATALOGUE.md (pour lire) : tous les noms utilisables. À relancer après l'ajout d'un décor."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import film as M, intros
from plats import PLATS
D = M.decors(); R = M.RACINE
C = dict(decors={k: dict(nom=d['nom'], nom_en=d.get('nom_en', d['nom']), description=d.get('description', ''), idees=d.get('idees', ''), stand=bool(d.get('stand')), interieur=bool(d.get('interieur')), sans_chaussures=bool(d.get('sans_chaussures')), image=f'libre/apercus/{k}.jpg') for k, d in D.items()},
         designs={k: v for k, v in M.STYLES.items()}, intros={k: dict(duree=v[0], description=v[2]) for k, v in intros.INTROS.items()}, cameras={k: v[2] for k, v in intros.CAMERAS.items()}, moments=[m for m in M.MOMENTS if m], formats=list(M.FORMATS), plats=list(PLATS))
json.dump(C, open(R + '/libre/catalogue.json', 'w'), ensure_ascii=False, indent=1); L = ['''# Catalogue du studio : décors, designs, intros, caméras
Fichier écrit par `python libre/faire_catalogue.py`. La même liste est dans `libre/catalogue.json`. Tenu par le chat du studio (décors, designs, voix) ; la machine le lit sans le modifier.

## Pour la machine
Tout se choisit par son nom dans `reglages`, envoyé à `atelier.yml` :

```json
{"lieu": "aeroport", "style": "magazine", "intro": "tampon", "camera": "dynamique", "format": "vertical", "langue": "en", "duree": 34, "direct": true, "fin": "halal"}
```

- `lieu` : un décor de la liste. Tout nouveau décor de `libre/decors/` apparaît aussi dans `machine/variete.py`.
- `style` : un design de la liste.
- `intro` : l'habillage visuel de la première seconde. À ne pas confondre avec les intros de scénario de `variete.py` (faux_depart, question_camera…) : les deux se combinent.
- `camera` : le rythme des cadrages.
- `intro` et `camera` absents ou `"auto"` : le studio choisit. Pour les identifiants de la machine (`w` + date + numéro), les 7 vidéos d'une même semaine ont 7 intros différentes.
- L'intro affiche l'accroche `TITRE|sous-titre` dès la première image. Titre court : 2 à 4 mots.
- Associations conseillées : chiffre_choc et mot_japonais → `geant` ; texte_seul → `tampon` ou `tableau` ; avant_apres → `polaroid` ; silence_reaction → `zoom_eclair` ; fin_dabord → `compte` ; question_camera → `notification` ; faux_depart → `travelling`.
- Décors « stand » : on peut y acheter à manger. Les autres conviennent mal à une scène de vente.
- Voix : Gemini, puis Chatterbox (gratuit, sans quota, anglais, français, arabe, japonais) quand le quota est épuisé. Un personnage garde la même voix dans toute la vidéo.

## Décors''', '| Nom | Lieu | Stand | Sert à |', '|---|---|---|---|']
L += [f"| `{k}` | {d['nom']} | {'oui' if d['stand'] else ''} | {d['idees']} |" for k, d in C['decors'].items()]
L += ['', '## Designs', *[f'- `{k}` : {v}' for k, v in C['designs'].items()], '', '## Intros (la première seconde)', *[f"- `{k}` : {v['description']}" for k, v in C['intros'].items()], '', '## Caméras', *[f'- `{k}` : {v}' for k, v in C['cameras'].items()], '', '## Autres réglages', f"- `moment` : {', '.join(C['moments'])}", f"- `format` : {', '.join(C['formats'])}", '', 'Règles : pas de musique, pas de logo, pas de personne réelle. Dans `mosquee` et `priere`, ton respectueux, jamais de moquerie.']
open(R + '/libre/CATALOGUE.md', 'w').write('\n'.join(L) + '\n'); print(len(D), 'décors,', len(C['designs']), 'designs,', len(C['intros']), 'intros,', len(C['cameras']), 'caméras')
