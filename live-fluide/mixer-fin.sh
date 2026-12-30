# Voix calée à 0,15 s + musique basse et constante (la boucle reste sans coupure) → sortie/son-fin.wav
cd "$(dirname "$0")"; python3 musique.py sortie/musique-fin.wav 37.6 16
ffmpeg -v error -y -i voix/voix-fin.mp3 -i sortie/musique-fin.wav -filter_complex "[0]aresample=48000,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=140:makeup=2,adelay=150:all=1,aformat=channel_layouts=stereo,apad[v];[1]volume=${M:--14}dB[m];[v][m]amix=inputs=2:normalize=0:duration=shortest[a]" -map "[a]" -t 37.6 -ar 48000 sortie/son-fin.wav
