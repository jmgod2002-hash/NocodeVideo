# Refait les quatre vidéos et l'image du cadre : bash tout.sh
set -e; cd "$(dirname "$0")"; mkdir -p sortie; python3 musique.py sortie/musique.wav
PAGE=1-accueil.html SON=sortie/musique.wav node render.js 1-accueil.mp4
PAGE=4-pause.html SON=sortie/musique.wav node render.js 4-pause.mp4
PAGE=3-cadre-pc.html node render.js 3-cadre-pc.mp4
PAGE=2-decompte.html node render.js sortie/fond-decompte.mp4
node image.js; node chiffres.js 300
