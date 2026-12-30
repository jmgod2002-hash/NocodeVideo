# Photo de profil (30 décembre)
- Personnage dessiné, en couleur, comme dans la majorité des vidéos. Expression : il rit, yeux ouverts, sourcils levés.
- Version conseillée : fond jaune `#F6C21C`, polo rouge, contour blanc. C'est la plus lisible à 48 px, sur fond blanc et sur fond noir. Sur TikTok, le bouton « + » posé sous la photo est rouge : un fond rouge s'y mélange.
- Deuxième choix : fond rouge `#E0201C`, polo noir (couleurs du nouveau style).
- Refaire : `node faire-photo.js` (utilise la page du projet « Vendre sans stock »).

## Version « univers Shopify » (demandée le 30 décembre)
- Verts proches de ceux de Shopify (`#95BF47`, `#5E8E3E`, `#004C3F`) et sac de shopping dessiné maison, avec un « C ». Leur logo n'est pas utilisé : il pourrait faire croire à un lien officiel avec Shopify.
- Conseillée : fond vert clair, sac vert foncé. Refaire : `node faire-photo-shopify.js`.

## Photo de couverture du profil (30 décembre)
- `node faire-couverture.js` → 1920 × 1080, fond vert foncé, « Ta boutique en ligne, étape par étape », sac « C », colis, pièce. Pas de logo Shopify.
- TikTok ne publie pas de taille officielle, d'après les guides trouvés, et l'option n'existe que sur certains comptes. Tout l'important est donc dans la bande du milieu (y 319 à 761).
- La simulation du profil est approximative : la place de la photo change selon le téléphone.

## Version « logo Shopify flou et abstrait » (demandée le 30 décembre)
- `node faire-abstrait.js` (après `faire-photo-shopify.js`) → couverture 1920 × 1080 et photo 1080 × 1080. Vraie forme du logo (tracé de Simple Icons), floutée, avec traînée, lumière et grain.
- Shopify est une marque déposée : risque signalé à l'utilisateur. Les versions sans logo (sac « C ») restent disponibles.
