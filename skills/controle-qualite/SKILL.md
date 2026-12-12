---
name: controle-qualite
description: Contrôle qualité d'un reel rendu par ReelKit : format, volume, écrans noirs, zone sûre Instagram/TikTok, chevauchements, lisibilité, puis vérification visuelle des images. À utiliser après chaque rendu, ou quand on demande « vérifie le reel », « QA » ou « check the video ».
---

# Contrôle qualité

1. Lance `RK qa <projet>` (le moteur `RK` est `bin/reelkit` à la racine du plugin). Le rapport est écrit dans `out/qa.json`, avec un `statut` : `OK`, `A_VERIFIER` ou `ERREUR`.
2. **Regarde toujours** `out/planche.jpg` (12 images du reel) et chaque image de `out/verif/`, avec l'outil Read. Le rapport ne voit pas tout. Vérifie que :
   - aucun texte ne cache les yeux ou la bouche ;
   - les textes sont lisibles (contraste suffisant sur le fond) ;
   - rien n'est coupé sur les bords ;
   - le cadrage garde la tête entière, y compris pendant les zooms ;
   - l'orthographe est bonne.
3. Corrige dans le storyboard, puis relance le rendu :

| Problème | Correction |
|---|---|
| Sous-titre sur 3 lignes | baisser `sous_titres.mots_par_bloc` ou `taille` |
| Graphique hors zone sûre | `position` plus proche de 0,45, ou `taille` plus petite |
| Graphiques superposés | décaler `debut`/`fin` : un seul à la fois |
| Graphique qui touche les sous-titres | graphique en `haut`, ou sous-titres en `milieu` pendant ce passage |
| Texte sur le visage | changer `position`, ou passer le média en `fenetre` plus haut (`y`) |
| Volume hors -17…-11 LUFS | vérifier la source ; baisser `musique.volume` ou `sons_reglages.volume` |
| Écran noir | vérifier `decoupe.retirer`, `debut` et `fin` |
| Zoom qui coupe la tête | baisser `echelle` ou `montage.zoom_coupes` |
| Mot mal transcrit | corriger `mots.json`, puis `decouper` et `rendre` |

4. Ne livre que si le statut est `OK`, ou si chaque alerte restante a été examinée et peut être ignorée. Dans ce cas, dis lesquelles en une ligne.
