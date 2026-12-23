# Construire ce qui manque pour un film (développeur IA)
Tu travailles seulement dans `projets/<id>/`. Lis `projets/<id>/film.json` : `a_construire` liste ce qu'on attend de toi, `prompt` et `discussion` disent ce que veut Abdelmadjid. Tu es libre des moyens, tant que le film se fabrique.

| Fichier à créer | Rôle |
|---|---|
| `projets/<id>/decors/<lieu>.json` + `<lieu>.js` | un décor 3D (Three.js). Copie la structure de `libre/decors/salon.json` et `salon.js` (ou `ruenuit`, `parc`, `ramen`). |
| `projets/<id>/persos/<perso>.js` | un personnage 3D spécial (créature, objet vivant, machine). `export default ({T,M,fiche,style,perso})=>{const G=new T.Group(); ...; G.userData.maj=(q,tex)=>{...}; return G}`. `M(couleur,{options})` = matière du style. `q` : x, y, z (place, à appliquer à G.position), ry (rotation), t (temps), geste, parle, bouche (0 à 1, ouvre la bouche avec), e.happy / e.wide / e.open (yeux), marche, objet. Pour partir d'un humain ou d'un chat : `const G=perso({...fiche,modele:'chat'},style,M)` puis ajoute des éléments. Hauteur en mètres = fiche.taille. |
| `projets/<id>/effets.js` | dessin 2D libre par-dessus l'image : `export default ({g,t,W,H,scene,plan,u})=>{...}` (g = canvas 2D, u = secondes depuis le début du plan). |

Outils donnés aux décors : `{T,s,r,M,add,B,RB,tex,spot}`. T = THREE, s = scène, r.toneMappingExposure, `add(géométrie, matière, x,y,z, ombre, parent)`, `B(l,h,p,matière,x,y,z)` boîte, `RB(l,h,p,rayon,matière,x,y,z)` boîte arrondie, `tex(l,h,(g,l,h)=>{...})` texture dessinée, `spot(couleur,force,x,y,z,versX,versY,versZ,angle,ombre)`. Retourne `{anime(t){...}}`.

## Repères
- Caméra vers z = +5, sol à y = 0, fond vers z = -4 à -15. À z = 0, l'image verticale montre environ 2 m de large. Mets les détails entre x = -3 et 3, de 0 à 4 m de haut, et rien devant les personnages (z > -0.8 entre x = -1.5 et 1.5).
- Places : yusuf = gauche, amira = centre, marchand = comptoir, client1 = fond1, client2 = fond2. Sans comptoir, n'écris pas la clé `comptoir`.
- Lieu où l'on se déchausse : `"sans_chaussures": true`. Intérieur : `"interieur": true`.

## Méthode
1. Plan court, puis code. Au moins 10 éléments précis, des lumières colorées, de la profondeur, quelque chose qui bouge.
2. `python libre/film.py apercu <id>` doit afficher « OK <id> ». Corrige toute erreur `décor …` ou `ERREUR PAGE`.
3. Ne touche ni aux dialogues ni aux réglages de film.json, sauf identifiant de lieu mal écrit.
Pas de marque, de logo, de personnage existant, ni d'image protégée.
