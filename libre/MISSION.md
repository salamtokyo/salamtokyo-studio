# Mission : comment fonctionne le studio libre
Vidéos verticales 1080x1920. Un épisode = `episodes/<nom>.json`. Lis `studio/rules.md`, `libre/regles.md` et `libre/exemple.json`.

| Fichier | Rôle |
|---|---|
| `libre/decors/<lieu>.json` | nom affiché, description, plats vendus, `ambiance` (rue, konbini ou cuisine), `places` (x, y, z en mètres de yusuf, amira, marchand, client1, client2), `comptoir` (4 points du panneau avant qui cache le bas du marchand), `tenue` du marchand, `large` (2 caméras, début et fin : position x,y,z puis point visé x,y,z). |
| `libre/decors/<lieu>.js` | la 3D (Three.js) : `export default ({T,s,r,M,add,B,RB,tex,spot})=>{...; return {anime(t){...}}}`. T = THREE, s = scène, r = rendu, `M(couleur,{options})` matière, `add(géométrie, matière, x,y,z, ombre, parent)` maillage, `B(l,h,p,matière,x,y,z)` boîte, `RB(l,h,p,rayon,matière,x,y,z)` boîte arrondie, `tex(l,h,g=>{...})` texture dessinée au canvas, `spot(couleur,force,x,y,z,versX,versY,versZ,angle,ombre)` lampe. |
| `libre/plats.py` | plats tenus en main (SVG) et leurs vrais risques halal. |
| `libre/persos.py` | personnages. Les nouveaux ne parlent pas (pas de voix pour eux) : fais parler yusuf, amira, vendeur ou obaachan, femme, homme. |
| `libre/rendu.py`, `libre/son.py` | mise en scène et son. Normalement rien à changer. |
| `libre/controle.py` | règles vérifiées automatiquement. Ne les affaiblis pas. |

## Repères
- Caméra vers z positif (environ 5), sol à y = 0, fond du décor vers z = -4 à -6. Garde des places proches de celles du konbini : yusuf (-0.42,0,0), amira (0.26,0,-0.2), marchand (1.02,0,-1.75) derrière un comptoir de 1 m de haut dont la face avant est vers z = -1.2.
- L'image est étroite : à z = 0 on voit environ 2 m de large. Mets les détails entre x = -2.5 et 2.5, de 0,5 à 3,3 m de haut, et rien devant les personnages.
- Un nouveau lieu = deux nouveaux fichiers, `<lieu>.json` et `<lieu>.js` (nom en minuscules, sans accent). Copie la structure de `konbini` ou `ramen`.

## Méthode obligatoire
1. Écris un plan court, puis code le décor, puis l'épisode (champ "lieu" = ton lieu).
2. `python libre/apercu.py <nom>` contrôle le scénario, rend 15 images et crée `libre/work/apercu-<nom>.png`. Si tu peux voir les images, regarde-la.
3. `python libre/apercu.py konbini1` doit toujours marcher.
4. Termine seulement quand les deux affichent « OK ».

## Un bon résultat
- Le lieu se reconnaît en une seconde : au moins 10 éléments précis et vrais au Japon, enseignes en japonais correct, lumières colorées, profondeur, quelque chose qui bouge.
- Pas de marque, de logo ni d'enseigne existante. Pas d'imagerie religieuse moquée. Japonais exact et poli.
- Faits halal vrais et prudents, jamais « garanti halal ».
