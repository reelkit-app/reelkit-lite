# ReelKit Lite

**Monte tes reels avec Claude, gratuitement.** Tu donnes ta vidéo face caméra, Claude la transforme en reel vertical prêt à publier : blancs coupés, sous-titres animés, effets, contrôle qualité. En français et en anglais.

| [<img src="exemples/lite_mot_derriere.gif" width="200">](exemples/lite_mot_derriere.mp4) | [<img src="exemples/lite_viseur.gif" width="200">](exemples/lite_viseur.mp4) | [<img src="exemples/lite_fin.gif" width="200">](exemples/lite_fin.mp4) |
|:---:|:---:|:---:|
| Mot derrière la tête | Cadre caméra + notification | Fin « Commente MOT » |

## Installation en une phrase

Dans Claude (Claude Code ou l'app avec accès à ton ordinateur), colle simplement :

```
setup https://github.com/reelkit-app/reelkit-lite
```

Claude télécharge ReelKit Lite et installe tout ce qu'il faut (ffmpeg, Python, transcription).

Ou à la main, dans Claude Code :
```
/plugin marketplace add reelkit-app/reelkit-lite
/plugin install reelkit-lite@reelkit-app
```
puis demande « installe ReelKit Lite ».

Configuration requise : Mac ou Linux, Python 3.10 ou plus récent, environ 1 Go d'espace disque.

## Utilisation

> « Monte ce reel : ~/Desktop/ma-video.mp4 »
> « Ajoute des sous-titres et un mot derrière ma tête au début »
> « Écris la légende Instagram de ce reel »

## Ce qui est inclus

- **Montage** : coupe automatique des blancs, recadrage vertical sur le visage, zooms, 12 transitions, bruitages, photos et vidéos incrustées, contrôle qualité.
- **Sous-titres animés** mot à mot (6 animations), transcription automatique.
- **2 thèmes** : `impact` et `minimal`.
- **10 effets** : mot derrière la tête, titre animé, légende espacée, cadre caméra REC, notification, pastille « on commence », post-it, tampon, barre de progression, écran de fin « Commente MOT ».
- **Skills** : `creer-reel`, `controle-qualite`, `legendes` (avec une note sur 100), `accroches` (100 modèles).

### Les 10 effets gratuits

| <img src="exemples/effets/texte_derriere.gif" width="150"><br>Mot derrière la tête | <img src="exemples/effets/titre_anime.gif" width="150"><br>Titre animé | <img src="exemples/effets/legende.gif" width="150"><br>Légende espacée | <img src="exemples/effets/viseur.gif" width="150"><br>Cadre caméra REC | <img src="exemples/effets/notification.gif" width="150"><br>Notification |
|:---:|:---:|:---:|:---:|:---:|
| <img src="exemples/effets/pastille.gif" width="150"><br>Pastille « on commence » | <img src="exemples/effets/post_it.gif" width="150"><br>Post-it | <img src="exemples/effets/tampon.gif" width="150"><br>Tampon | <img src="exemples/effets/progression.gif" width="150"><br>Barre de progression | <img src="exemples/effets/grille_fin.gif" width="150"><br>Fin « Commente MOT » |


## ReelKit complet

| | Lite (gratuit) | **ReelKit complet** |
|---|:---:|:---:|
| Montage, sous-titres, contrôle qualité | ✓ | ✓ |
| Effets | 10 | **106** |
| Thèmes | 2 | **10** (dont luxe doré, néon, éditorial, magazine…) |
| Animations sans visage (faceless) | — | **31 univers, 52 scènes** |
| Copier le style d'un reel de référence | — | ✓ |
| Vidéo avant / après | — | ✓ |
| Coach contenu, recyclage, publication programmée | — | ✓ |
| Nouveaux effets chaque mois | — | ✓ |

Parmi les effets du ReelKit complet : studio projecteur, pop art avec ton visage, wax, téléphone en verre avec appel, fenêtres d'app qui se remplissent, carte de profil et facture tamponnée, dézoom avec traits de vitesse, lettres qui volent, logiciel de montage derrière toi, page « motion » en relief…

### Un aperçu de ReelKit complet

| <img src="exemples/complet/effet_studio.gif" width="150"><br>Studio projecteur | <img src="exemples/complet/effet_pop_art.gif" width="150"><br>Pop art avec ton visage | <img src="exemples/complet/effet_appel.gif" width="150"><br>Téléphone en verre |
|:---:|:---:|:---:|
| <img src="exemples/complet/effet_montage_rapide.gif" width="150"><br>Montage rapide | <img src="exemples/complet/effet_logiciel.gif" width="150"><br>Logiciel de montage | <img src="exemples/complet/anim_neon.gif" width="150"><br>Animation sans visage |


👉 **Pour obtenir ReelKit complet : écris-moi sur Instagram : [Lady_Prompt · @lady_prompt_ia](https://ig.me/m/lady_prompt_ia)** (message « REELKIT »).

## Licence

ReelKit Lite est gratuit, y compris pour monter les vidéos de tes clients. Les vidéos produites t'appartiennent. La revente ou la redistribution du code est interdite (voir [LICENSE](LICENSE)).

Créé par Frida Esala · Millenium Podcast
