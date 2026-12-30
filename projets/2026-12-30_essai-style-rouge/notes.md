# Essai de style : rouge, noir et blanc cassé

- Demande : s'inspirer du montage de https://vt.tiktok.com/YSJFNCt1kg/ (@yass.views) pour une prochaine vidéo. On reprend la technique, pas ses scènes.
- À reprendre : texte mot par mot (flou puis net), mot fort en gras ou en rouge, rond rouge derrière la personne, mot géant très pâle au fond, objets qui tournent, passages rapides avec flou.
- `scene.js` : six objets 3D (globe, pièces, colis, téléphone, clé, chronomètre), nets à toute taille et qui peuvent tourner. `rend.js` les photographie, `style.html` et `sh.js` composent les quatre images d'essai.
- Outils : three.js (licence MIT) et world-atlas (licence ISC) pour les continents. Installation : `npm i three@0.188.0 world-atlas topojson-client d3-geo esbuild`, puis `npx esbuild scene.js --bundle --outfile=scene.min.js --loader:.json=json`.
- Les images du personnage viennent de `assets/thumb-perso.png` des projets précédents (à copier en `per1.png`), les lettres de `assets/fonts`.
- Autres sources vérifiées : pack 3D de Microsoft (`@lobehub/fluent-emoji-3d`, licence MIT, 256 points : trop petit en grand) ; Poly Haven (CC0) ; Unsplash et Pexels (usage commercial permis, prudence avec les visages et les marques).
- À choisir : personnage dessiné en noir et blanc, ou Claudio filmé.
