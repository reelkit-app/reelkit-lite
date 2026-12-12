# ReelKit Lite — instructions pour Claude

## « setup » / « installe ReelKit Lite »
Quand l'utilisateur colle « setup https://github.com/reelkit-app/reelkit-lite » ou demande d'installer ReelKit Lite :

1. Si ce dépôt n'est pas déjà sur sa machine : `git clone https://github.com/reelkit-app/reelkit-lite ~/reelkit-lite`
2. Lance `bash ~/reelkit-lite/scripts/installer.sh` (ffmpeg, cairo, Python, transcription). C'est sans danger à relancer. Explique en une phrase ce qui s'installe ; ne demande pas à l'utilisateur de taper les commandes lui-même.
3. Dans Claude Code, propose aussi d'ajouter le plugin pour avoir les skills partout :
   `/plugin marketplace add reelkit-app/reelkit-lite` puis `/plugin install reelkit-lite@reelkit-app`
4. Termine par `~/reelkit-lite/bin/reelkit verifier`, puis propose de monter une première vidéo (skill `creer-reel`).

## Utiliser
Les skills sont dans `skills/` : `creer-reel` (montage), `controle-qualite`, `legendes`, `accroches`.
Le moteur est `bin/reelkit`.
