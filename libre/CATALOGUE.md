# Catalogue du studio : décors, designs, intros, caméras
Fichier écrit par `python libre/catalogue.py`. La même liste est dans `libre/catalogue.json` pour la machine.

## Pour la machine : une commande, des noms
Dans `episodes/<id>.json`, ajouter les champs voulus. Tous sont facultatifs.

```json
{"decor": "aeroport", "design": "anime", "intro": "tampon", "camera": "dynamique", "moment": "soir"}
```

Puis `bash libre/machine.sh <id>`, à la place de `bash engine/render_tpl.sh <id>`. Résultat : `out/<id>.mp4`, code de sortie 0 si la vidéo est prête.

- Le script garde le format actuel (`y1`, `a1`, `v1`… `cover`, `card`). Il accepte aussi une liste `repliques` (`qui`, `texte`, `fr`, `ar`, `jeu`, `action`, et `decor` pour changer de lieu en cours de route), ou un film complet (`scenes`).
- `decor` peut être une liste : `["aeroport", "train"]` coupe la vidéo en deux lieux.
- Champ absent ou `"auto"` : choix automatique, différent des 3 à 6 dernières vidéos (décor, design, intro et caméra).
- Nom inconnu : jamais bloquant, le plus proche est pris et un avertissement s'affiche.
- Les répliques doivent aller avec le lieu. Seuls les décors « stand » conviennent aux scripts où l'on achète à manger ; le choix automatique en tient compte.
- Voix : Gemini, puis Chatterbox (gratuit, sans quota) si le quota est épuisé. Compter environ 30 à 60 s de calcul par phrase.
- La commande installe elle-même ce qu'il lui faut. Pour aller plus vite, garder en cache `~/outils` (clé `outils-v2-Linux`) et `~/.cache/huggingface` (clé `voix-chatter-v1`).
- Ces réglages s'écrivent aussi en ligne de commande : `bash libre/machine.sh <id> --decor shibuya --design magazine --intro geant`.

## Décors
| Nom | Lieu | Stand | Sert à |
|---|---|---|---|
| `aeroport` | Aéroport | oui | arrivée, premier choc, valise, premier achat au kiosque |
| `bureau` | Bureau (salle de pause) |  | collègues japonais, questions, pause déjeuner |
| `hotel` | Chambre d'hôtel |  | bilan du soir, étiquettes lues au lit, horaires de prière, qibla |
| `konbini` | Konbini | oui | étiquettes, onigiri, snacks |
| `mosquee` | Salle de prière |  | visite de mosquée, horaires, étiquette |
| `parc` | Parc aux cerisiers | oui | cerisiers, pique-nique, snacks de stand |
| `priere` | Salle de prière |  | trouver une salle de prière, ablutions, qibla |
| `quai` | Quai de gare | oui | dernier train, kiosque, onigiri |
| `ramen` | Ramen-ya | oui | bouillon, porc, mirin, alternatives |
| `ruelle` | Ruelle sous la pluie | oui | petits restaurants, lanternes, pluie, demander avec la carte |
| `ruenuit` | Rue la nuit | oui | rue de nuit, distributeurs |
| `salon` | Appartement |  | maison, appel vidéo, famille |
| `sharehouse` | Share house |  | cuisine partagée, colocataires, étagère halal, courses |
| `shibuya` | Shibuya la nuit | oui | nuit, foule, où manger, se perdre |
| `shinkansen` | Shinkansen |  | long trajet, repas acheté avant de monter, vue |
| `shotengai` | Shotengai | oui | stands de rue (déjà très utilisé) |
| `studio` | Fond uni |  | explication face caméra, astuce, liste |
| `temple` | Temple | oui | visite, stands autour du temple, photos, respect des lieux |
| `toit` | Toit avec vue |  | bilan, confidence, vue, fin de journée |
| `train` | Train de Tokyo |  | règles de silence, manger ou pas dans le train, trajet |

## Designs
- `semi3d` : Semi 3D : personnages dessinés dans un décor 3D (le style de la série)
- `3d` : 3D : personnages et décor en volume
- `anime` : Animé : 3D dessinée, contours et grands yeux
- `argile` : Pâte à modeler image par image
- `manga` : Manga noir et blanc
- `pixel` : Pixel art
- `papier` : Papier découpé
- `aquarelle` : Aquarelle
- `magazine` : Magazine : page de revue, personnages découpés, grand titre

Le choix automatique tourne entre semi3d, anime, magazine, 3d.

## Intros (la première seconde)
- `titre` : Titre dans une boîte, l'intro d'origine
- `zoom_eclair` : Départ collé au visage, la caméra recule d'un coup et le titre claque en bas
- `geant` : Mots géants plein écran, un par un, puis la couleur se déchire sur la scène
- `tampon` : Page de passeport, un tampon encreur s'écrase avec le titre, la page s'envole
- `notification` : Écran de téléphone verrouillé : le titre arrive comme un message
- `carte_postale` : La scène est une carte postale posée sur une table, puis on plonge dedans
- `polaroid` : Photo instantanée qui se développe, puis qui remplit l'écran
- `rideau` : Rideau noren japonais qui s'ouvre au milieu, titre écrit dessus
- `plongeon` : La caméra tombe du ciel jusqu'aux personnages
- `travelling` : Glissade latérale rapide, le titre file dans l'autre sens
- `compte` : Compte à rebours 3, 2, 1 façon vieux film, titre dessous
- `objet` : L'objet ou le plat de la vidéo, énorme, sur des rayons colorés
- `tableau` : Tableau de gare à lettres qui tournent et affichent le titre

## Caméras
- `classique` : Plan large puis visages, le rythme d'origine
- `dynamique` : Ça change tout le temps, angles marqués
- `intime` : Près des visages, plutôt calme
- `cinema` : Mouvements lents et variés, comme un film
- `observateur` : Vue d'en haut au départ, puis à deux

## Autres réglages
- `moment` : jour, matin, soir, nuit, gris
- `format` : vertical, portrait, carre, horizontal
- `food` : taiyaki, senbei, dango, onigiri, menchi, yakitori, ramen, purin, melonpan

Règles : pas de musique, pas de logo, pas de personne réelle. Dans `mosquee` et `priere`, ton respectueux, jamais de moquerie.
