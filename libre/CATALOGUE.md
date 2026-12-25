# Catalogue du studio : décors, designs, intros, caméras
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

## Décors
| Nom | Lieu | Stand | Sert à |
|---|---|---|---|
| `aeroport` | Aéroport | oui | arrivée, premier choc, valise, premier achat au kiosque |
| `bureau` | Bureau (salle de pause) |  | collègues japonais, questions, pause déjeuner |
| `hotel` | Chambre d'hôtel |  | bilan du soir, étiquettes lues au lit, horaires de prière, qibla |
| `konbini` | Konbini | oui | étiquettes, onigiri, snacks |
| `mosquee` | Mosquée |  | visite de mosquée, horaires, étiquette |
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

Règles : pas de musique, pas de logo, pas de personne réelle. Dans `mosquee` et `priere`, ton respectueux, jamais de moquerie.
