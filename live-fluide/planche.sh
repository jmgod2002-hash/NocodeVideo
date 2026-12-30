cd "$(dirname "$0")"; T=${1:-1,6.4,8.5}; IFS=, read a b c <<< "$T"
for p in 1-accueil 2-decompte 3-cadre-pc 4-pause; do rm -f sortie/$p/s-*; PAGE=$p.html node render.js --stills $T & done; [ -d sortie/chiffres ] && [ -z "$2" ] || node chiffres.js 300 images & wait
cd sortie; i=0; for f in 2-decompte/s-*.png; do n=(0053 0293 0300); ffmpeg -v error -y -i $f -i chiffres/${n[$i]}.png -filter_complex overlay=0:540 o.png && mv o.png $f; i=$((i+1)); done
for p in 1-accueil 2-decompte 3-cadre-pc 4-pause; do ffmpeg -v error -y -pattern_type glob -i "$p/s-*.png" -vf scale=420:-1,tile=3x1 $p.png; done; ffmpeg -v error -y -i 1-accueil.png -i 2-decompte.png -i 3-cadre-pc.png -i 4-pause.png -filter_complex "[0][1]hstack[a];[2][3]hstack[b];[a][b]vstack" planche.png
