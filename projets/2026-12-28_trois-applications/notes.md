# Notes · trois applications

- Point de départ : transcription fournie par l'utilisateur, réécrite. Code promo retiré à sa demande.
- Noms corrigés : « Train Track » = Trendtrack ; « XFeed », « X-FILT » = Higgsfield.
- Statut : script à valider.

## Prix (vérifiés le 28 décembre 2026)
- Claude Pro : 20 $ par mois, 17 $ en annuel, hors taxes. Lu sur claude.com/pricing.
- Trendtrack : Starter 49, Pro 89, Business 159 par mois. Les pubs ne seraient visibles qu'à partir de Pro. Sources tierces seulement : à confirmer sur trendtrack.io/pricing.
- Higgsfield : Starter environ 19 $, Plus environ 59 $ par mois. Sources tierces : à confirmer sur higgsfield.ai/pricing.
- Minimum pour les trois : 20 + 19 + 89 = 128, dit « environ cent trente, au minimum ».

## Base technique
- Partir du projet `projets/2026-12-27_cinq-niches-2027` (branche `claude/optimistic-cray-vicasr`).
- Historique des vidéos : `projets/historique.md`, même branche.
- Logos d'origine dans `Rush/`.

## Personnage
- `scripts/personnage.svg` vient du fichier `personnage-v6.html` envoyé par l'utilisateur le 28 décembre (« Personnage papier v6 ») : lunettes de vue en bois, ombrages, corps entier. Il remplace l'ancien dessin des vidéos, qui est différent.
- Testé dans le moteur de `cinq-niches-2027` : bouche, regard, bras et tenues fonctionnent. Dans la page vidéo, mettre `viewBox="0 0 600 780"` pour garder le même cadrage ; le corps entier demande `0 45 600 1365`.
- Tenue proposée : chemise corail (#E2725B), lunettes de vue. À confirmer. Pas de casque au cou : bras levé, la manche le coupe.

## v1 (28/12/2026)
- Voix : ElevenLabs v4, voix clonée habituelle, une seule prise, 72,6 s. Réécoute automatique : tous les mots du script y sont. « Higgsfield » écrit `/ˈhiɡsfild/` pour la voix ; il sonne « igsfild ».
- Temps des mots : transcription ElevenLabs, puis `align.py` (223 mots sur 223).
- Tenue : chemise corail du début à la fin.
- Décors : papier (accroche, Higgsfield, fin), vert (Trendtrack, étapes), bureau (Claude), sombre (prix).
- Scène signature : un logiciel de montage qui travaille seul, avec une case « Monteur » vide (« ? »). Le logo Claude s'y pose sur « c'est lui ». La case est de nouveau vide pour la boucle.
- Prix affichés « environ », ticket daté décembre 2026. Trendtrack et Higgsfield : à vérifier sur leurs sites avant de publier.
