# Vidéo de fin : bash fin.sh
cd "$(dirname "$0")"; bash mixer-fin.sh; GAIN=2 PAGE=5-fin.html SON=sortie/son-fin.wav node render.js 5-fin.mp4
