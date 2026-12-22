# Salam Tokyo Studio

Fabrique les épisodes sans Claude, gratuitement : une IA gratuite écrit et relit le scénario, Gemini fait les voix,
le GPU gratuit de Kaggle fait les images et l'animation, GitHub monte tout (sous-titres, son du shotengai, Halal Card).

## L'appli (le plus simple)
https://salamtokyo.com/salamtokyo-studio/ : tes idées (une par ligne), un décor, une durée, « Écrire le script », tu relis, « Fabriquer la vidéo ». Vidéos verticales.
- `libre/` : moteur transféré du studio e-commerce, avec les personnages, la rue et les cartes Salam Tokyo. N'importe quel dialogue, décors shotengai, konbini et ramen-ya.
- « Invente un décor » : un développeur IA gratuit (OpenCode) construit un nouveau lieu sur une copie (`mission-<nom>`). « Garder ce décor » l'ajoute au studio.
- Voix : Gemini (les voix habituelles) ; quota épuisé, voix de secours Qwen3-TTS.
- Les anciens boutons ci-dessous ne changent pas.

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
