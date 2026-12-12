# Référence du storyboard ReelKit Lite

Fichier : `<projet>/storyboard.json`. Tous les temps sont en secondes, **sur la timeline montée** (après suppression des blancs : voir `transcription_montage.txt`). Seule exception : les champs de `decoupe`, qui sont en temps source.

```json
{
  "source": "/chemin/rush.mp4",
  "langue": "fr",
  "theme": "impact",
  "nom_sortie": "reel",

  "decoupe": {
    "supprimer_silences": true,
    "silence_max": 0.35,
    "marge": 0.08,
    "retirer": [[12.4, 15.0]],
    "debut": null, "fin": null
  },
  "recadrage": {"mode": "auto"},

  "sous_titres": {
    "activer": true,
    "animation": "pop",
    "mots_par_bloc": 3,
    "position": "bas",
    "mots_cles": ["argent", "IA"],
    "taille": 100, "couleur_active": "#FFD43B", "majuscules": true
  },

  "montage": {"zoom_coupes": 1.12, "transition_coupes": "flash", "toutes_les_n_coupes": 3},

  "zooms": [
    {"debut": 4.2, "fin": 6.0, "echelle": 1.3, "type": "punch"},
    {"debut": 10.0, "fin": 16.0, "echelle": 1.15, "type": "lent"}
  ],
  "transitions": [{"t": 8.5, "type": "secousse"}],

  "graphiques": [
    {"type": "accroche", "texte": "3 erreurs qui tuent tes reels", "debut": 0.1, "fin": 2.8},
    {"type": "encart", "titre": "Frida Esala", "sous_titre": "Fondatrice", "debut": 3.0, "fin": 7.0},
    {"type": "chiffre", "valeur": 87, "suffixe": " %", "legende": "regardent sans le son", "debut": 9.0, "fin": 12.0},
    {"type": "texte", "texte": "Erreur n°1", "position": "haut", "style": "boite", "debut": 13.0, "fin": 15.0},
    {"type": "liste", "titre": "À retenir", "elements": ["Une idée", "Une accroche", "Un appel"], "debut": 30, "fin": 36},
    {"type": "cta", "texte": "Abonne-toi", "debut": 52.0, "fin": 56.0},
    {"type": "progression"}
  ],

  "medias": [
    {"fichier": "photo.jpg", "debut": 18.0, "fin": 22.0, "mode": "fenetre", "mouvement": "avant"},
    {"fichier": "broll.mp4", "debut": 25.0, "fin": 28.0, "mode": "plein", "depart": 3.0}
  ],

  "effets": [
    {"type": "texte_derriere", "texte": "Zéro excuse", "debut": 0.2, "fin": 4.5},
    {"type": "viseur", "etapes": [8.0, 12.0], "debut": 5.0, "fin": 15.0},
    {"type": "notification", "app": "Mon appli", "etiquette": "maintenant", "message": "Ta vidéo est prête", "debut": 16, "fin": 18},
    {"type": "grille_fin", "texte": "Commente « REEL »", "sous_texte": "et reçois le guide", "debut": 52, "fin": 56}
  ],
  "sons": [{"t": 14.0, "type": "ding"}],
  "sons_reglages": {"activer": true, "volume": 0.6},
  "musique": {"fichier": "musique.mp3", "volume": 0.15},
  "etalonnage": {"contraste": 1.05, "saturation": 1.1, "chaleur": 0.05, "vignette": 0.2, "grain": 0.03}
}
```

## Valeurs possibles

| Champ | Valeurs |
|---|---|
| `recadrage.mode` | `auto` (recadre sur le visage), `centre`, `flou` (vidéo horizontale entière sur un fond flouté) |
| `sous_titres.animation` | `pop`, `karaoke` (remplissage), `surlignage`, `boite` (boîte colorée derrière le mot), `apparition` (mot à mot), `simple` |
| `sous_titres.position` | `haut`, `milieu`, `bas`, ou un nombre entre 0 et 1 (fraction de la hauteur) |
| `sous_titres.eviter_visage` | `true` par défaut : un bloc qui couvrirait le visage est déplacé automatiquement, au-dessus ou en dessous |
| `zooms[].type` | `punch` (rapide, avec retour), `lent` (progressif). `"retour": false` pour rester zoomé |
| `transitions[].type` | `flash`, `secousse`, `flou` (panoramique filé), `zoom`, `glissement`, `balayage` (bande de couleur, option `couleur`), `rotation`, `pixel`, `glitch`, `cercle` (iris), `lumiere` (fuite de lumière), `noir` (fondu au noir). Option `duree` |
| `montage.transition_coupes` | `aucune` ou un type de transition, appliqué toutes les `toutes_les_n_coupes` coupes |
| `graphiques[].type` | `accroche`, `texte`, `chiffre`, `encart`, `liste`, `cta`, `progression` |
| `graphiques[].position` | `haut` (0,22), `milieu` (0,45), `bas` (0,62), ou une fraction |
| `texte.style` / `accroche.style` | `boite` (fond de couleur accent), `contour` |
| `texte.police` | `titre`, `corps`, ou le nom d'une police du dossier `fonts/` |
| `chiffre` | `valeur`, `prefixe`, `suffixe`, `decimales`, `depart` (valeur de départ du compteur), `legende` |
| `medias[].mode` | `plein`, `fenetre` (carte arrondie en haut, réglable avec `y` et `hauteur`) |
| `medias[].mouvement` | `avant`, `arriere`, `aucun` (lent zoom sur les photos) |
| `sons[].type` | `whoosh`, `pop`, `ding`, `impact`, `clic` |

## Effets (`effets`)

| Effet | Ce qu'il fait | Champs |
|---|---|---|
| `texte_derriere` | Titre géant **derrière la personne** (détourage automatique). Le titre monte, puis une ligne le tranche et les moitiés s'écartent | `texte`, `fond` (`aucun` ou `carte`), `couleur`, `couleur_fond`, `position` (0,30), `coupe` (true/false), `police`, `taille`, `sur_titre` (petite ligne espacée au-dessus) |
| `titre_anime` | 10 animations de titre : `rebond`, `vague`, `zoom_flou`, `eclat`, `glissement`, `lettre_a_lettre`, `surligneur`, `masque`, `clignotant`, `decoupe` | `texte`, `animation`, `position`, `taille`, `police`, `couleur`, `couleur_accent`, `majuscules` |
| `tampon` | Un tampon encreur s'écrase (« VALIDÉ », « VU », « TOP »), avec secousse | `texte`, `couleur`, `angle`, `x`, `position` |
| `grille_fin` | Écran de fin « Commente MOT » sur une grille de vignettes qui se remplit | `texte`, `sous_texte`, `images` (sinon : vignettes de la vidéo), `cases` (9), `couleur_fond` |
| `legende` | Petite légende en capitales très espacées en haut de l'écran | `texte`, `position` |
| `notification` | Bannière de notification qui descend du haut (icône, app, étiquette, message) | `app`, `etiquette`, `message`, `position` |
| `pastille` | Petite pastille blanche (« on commence ↓ ») qui surgit avec un rebond | `texte`, `fleche`, `x`, `position` |
| `post_it` | Post-it scotchés (titre + petite ligne manuscrite) qui apparaissent l'un après l'autre | `notes` (liste de `{titre, texte, couleur}`, 4 max), `position` |
| `viseur` | Cadre de caméra : coins blancs, « ● REC » qui clignote, compteur « EFFET 01 » qui défile à chaque étape | `etapes` (liste de secondes), `etiquette`, `depart`, `timecode` (compteur 00:00:00:00 à la place), `mise_au_point` (cadre fin sur le visage) |
| `progression` | Pastille sombre « Montage en cours… » avec pourcentage qui monte et barre dorée | `texte`, `depart`, `arrivee`, `position` |

Règles : un seul effet à la fois. Un effet n'est **jamais** en même temps qu'un graphique au même endroit. `texte_derriere` demande une personne bien visible à l'image.

Bruitages automatiques : transitions, accroche, encart, chiffre, éléments de liste, CTA, médias. Pour les couper : `"sons_reglages": {"activer": false}`.

> **ReelKit complet** : 106 effets (studio, pop art, téléphone en verre, fenêtres d'app, réseau social…), 10 thèmes, animations faceless et copie de style d'un reel de référence. Voir le README.

## Polices fournies (licence libre, utilisables commercialement)

Anton, Bebas Neue, Archivo Black, Poppins (Bold, ExtraBold, Black), DM Serif Display (et Italic), Permanent Marker, Space Mono (Regular, Bold).

## Thèmes

impact, minimal (`RK themes` pour la liste). Options : `sous_titres.fond_ligne` (bandeau derrière la ligne) avec `opacite_fond`, `sous_titres.halo`, `sous_titres.italique`, `sous_titres.eviter_visage` (false pour garder les sous-titres à leur place).
