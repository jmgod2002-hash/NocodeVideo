# Notes : vendre sans stock
Script, voix (prise 1) et vidéo v1 validés. Miniature v1 et légende envoyées le 30 décembre.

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
- `scripts/construire-page.py` : la liste des scènes, les passages et tous les textes (un mot = un mot de la voix, calé tout seul). `page/film.css`, `page/film.js` (mouvements, écrans, sons, jeu du personnage), `page/scene3d.js` (24 objets 3D), `page/perso.*` (personnage repris du style papier, en noir et blanc).
- Assembler : `python3 scripts/construire-page.py` ; après un changement d'objet 3D : `python3 scripts/construire-page.py --3d DOSSIER` (DOSSIER contient `node_modules` : `npm i three@0.188.0 esbuild topojson-client d3-geo world-atlas`).
- `page/chiffres.json` : contours des chiffres 1, 2, 3 de la police Inter 800 (licence OFL), pour les chiffres en 3D.
- Passages : `glisse` (vers la gauche), `monte` (vers le haut), `zoom` (vers les chiffres 1, 2, 3), `rond` (tout est aspiré, puis un rond rouge s'ouvre). Flou de vitesse pendant le passage.
- Planches rapides : `node scripts/planches.js nom=t1,t2,t3` → `sortie/planches/nom.jpg` (12 images en 10 secondes environ, plusieurs planches en même temps).
- Film entier : `node scripts/render.js --out vendre-sans-stock-v1.mp4` (10 minutes environ).
- Un objet qui attend son entrée doit avoir une taille de 0, sinon il dépasse en bas de l'image ou apparaît dans la scène d'avant pendant un passage.

## Vidéo v1 (30 décembre)
- 66,4 secondes, 30 scènes, une image nouvelle toutes les 2 secondes environ. Le personnage est là au début, au parcours, au « secret », au service client, à « une pour toi » et à la fin.
- « exemple » affiché avec les 8 €, 25 € et 17 €. Les messages de Marc (« Où est mon colis ? », « Il arrive jeudi ! ») sont inventés pour l'histoire.
- La dernière image est la même que la première, sans texte.
- Contrôles : 1080 × 1920, 60 images par seconde, −14,5 LUFS, crête −1,4 dB, aucune image figée, première et dernière images identiques à l’œil (écart 0,4 sur 255).
- Miniature : `node scripts/miniature.js v1 wow repos` (détoure le personnage, photographie l'étagère 3D vide, puis `thumb-v1-tiktok.html`).

## Vidéo v2 et miniature v2 (30 décembre) : à publier, à la place des v1
- Défaut de la v1 : les sourcils du personnage étaient invisibles. Cause : les scènes et les sourcils avaient le même nom de classe (`.sc`). Corrigé dans `page/film.css` (`.sc[data-s]`).
- Contrôles v2 : 66,4 s, 60 images par seconde, −14,5 LUFS, crête −1,4 dB, aucune image figée, boucle bonne.
