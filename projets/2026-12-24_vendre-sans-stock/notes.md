# Notes : vendre sans stock
Script à valider.

## Pourquoi ce sujet
- « Vendre un produit sans l'avoir chez toi » (28 octobre) : 104 903 vues, 5,7 % d'enregistrements, meilleure vidéo du compte.
- Angle nouveau : qui paie le fournisseur quand on n'a pas de stock ? Le client paie en premier.
- Répond aussi au commentaire le plus aimé parmi les 10 lus : « comment on trouve un fournisseur ».

## Chiffres
- 8 €, 25 € et 17 € sont inventés : à marquer « exemple » à l'image.

## Version 2 (30 décembre, ton positif et nouveau style)
- Demande : faire cette vidéo dans le style rouge, noir et blanc de `projets/2026-12-30_essai-style-rouge/`, avec le personnage dessiné.
- Accroche changée : « Tu peux vendre un produit avant de l'acheter. » L'ancienne commençait par une plainte. AliExpress est retiré.
- Produit changé : corde à sauter au lieu de la ceinture de course. Facile à reconnaître en 3D, légère, et en phase avec les résolutions de janvier.
- Exemple inventé : 8 €, 25 € et 17 €, à marquer « exemple » à l'image. Les taxes sont citées (oubli relevé dans la vidéo « dropshipping et formation »).
- Boucle : « réponds-lui… » s'enchaîne sur « Tu peux vendre un produit avant de l'acheter. »
- Étapes : script validé, voix, 5 premières secondes animées à montrer, puis la vidéo entière.
- Voix : « Claudio Voice », modèle v4, deux prises (66,1 s et 65,6 s), 30 décembre. **Prise 1 gardée.**

## Moteur « rouge, noir et blanc » (nouveau, réutilisable)
- `page/film.html` (fonds et textes, un mot = un repère `data-m`), `page/film.css`, `page/film.js` (passages, objets, sons), `page/scene3d.js` (objets 3D : corde à sauter, téléphone, pièces, étagère et cartons), `page/perso.*` (personnage repris du style papier, en noir et blanc).
- Assembler : `python3 scripts/construire-page.py` ; après un changement d'objet 3D : `python3 scripts/construire-page.py --3d DOSSIER` (DOSSIER contient `node_modules` : `npm i three@0.188.0 esbuild`).
- Passages : `glisse` (vers la gauche), `monte` (vers le haut), `rond` (tout est aspiré, puis un rond rouge s'ouvre). Flou de vitesse pendant le passage.
- Filmer un morceau : `node scripts/render.js --from 0 --to 6.72 --out essai.mp4`. Environ 6 à 7 images par seconde, donc 10 minutes pour la vidéo entière.
- Essai des premières secondes (0 à 6,7 s, jusqu'à « vendre sans stock ») envoyé le 30 décembre, à valider avant la suite.
