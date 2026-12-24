---
name: video-papier
description: Vidéo verticale TikTok et Instagram Reels, style papier avec présentateur dessiné, pour info, mindset ou vente. Aussi pour retoucher ce personnage, ces vidéos ou leur miniature. Pas pour du filmé.
---

# Vidéo « papier + présentateur »

**Objectif :** une vidéo que l'on comprend sans le son, que l'on regarde jusqu'au bout et que l'on a envie d'envoyer.

## 1. Règles de travail

- Répondre en français simple, en listes courtes. Tutoyer. Ne pas flatter. Dire franchement quand une idée ne marche pas.
- **TikTok et Instagram Reels.** Une seule vidéo 1080×1920, une seule miniature et une seule légende pour les deux. Rien pour YouTube ni Shorts.
- **Livrer seulement ce qui est demandé.** L'utilisateur veut un résultat clair, pas un tas de fichiers.
  - Il parle du personnage : envoyer le personnage, sans refaire de vidéo.
  - Il parle du script : envoyer le script.
  - Pas de .zip, sauf s'il le demande.
- **Avancer sans demander de permission, sauf à trois arrêts :**
  1. attendre l'accord sur le script, car la voix en dépend ;
  2. attendre le MP3 de la voix ;
  3. attendre les corrections ou l'accord sur la vidéo v1.
- **« C'est bon » ne lance la livraison finale que si une vidéo complète a déjà été envoyée.** Dit plus tôt, il veut seulement dire : étape suivante.
- **Avant ce « c'est bon » final**, ne donner ni titre, ni description, ni hashtags, ni miniature, sauf s'il les demande. Montrer les images de contrôle, la vidéo et ce qui a changé.
- **Ne jamais écraser une version livrée.** Chaque correction donne v2, v3… Avant de corriger, copier la page dans `versions/index-v1.html` (puis v2…).
- Ne jamais inventer de source ni de chiffre. Ne jamais publier soi-même sur un réseau social.

## 2. Les dossiers

Un projet par vidéo, nommé `AAAA-MM-JJ_sujet` :

| Dossier ou fichier | Contenu |
|---|---|
| `index.html` | toute la vidéo : décors, présentateur, textes, animation GSAP |
| `script/` | `script-final.txt` (texte propre), `script-tags.txt` (texte ElevenLabs) |
| `Audio/` | `voix-final.mp3`, puis `words-final.json`, `words-final.js`, `env-final.js` |
| `SFX/` | les effets sonores `syn-….mp3` |
| `Rush/` | les images d'origine, jamais modifiées |
| `B Roll/` | les images détourées, utilisées dans la page |
| `assets/` | polices, GSAP, `thumb-perso.png`, et `emoji/` pour les emoji en PNG |
| `scripts/` | voix, rendu, mixage, miniature, `personnage.svg` |
| `sortie/` | images de contrôle et fichiers temporaires |
| `versions/` | les anciennes pages |
| `notes.md` | sources des chiffres et des lois, raison de chaque changement de décor, scène signature |

- La vidéo finale sort dans `SORTIES/AAAA-MM-JJ_sujet/`, **deux niveaux au-dessus du projet**.
- `historique.md` est à côté des projets, avec une ligne par vidéo. Colonnes : date, sujet, cible, type d'accroche, accroche, scène signature, tenues, décors, puis pour la miniature : concept, pose, expression, mise en page, taille du personnage, couleur dominante. **Le lire avant d'écrire un script et avant de créer une miniature.** S'il manque, demander ce qui a déjà servi, puis le créer.
- **Point de départ : `template/`**, dans le dossier de ce skill. C'est une vidéo terminée (« vendre des sites », 58 s) qui marche telle quelle : elle sert d'exemple et de base.
  1. Copier `template/` dans un nouveau projet. Ne jamais travailler dans le dossier du skill.
  2. Lire `index.html` en entier avant de le changer, surtout les outils et les scènes commentées.
  3. Garder les outils, les décors, le présentateur, `SFX/`, `assets/` et `scripts/`.
  4. Remplacer le contenu de `Audio/`, `script/` et `B Roll/`, puis les textes et les scènes. Il ne doit rien rester de l'exemple.
  5. Créer `Rush/`, `sortie/`, `versions/` et `assets/emoji/`.
  6. **L'exemple est plus ancien que les règles ci-dessous.** Reprendre ses outils, pas ses choix : son image 0 n'a pas de titre, il fait 58 s, et il change souvent de décor et utilise trop `pointe`.

## 3. Le personnage

- **Un seul dessin de référence : `scripts/personnage.svg`** (dans `template/`). Le studio et toutes les vidéos l'utilisent.
- **Le studio, `studio/personnage-v6.html`**, s'ouvre dans Chrome : il sert à composer une image fixe avec le personnage et à l'exporter en PNG.
- **Ne jamais créer un autre personnage.** Son dessin ne change que si l'utilisateur le demande.
- **Pour changer son dessin :**
  1. modifier `personnage.svg` ;
  2. vérifier les 4 poses avec les 5 tenues côte à côte, plus le bras au milieu de son mouvement ;
  3. le remettre partout avec `python scripts/corriger-perso.py page1.html page2.html`, studio compris. Le script garde la tenue et la couleur de chaque page ;
  4. ne jamais corriger un seul fichier : les versions se mettraient à diverger.
- **Cohérence des bras, à contrôler à chaque retouche :**
  - polo, chemise et t-shirt : manches courtes et avant-bras nus, dans toutes les poses ;
  - sweat et veste : manches longues, dans toutes les poses ;
  - manches à la même hauteur des deux côtés, avant-bras de même épaisseur, mains de même taille ;
  - aucun trou à l'épaule quand le bras se lève ;
  - en miroir : le « ? » à l'endroit et l'ombre à droite.
- **Réglages :**
  - poses : `pointe`, `salue`, `croise`, `repos` ;
  - tenues (`data-tenue`) : `polo`, `chemise`, `tshirt`, `sweat`, `veste`, avec la couleur `--sweat` ;
  - options : `data-lunettes`, `data-montre`, `data-bandeau`, `data-casque`, `data-pin`, `data-barbe`, `data-moustache` ;
  - expressions en vidéo : `neutre`, `parle`, `insiste`, `sceptique`, `surpris`, `content`, `inquiet`, `malin`, `question`, `determine`, `refus`, `wow`.
- **En vidéo, il est calculé image par image** (bouche, regard, respiration, clignements). Les animations CSS du dessin y sont coupées : ne pas les réactiver.
- **Son jeu suit le sens de la phrase :**

  | La phrase parle de | Expression |
  |---|---|
  | problème | `inquiet` |
  | doute | `sceptique` ou `question` |
  | erreur | `refus` |
  | chiffre fort | `surpris` ou `wow` |
  | conseil | `determine` ou `insiste` |
  | astuce | `malin` |
  | résultat | `content` |

  - `wow` : 2 fois maximum par vidéo.
  - `pointe` : seulement s'il montre quelque chose à l'écran.
  - `salue` : surtout pour l'appel à l'action.
  - Le reste du temps : alterner `croise` et `repos`.
  - Jamais la même pose plus de 2 phrases de suite.
  - Il regarde l'élément dont il parle (`LOOK`).
- Tenue de départ différente à chaque vidéo. Il peut se changer en cours de route avec `FLIP`, mais doit reprendre sa tenue de départ avant la boucle.

## 4. Le public et le script

### Le public : Europe francophone

- **Cible :** la France d'abord, puis la Belgique et la Suisse.
- **Langue :** français courant de France, simple, sans argot.
- **Prix :** en euros seulement.
- **Situations du quotidien européen :** artisan sans site, avis Google, rendez-vous en ligne, factures, manque de temps, logement, salaire.
- Lieux, objets, enseignes et téléphones crédibles en Europe.
- **Chiffres et lois :** une source européenne récente, notée dans `notes.md` avec sa date et son lien. Une règle change d'un pays à l'autre : dire dans la vidéo de quel pays on parle.
- **La preuve avant la promesse :** un exemple, une démonstration ou un résultat réel. Un exemple inventé est présenté comme un exemple. Pas de ton « argent facile ».
- **Vente :** une seule cible par vidéo. Préciser le métier ou le profil visé, le prix et ce que la personne reçoit. S'il manque une de ces informations, la demander avec le script.
- Aucun cliché sur les pays ou leurs habitants.

### L'accroche

- **Proposer 3 accroches de types différents et recommander la meilleure.** Écrire le script avec celle-là.
  - a) erreur courante ;
  - b) question qui dérange ;
  - c) fait surprenant et vérifié ;
  - d) scène vécue ;
  - e) contradiction.
- 12 mots maximum. Ni bonjour, ni présentation.
- Ne pas reprendre le type d'accroche de la vidéo précédente (`historique.md`).

### Le script

- **Longueur :** 200 à 225 mots, soit environ 1 min 07 à 1 min 15 avec la voix habituelle (3 mots par seconde).
- **Style :** phrases courtes, une idée par phrase, du vécu, des questions, des phrases d'un mot.
- **Ordre :**
  1. l'accroche ;
  2. une situation vécue ;
  3. le vrai problème ;
  4. vers le milieu, **une relance** : question, surprise ou retournement ;
  5. 3 actions concrètes, **faisables le jour même**. Pour une vente : la preuve, puis l'offre ;
  6. la limite ou la réassurance (« mais attention… ») ;
  7. **un seul appel à l'action** : « envoie-la à quelqu'un qui… » pour une info, ou celui que l'utilisateur choisit pour une vente ;
  8. la phrase de boucle, très courte, qui s'enchaîne sur l'accroche. Exemple : « Parce que… » → « Le restaurant en bas de chez toi n'a pas de site internet. »
- **Tenir la promesse de l'accroche :** ce qu'elle annonce doit être donné dans la vidéo.
- **Pas de promesse absolue :** ni « garanti », ni « riche en 30 jours ». Dire « tu peux ».
- **Livrer les 3 accroches et deux textes, sans long commentaire :**
  - `script-final.txt` : texte propre, orthographe normale, sans balises ;
  - `script-tags.txt` : une balise d'intention par paragraphe (`[confident]`, `[calm]`, `[serious]`, `[warm]`, `[excited]`, `[knowing]`) et `[short pause]` pour les silences.
- **Voix ElevenLabs :**
  - rappeler de choisir Eleven v3 ou v4. Les anciens modèles lisent les balises à voix haute ;
  - écrire en lettres les nombres et les prix (« 900 € » → « neuf cents euros »), et comme ils sonnent les mots mal lus, seulement dans `script-tags.txt`.

## 5. Caler la voix

L'utilisateur donne le MP3 : le copier en `Audio/voix-final.mp3`. Puis, depuis le dossier du projet :

1. `python scripts/transcribe.py final base "mots, rares, du, script"` : trouve le temps de chaque mot. Trop d'erreurs : `medium` à la place de `base`.
2. `python scripts/align.py final` : recale le texte exact et affiche `numéro|temps|mot`.
3. `python scripts/envelope.py final` : mesure le volume. **Sans cette étape, la bouche ne suit pas la voix.**

- `transcribe.py` télécharge un modèle au premier lancement. Si c'est bloqué (fréquent dans l'espace en ligne de Claude), demander à l'utilisateur de le lancer chez lui, ou prendre un autre outil qui donne le temps de chaque mot, au même format. Ne jamais inventer les temps.
- La durée se règle seule : `DURATION = VOICE_END + 0,3 s`.

## 6. Le style

- **Couleurs :** papier `#F1EEE8`, encre `#141414`, gris `#6B675F`, rouge `#E0402A` (accent), jaune `#F6C21C`, bleu `#7CC8F2`, vert `#2FA36B` pour ce qui est positif.
- **Polices :** Inter 800 pour les titres, Instrument Serif italique rouge (`.it`) pour le mot fort, police mono (`.tag`) pour les étiquettes `// comme ça`.
- **Briques :** `.ink` (carte à ombre en points), `.pill` (pastille), `.stamp` (tampon), `.k` (mot surligné), `.bigw` (très gros texte), `.st` (titre), icônes `<use href="#i-nom"/>` déjà dans la page.
- **Décors :**
  - `#bg1` papier à points : par défaut ;
  - `#bg2` quadrillé vert : méthode ou chiffres ;
  - `#bg3` bureau : travail ou situation vécue ;
  - `#bg4` sombre : danger ou erreur grave.
  - Changer seulement si le sujet, l'émotion ou l'explication change. **En cas de doute, ne pas changer.** Noter la raison de chaque changement dans `notes.md`.
- **Une scène signature nouvelle à chaque vidéo**, liée au sujet : c'est le moment le plus fort. Exemple : un site qui se monte bloc par bloc jusqu'au tampon « EN LIGNE ».
- **Zones de l'écran (1080×1920), communes à TikTok et Reels :**
  - **y 270 à 1200 : les textes et les images importantes** ;
  - entre y 640 et 1200, rester à gauche de x 930, à cause des boutons ;
  - de y 1230 à 1660 environ : le visage du présentateur. Rien ne passe dessus ;
  - sous y 1440 : aucun texte et aucun objet important. Le bas du visage y descend quand même : c'est la seule exception, et c'est pour ça que la légende doit tenir en une ligne ou deux.

### Emoji

- Style Apple, choisis sur https://emojipedia.org/fr/apple.
- Toujours des images PNG dans `assets/emoji/`, jamais un emoji tapé en texte : il changerait d'aspect selon l'ordinateur.
- **L'utilisateur fournit les images.** Dès l'accord sur le script, lui donner la liste exacte à préparer. S'il en manque une, la demander.
- 1 par idée, 5 à 8 par vidéo, seulement s'il renforce le mot dit. Jamais à la place de la scène signature.
- Les dessins d'Apple appartiennent à Apple, qui ne propose pas de licence publique. Le rappeler en une ligne pour une vidéo de vente, et proposer un jeu libre à la place (Fluent Emoji de Microsoft ou Noto Emoji de Google).

### Images d'illustration

- Même style que le personnage : contour noir épais, couleurs plates, fond uni facile à détourer.
- **Contrôler chaque image détourée sur un fond rose vif :** effacer les miettes, les morceaux parasites, les objets en double et les bords rongés. Les générateurs d'images en laissent souvent.
- Réduire à 1200 px de large, et garder l'original dans `Rush/`.

## 7. L'animation

- **Caler sur la voix.** `S("phrase exacte", k)` donne le début du mot n° k, **en comptant à partir de 0**. Accents et ponctuation sont ignorés. Une phrase absente arrête la page avec un message : c'est voulu.
- Déclencher environ 0,05 s avant le mot. Aucune animation avant t = 0,02 s.
- **Ce qu'on voit = ce qu'on entend, au même moment.**
  - Jamais plus d'une seconde d'écran vide pendant que la voix parle.
  - Une seule chose importante à regarder à la fois.
  - Faire sortir l'ancien (`OUT`) avant de faire entrer le suivant.
  - Un texte ne se pose jamais sur un autre élément à lire.
- **Montrer l'idée, pas seulement écrire la phrase :**
  - perte : un objet qui se vide ;
  - progrès : un objet qui se construit ;
  - comparaison : deux objets face à face ;
  - étapes : des éléments qui s'ajoutent.
- **Un changement visible toutes les 2 à 3 secondes :** objet, texte, geste ou caméra. Un changement de décor n'est pas nécessaire pour ça.
- Textes de 2 à 6 mots, avec un seul mot fort.
- Zooms (`PUNCH`, `CAMF`) et tampons (`STAMP`) réservés aux moments forts.
- Supprimer toute animation qui n'aide ni à comprendre ni à garder l'attention.

| Outil | Effet |
|---|---|
| `IN(sel, t, {x, y, s, b})`, `POP(sel, t)` | entrée, avec un léger rebond |
| `OUT(sel, t, d)` | sortie |
| `STAMP(sel, t, angle)` | tampon qui frappe pile à `t` |
| `HL(id, t)`, `PULSE(sel, t, s)` | mot surligné, petit battement |
| `TYPE(id, texte, t, d)`, `ROLLF(…)` | texte tapé, compteur |
| `SFX(nom, t, gain)` | son, de -17 à -26 dB, nom sans `syn-` |
| `ACT(t, expression, pose)` | jeu du présentateur, à chaque phrase |
| `LOOK(t, x, y)` | direction du regard, souvent vers le texte |
| `NODS.push(t)`, `SHK.push(t)` | oui, non de la tête |
| `CAM(t, {s, x, y, rx, ry, d})`, `CAMF(t, s, y)` | caméra, gros plan |
| `PUNCH(t, fin)`, `PUNCH_BAS(t, fin)` | coup de zoom ; `PUNCH_BAS` quand une image est juste au-dessus de sa tête |
| `WIPE(id, t)`, `UNWIPE(id, t)` | changer de décor |
| `FLIP(t, tenue, couleur)` | changer de tenue |

- Sons les plus utiles : `pop`, `uipop`, `ding0` à `ding2`, `stamp`, `error`, `kaching`, `coins`, `notif`, `keys`, `shutter`, `whoosh-in`, `whoosh-out`, `shimmer`. La liste complète est dans `SFX/`. Pas de musique, sauf demande.
- **La boucle.** La dernière image doit ressembler à la première :
  - **dès l'image 0, on voit l'objet principal, le titre et une expression forte.** Tout est déjà en place (`SHOW0`), sans animation d'entrée. L'expression et la pose de départ se règlent avec `INIT_EXPR` et `INIT_POSE` ;
  - pendant la phrase de boucle, tout revient au départ : décor, titre, objets, tenue, expression, pose, caméra et barre de progression vidée ;
  - les mouvements continus utilisent `PER(période)`.

### Pièges connus

- **Pas de rebond sur un flou.** Le rebond rend le flou négatif, Chrome le refuse et l'élément reste flou. Le flou a sa propre courbe (`NET`).
- Une caméra qui descend (`y` positif) pousse le présentateur hors du cadre. Vérifier la scène d'un changement de tenue.
- `window.__seek` ne renvoie rien et garde `Math.max(t, 0.001)`, sinon la boucle saute.
- Aucune animation CSS ni `setTimeout` dans la scène : tout passe par la timeline.
- `.pill` et `.ctr` sont centrés : leur `left` est leur milieu.
- Sous Windows, fermer le dossier `sortie/stills` avant de relancer les images de contrôle.

## 8. Contrôler et rendre

`npm i puppeteer-core` dans un dossier parent des projets suffit. Il faut aussi Chrome, FFmpeg et Python avec `numpy`.

1. **Images de contrôle :** `node scripts/render.js --stills 0,2.6,4.7,…` puis ouvrir `sortie/stills/planche.jpg`. Prendre une image par phrase, et une juste après chaque changement de scène. Vérifier que :
   - l'image correspond à ce que dit la voix ;
   - rien n'est vide, coupé, flou, superposé ou dans une zone cachée ;
   - les bras sont cohérents (section 3).
2. **Boucle :** comparer l'image `0` et l'image `DURATION - 0.01`. Elles doivent paraître identiques.
3. **Rendu :** `node scripts/render.js --out sujet-v1.mp4`. Compter 4 à 5 minutes pour une minute de vidéo. S'il affiche `ÉCHEC`, corriger avant de continuer. Aperçu rapide : `--mute --from 0 --to 10`.
4. **Fichier final :** regarder une planche tirée du MP4, puis le son avec `ffmpeg -hide_banner -i X.mp4 -af ebur128=peak=true -f null -`. Attendu : `I` proche de -14 LUFS, `Peak` sous -1 dBFS.

### Contrôle avant envoi

Répondre à chaque question en regardant les images. Si une réponse est non, corriger avant de livrer.

- Comprend-on le sujet dès l'image 0, sans le son ?
- Chaque image correspond-elle à la phrase dite ?
- Chaque changement de décor a-t-il une raison notée ?
- Les poses et les expressions varient-elles ?
- Tout est-il dans les zones visibles de TikTok et de Reels ?
- Un Français, un Belge et un Suisse comprennent-ils chaque exemple ?
- L'image de fin s'enchaîne-t-elle avec l'image 0 ?

## 9. Après « c'est bon » sur la vidéo

Livrer d'un coup, sans question :

- **La vidéo.**
- **La miniature 1080×1920**, la même pour TikTok et Reels :
  1. lire `historique.md` ;
  2. écrire 3 concepts d'une ligne chacun et choisir soi-même le plus clair, sans attendre de réponse. Montrer les 3 lignes à la livraison ;
  3. adapter `thumb-v1-tiktok.html`, puis lancer `node scripts/thumbs-perso.js <expression> <pose> -v1`. Le présentateur porte sa tenue de départ ;
  4. la réduire à 200 px de large (`ffmpeg -y -i miniature.png -vf scale=200:-1 sortie/miniature-200.png`) et la regarder. Si le titre ne se lit pas, la refaire.
  - **Titre :** 3 à 6 mots, un mot en rouge. Il complète l'accroche sans la répéter.
  - **Un seul objet fort**, lié au sujet.
  - **Cadre :** titre et visage entre y 240 et 1680, car les grilles des profils recadrent le haut et le bas. Mieux : le titre entre y 290 et 1250, pour rester lisible aussi dans le fil Instagram. Rien d'important en bas à gauche.
  - **Pose et expression :** pas de choix par défaut. Pose différente des 2 dernières miniatures, et duo pose + expression différent des 10 dernières.
  - **Changer aussi** la mise en page, la taille du personnage et la couleur dominante.
- **La légende**, dans `publication.md`, la même pour les deux réseaux : une à deux lignes et 3 à 5 hashtags.
- **Un rappel d'une ligne :** activer l'étiquette « contenu généré par IA » sur les deux réseaux. Instagram l'exige pour un reel raconté par une voix IA réaliste, même si l'image est un dessin. Sans elle, la vidéo n'est plus recommandée aux non-abonnés.
- Ajouter la ligne complète de la vidéo dans `historique.md`, miniature comprise.
