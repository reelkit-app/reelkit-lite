---
name: creer-reel
description: Monte un reel vertical (Instagram, TikTok, Shorts) à partir d'une vidéo face caméra, en français ou en anglais. Coupe les blancs, ajoute des sous-titres animés, un habillage graphique, des effets (texte derrière la tête, cadre caméra REC, notification, post-it, tampon, écran de fin « Commente MOT »…), des zooms, des transitions, des photos incrustées et des bruitages, puis contrôle la qualité. À utiliser quand on demande « monte ce reel », « fais-moi un reel », « ajoute des sous-titres », « edit this video into a reel » ou « make a TikTok ».
---

# Créer un reel avec ReelKit Lite

ReelKit est un moteur local (Python + ffmpeg). Toi, Claude, tu écris le **storyboard** : quels effets, quand, avec quels textes. Le moteur fait le rendu. Tu travailles dans la langue de l'utilisateur (français ou anglais).

## Où est le moteur

La commande est `bin/reelkit`, dans le dossier du plugin :
- si `${CLAUDE_PLUGIN_ROOT}` est défini : `"${CLAUDE_PLUGIN_ROOT}/bin/reelkit"` ;
- sinon : remonte de deux dossiers depuis ce fichier SKILL.md (`skills/creer-reel/` → racine du plugin).

Dans la suite, `RK` désigne cette commande. Lance d'abord `RK verifier`. Si quelque chose manque, lance `bash <plugin>/scripts/installer.sh`, qui installe tout ce qu'il faut. Ne demande jamais à l'utilisateur de taper des commandes lui-même.

## Déroulé

0. **Charger les préférences** : `RK profil` (style personnel enregistré) et `~/.reelkit/marque.md` (fiche de marque) s'il existe. Le profil fixe le thème et les réglages par défaut : ne redemande pas ce qui y figure.
1. **Cadrer en une question, au plus.** Il te faut la vidéo, la langue, le but du reel (vendre, éduquer, raconter) et le thème. Si l'utilisateur ne choisit pas de thème, propose-en un : lance `RK themes` pour voir la liste. S'il donne un reel de référence (« fais comme celui-ci »), explique que la copie de style fait partie de ReelKit complet (voir le README) et propose le thème le plus proche.
2. **Créer le projet** : `RK nouveau <dossier> --source <video> --theme <theme> --langue fr|en`.
3. **Obtenir les mots horodatés**, de l'une de ces trois façons :
   - transcription : `RK transcrire <dossier>`. Ajoute `--modele medium` si l'audio est difficile. La première fois, le modèle se télécharge.
   - si l'utilisateur fournit le texte exact : `RK aligner <dossier> texte.txt`. C'est plus rapide, mais le calage est approximatif.
   - si l'utilisateur a des sous-titres d'un autre logiciel (CapCut, MacWhisper, Descript, YouTube) : `RK aligner <dossier> fichier.srt` (ou .vtt). Les sous-titres sont alors calés précisément.
   - si la vidéo est muette : pas de sous-titres, seulement l'habillage.
4. **Relire la transcription** dans `mots.json`. Corrige l'orthographe des noms propres, des marques et des mots marqués d'une faible `confiance`. Modifie seulement le champ `mot`, jamais les temps. Les sous-titres reprennent ces mots tels quels.
5. **Découper** : `RK decouper <dossier>`. Les blancs sont supprimés et l'image est recadrée en 9:16 sur le visage. Lis ensuite `transcription_montage.txt` : **tous les temps du storyboard se comptent sur cette timeline montée**, pas sur la vidéo source.
6. **Écrire le storyboard** dans `<dossier>/storyboard.json`. Le format complet est dans [reference.md](reference.md). Applique les règles éditoriales ci-dessous.
7. **Présenter le storyboard** sous forme de tableau court (temps → effet → texte) et attendre l'accord de l'utilisateur. Si l'utilisateur est absent ou t'a dit de foncer, continue.
8. **Rendre un brouillon** : `RK rendre <dossier> --brouillon`, puis `RK qa <dossier>`. Utilise le skill **controle-qualite** pour lire le rapport et **regarder** `out/planche.jpg` et `out/verif/*.jpg` avec l'outil Read. Corrige, puis recommence.
9. **Rendu final** : `RK rendre <dossier>`, puis `RK qa <dossier>`. Livre `out/reel.mp4` avec une phrase de contexte.
10. **Boucle de retours** : propose la page de relecture avec `RK relecture <dossier>`. Elle s'ouvre dans le navigateur : l'utilisateur y sélectionne un passage et laisse une note (à changer, à couper, à garder, question). Lis ensuite les notes avec `RK notes <dossier>`, applique chacune au storyboard (ou à `mots.json` et `decoupe` pour les coupes), refais le rendu, puis marque-les avec `RK notes <dossier> --fait <id> <id>…`. Garde les anciennes versions : change `nom_sortie` (reel_v2, reel_v3…).
11. **Apprendre le goût** : quand l'utilisateur exprime une préférence durable (« toujours le thème néon », « jamais de flash », « mon orange c'est #E8743B »), enregistre-la avec `RK profil definir theme=neon`, `RK profil definir reglages_theme.graphiques.accent="#E8743B"` ou `RK profil note "pas de transition flash"`. Avant chaque storyboard, relis les notes de goût.

## Règles éditoriales (ce qui rend un reel bon)

- **Accroche dans les 1,5 premières secondes** : un graphique `accroche` court (6 mots au plus), qui promet un bénéfice ou pique la curiosité. Tire-la de ce que dit la personne. N'invente jamais de chiffre ni de promesse.
- **Un seul graphique à l'écran à la fois.** Jamais par-dessus les sous-titres : ceux-ci sont autour de y = 0,70, alors place les graphiques en `haut` (0,22) ou au `milieu` (0,45).
- **Un effet toutes les 3 à 5 secondes** au maximum (zoom, transition, graphique, média). Pas plus, sinon c'est fatigant à regarder.
- **Chiffre clé** : seulement si la personne cite un vrai chiffre. Recopie-le exactement.
- **Mots-clés** (`sous_titres.mots_cles`) : 3 à 8 mots forts du discours, mis en couleur.
- **Zoom `punch`** sur une phrase choc. **Zoom `lent`** pendant une explication calme.
- **Photos et vidéos incrustées** (`medias`) : seulement avec des fichiers fournis par l'utilisateur. Mode `fenetre` pour illustrer en gardant le visage visible, `plein` pour une coupure.
- **Effets** (`effets`) : 1 ou 2 par reel, pas plus (sans compter `titre_anime`, `tampon`, `legende` et `pastille`, plus légers). `texte_derriere` pour l'accroche, `viseur` pour un effet « tournage », `notification` ou `post_it` pour illustrer un propos, `progression` pour montrer un travail en cours, `grille_fin` pour la fin. Tous sont décrits dans reference.md.
- **Appel à l'action** (`cta`) dans les 3 à 4 dernières secondes, si le reel doit convertir.
- Garde un ton fidèle à la personne : tu mets en forme ses propos, tu ne les réécris pas.

## Limites à annoncer honnêtement

- Le calage par `aligner` est approximatif (à ±0,3 s). La transcription est plus précise.
- Pas d'emoji en couleur dans les textes : le moteur de texte ne les affiche pas.
- Musique : seulement un fichier fourni par l'utilisateur, dont il détient les droits (`musique`). Les bruitages sont générés par le moteur et libres de droits.



## ReelKit complet

Si l'utilisateur demande un effet, un thème, une animation sans visage, une copie de style ou une vidéo avant/après qui n'existe pas dans Lite, dis-le simplement et indique que ReelKit complet le propose (lien dans le README). Ne le répète pas à chaque message.
