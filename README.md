# Salam Tokyo Studio

Fabrique les épisodes sans Claude, gratuitement : une IA gratuite écrit et relit le scénario, Gemini fait les voix,
le GPU gratuit de Kaggle fait les images et l'animation, GitHub monte tout (sous-titres, son du shotengai, Halal Card).

## L'appli (le plus simple)
https://salamtokyo.com/salamtokyo-studio/ (deux modes)
- **Libre** : une grande case où tu racontes la vidéo comme tu veux, sur n'importe quel thème. Réglages facultatifs : style (3D, semi 3D, animé, argile, manga, pixel, papier, aquarelle), format (vertical, portrait, carré, horizontal), langue, sous-titres, durée (sans limite par défaut).
  1. L'IA écrit le film ; s'il manque un décor ou un personnage, un développeur IA gratuit le construit (10 à 15 min de plus).
  2. Aperçu : une image par plan, avec les personnages et les décors. Rien n'est fabriqué avant ton accord.
  3. Fenêtre de discussion : « change la fin », « Yusuf plus énervé »… nouvel aperçu, autant de fois que tu veux, même une fois la vidéo faite.
  4. « Fabriquer la vidéo », puis « Choisir pour le cockpit ».
- **Série** : les épisodes Yusuf et Amira comme avant (tes idées, une par ligne, puis relecture du script).
- La durée vient des dialogues : une réplique n'est jamais coupée. Une prise de voix incomplète est refaite automatiquement.
- Voix : Gemini, puis Chatterbox en secours quand le quota gratuit est épuisé (anglais, français, arabe, japonais), puis Qwen3-TTS si Chatterbox échoue.
- Décors, designs, intros et caméras se choisissent par leur nom : voir `libre/CATALOGUE.md`. Après l'ajout d'un décor : `python libre/faire_catalogue.py`.
- Les anciens boutons ci-dessous ne changent pas.

Fichiers : `libre/film.html` + `film.py` (images), `realisateur.py` (écriture et corrections), `scenario.py` (contrôles), `voix_film.py` (voix), `construire.sh` (développeur IA), `projets/<id>/` (un dossier par film), `out/` (vidéos), `.github/workflows/atelier.yml`.

## Fabriquer un épisode
**Actions → « Fabriquer un épisode » → Run workflow** : une idée en une phrase + un nom court (ex. `ep24_konbini`).
La vidéo arrive dans `out/` (et en pièce jointe du run). Le scénario relisible est dans `episodes/<nom>.json` :
on peut le corriger à la main puis relancer avec l'idée vide.

| Étape | Outil gratuit | Où |
|---|---|---|
| 1. Scénario + relecture du japonais | LLM gratuit (fournisseur Free-LLM via `LLM_BASE_URL`, sinon Gemini) | GitHub |
| 2. Voix | Gemini TTS | GitHub |
| 3. Images clés (personnages de `refs/`) | Qwen-Image-Edit-2509, 4 bits | GPU Modal (sinon Kaggle) |
| 3b. Animation 5 s par plan | Wan 2.2 TI2V-5B | Kaggle GPU |
| 4. Montage : sous-titres EN grand / JP petit, ambiance CC0 baissée sous les voix, Halal Card, fin | Python + ffmpeg | GitHub |
| (à venir) Bouches synchronisées | InfiniteTalk | Kaggle GPU |

Option `gpu = non` : maquette rapide avec les personnages de référence sur le décor (pour valider scénario, voix, son).

## Secrets (Settings → Secrets and variables → Actions) — jamais dans un message
`GEMINI_API_KEY`, `MODAL_TOKEN_ID` + `MODAL_TOKEN_SECRET` (GPU Modal), `KAGGLE_API_TOKEN` (GPU Kaggle, de secours) ; optionnels `LLM_BASE_URL`, `LLM_KEY`, `LLM_MODEL`.

Règles de scénario : `studio/rules.md`. Sons : enregistrements CC0 de Freesound (voir `studio/ambiance.py`).
