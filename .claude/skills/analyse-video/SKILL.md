---
name: analyse-video
description: "Analyseur et extracteur vidéo automatisé. À utiliser dès que l'utilisateur envoie un lien vidéo (YouTube, TikTok, Instagram, Facebook, X, Vimeo…) ou demande d'analyser / transcrire / décortiquer une vidéo : téléchargement yt-dlp, audio MP3 via ffmpeg, transcription locale via Whisper (faster-whisper), extraction d'images clés, prompts Midjourney/Stable Diffusion détaillés et rapport Markdown final."
---

# Analyse vidéo : lien → transcription Whisper → prompts visuels → rapport

Déclencheur : l'utilisateur envoie un lien vidéo. Exécute tout le workflow sans redemander, en réponse en français.

Scripts du skill : `${CLAUDE_SKILL_DIR}/scripts` (dossier `scripts/` à côté de ce SKILL.md, quel que soit l'endroit où le skill est installé). Avant les commandes : `SK="${CLAUDE_SKILL_DIR}/scripts"`.

## 0. Préparation

- Dossier de travail : `./analyses-video/<AAAA-MM-JJ>_<slug-du-titre>/` dans le répertoire courant (créé après avoir lu le titre).
- Vérifier les outils, installer seulement ce qui manque :
  - `python -m yt_dlp --version` sinon `python -m pip install -U yt-dlp`
  - `ffmpeg -version` sinon, selon le système :
    - Windows : `winget install Gyan.FFmpeg` (puis rouvrir le terminal pour que `ffmpeg` soit trouvé)
    - Mac : `brew install ffmpeg` (Homebrew requis : https://brew.sh)
    - Linux / session cloud : `sudo apt-get update && sudo apt-get install -y ffmpeg` (sans `sudo` si on est déjà root)
    - Sans droits d'administrateur : le signaler à l'utilisateur plutôt que de bricoler une installation
  - `python -c "import faster_whisper"` sinon `python -m pip install faster-whisper` (le modèle, ~500 Mo pour `small`, se télécharge depuis huggingface.co au premier lancement puis reste en cache)
- Sur Mac et Linux, `python` peut ne pas exister : utiliser `python3` à la place dans toutes les commandes.

## 1. Téléchargement et audio

```bash
python -m yt_dlp --dump-json --no-playlist "<URL>" > info.json   # titre, auteur, durée, date, vues
python -m yt_dlp --no-playlist -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b" --merge-output-format mp4 -o "video.mp4" "<URL>"
ffmpeg -y -i video.mp4 -vn -ac 1 -ar 22050 -b:a 64k audio.mp3
```

- Si yt-dlp échoue (vidéo privée, connexion requise, géoblocage) : le dire et proposer `--cookies-from-browser chrome` ou que l'utilisateur fournisse le fichier. Ne jamais saisir d'identifiants soi-même.
- Si l'audio dépasse ~30 min, prévenir que la transcription sur processeur (sans carte graphique) prend du temps.

## 2. Transcription via Whisper (en local)

```bash
PYTHONIOENCODING=utf-8 python "$SK/whisper_transcribe.py" audio.mp3 . --lang <code>
```

- `--lang` : code langue ISO (`fr`, `en`, `es`, `zh`, `ar`…). Le déduire du titre / de la description dans info.json. Sans `--lang`, Whisper détecte la langue tout seul (moins fiable sur les premières secondes ou les vidéos multilingues). Le malgache (`mg`) est géré mais mal reconnu (peu de données d'entraînement) : utiliser au moins `--model medium` et prévenir l'utilisateur que la transcription sera approximative.
- `--model` : `small` par défaut (bon compromis). `medium` ou `large-v3-turbo` si la qualité est insuffisante (accent fort, bruit, jargon), au prix d'un temps plus long. `tiny`/`base` pour un test rapide.
- Lancer en arrière-plan si la vidéo dépasse ~10 min.
- Sorties : `transcription.txt` (texte brut) et `transcription_horodatee.md` (`**[mm:ss]**` par segment).
- Codes retour : `0` OK ; `4` faster-whisper absent → l'installer (étape 0) puis relancer ; `1` erreur → lire le message (fichier introuvable, FFmpeg absent ou audio illisible, téléchargement du modèle bloqué par le réseau, aucune parole détectée).
- Whisper peut se tromper sur les noms propres, marques et chiffres : relire et signaler les passages douteux dans le rapport au lieu de les corriger en silence.

## 3. Analyse visuelle et prompts

```bash
python "$SK/keyframes.py" video.mp4 frames --every 15 --max 40
```

- Regarder chaque image de `frames/` avec l'outil Read (images nommées `frame_mm-ss.jpg`).
- Regrouper les images en **scènes / plans** distincts (même décor, même cadrage) plutôt que commenter chaque image.
- Pour chaque scène, décrire :
  1. **Personnes** : âge apparent, morphologie, coiffure, vêtements (matières, couleurs), accessoires, expression, posture, gestuelle. Ne pas chercher à identifier qui sont les personnes réelles.
  2. **Décor** : lieu, objets, arrière-plan, palette de couleurs, textures, ambiance.
  3. **Image** : éclairage (direction, dureté, température), angle et hauteur de caméra, focale apparente, profondeur de champ, mouvement, étalonnage, style cinématographique ou référence.
- Écrire pour chaque scène :
  - un **prompt Midjourney** (anglais, descriptif et dense, suivi de paramètres comme `--ar 16:9 --style raw --v 7` ; ratio selon la vidéo, `9:16` pour un format vertical) ;
  - un **prompt Stable Diffusion** (anglais, mots-clés séparés par des virgules) + un **negative prompt**.

## 4. Rapport final

Écrire `rapport.md` dans le dossier de travail, puis l'afficher dans la réponse (version complète si elle est courte, sinon les sections 1, 3 et 4 avec un lien vers le fichier). Structure exacte :

```markdown
# 1. Informations de la vidéo
Titre, auteur/chaîne, plateforme, URL, date de publication, durée, vues/likes si dispo, langue, résolution.

# 2. Transcription textuelle complète (générée par Whisper)
Contenu de transcription_horodatee.md, sans modification.

# 3. Résumé des idées clés de la transcription
Résumé en 3–5 phrases, puis idées clés en puces, citations marquantes avec horodatage, appels à l'action éventuels.

# 4. Éléments visuels et prompts
## Scène 1 (00:00–00:45) : <titre court>
![](frames/frame_00-01.jpg)
**Personnes** … **Décor** … **Lumière & caméra** …
**Prompt Midjourney :** ```…```
**Prompt Stable Diffusion :** ```…```  **Negative :** ```…```
(une sous-section par scène)
## Style global de la vidéo
Synthèse + un prompt « maître » reproduisant l'esthétique générale.
```

Terminer par un lien cliquable vers `rapport.md`. Garder `video.mp4`, `audio.mp3` et `frames/` sauf demande contraire.
