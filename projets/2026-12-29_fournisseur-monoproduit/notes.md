# Fournisseur et monoproduit (29/12/2026)

Demande : une vidéo comme « Dropshipping et formation », sur la façon de trouver les fournisseurs et des conseils sur le monoproduit.

## Recherche (treg gratuit, TikTok)
| Vidéo | Vues | Enregistrée |
|---|---|---|
| @jonathecom, « trouver ton premier fournisseur » (2023, 53 s) | 62 867 | 4,2 % |
| @monsieur_ecom, « trouver un fournisseur sur Aliexpress » (2023, 178 s) | 56 933 | 4,1 % |
| @johannapld_, « avec un produit tu peux avoir ce type de résultat » | 33 279 | 4,2 % |
| @meliknakhla, boutique monoproduit avec ChatGPT (25/12/2026) | 23 082 | 5,6 % |
| @ecom.sphere, « mono-produit ou multi-produits ? » (325 s) | 22 487 | 3,6 % |

- Sous nos vidéos, « comment on trouve un fournisseur » a reçu 26 j'aime.
- Notre vidéo « IA et fournisseur » a fait 788 vues : elle vérifiait un fournisseur, sans montrer comment en trouver un. Ne pas la refaire.

## Faits vérifiés
- Colis venant de hors UE : 3 € de droit de douane depuis le 1er juillet 2026 (colis jusqu'à 150 €) + 2 € de frais de traitement depuis le 1er novembre 2026, par catégorie d'article. Total 5 € (economie.gouv.fr, douane.gouv.fr, lus par la recherche, pages non ouvertes : réseau bloqué).
- Payé par la plateforme, le vendeur ou le transporteur. La TVA est en plus.
- Exonération d'un stock déjà en Europe : pas de texte clair trouvé. Le script dit seulement « cherche d'abord un stock en Europe » et « demande qui paie les taxes ».

## Script, à valider
- Pub au milieu. Boucle : « toute ta boutique, c'est… » s'enchaîne sur « Un seul produit, un seul fournisseur. »
- La gourde pour chien est un exemple : à marquer « exemple ».

## Version 2 du script (demandée : AutoDS, DSers ou autres au lieu d'AliExpress, avec conseil selon l'efficacité et le prix), à valider
Prix relevés le 29/12/2026 dans des comparatifs, pas sur les sites officiels : à revérifier juste avant de publier, et afficher « prix : décembre 2026 ».

| Outil | Prix de départ | Type | Pour qui |
|---|---|---|---|
| CJ Dropshipping | 0 $ (5 recherches de produit par jour) | fournisseur, entrepôts en Chine et en Europe | débuter |
| DSers | 0 $ (3 boutiques, 3 000 produits) ; puis 19,90 $ | appli qui passe les commandes chez des vendeurs AliExpress | comparer des vendeurs |
| AutoDS | 26,90 $, ou 19,90 $ si payé à l'année ; commande automatique : 9,90 $ en plus | appli de suivi et d'automatisation | après les premières ventes |
| Spocket | 39,99 $ | catalogue de vendeurs Europe et États-Unis | livraison rapide, plus cher |
| BigBuy | environ 89 € et des frais d'entrée (une seule source) | grossiste européen | pas pour débuter |

- DSers et AutoDS ne fabriquent et n'envoient rien : ce sont des applis. Ne pas les appeler « fournisseurs » à l'image.
- « C'est mon choix » engage l'utilisateur : il doit avoir testé CJ, ou changer la phrase.
- Prononciation à surveiller à la voix : CJ, DSers, AutoDS.
- L'ancienne version est dans `script/version-1-aliexpress/`.

## Voix (script version 2 validé le 29/12/2026)
- Claudio Voice, eleven_v4, deux prises : 67,8 s et 67,0 s (1 450 crédits en tout). Fichiers locaux, hors du dépôt.
- Noms écrits pour la voix : « C.J. Dropshipping », « Di-Seurs », « Auto D.S. ». À l'écran : CJ Dropshipping, DSers, AutoDS.
- Aucun mot sauté d'après le calage. Prononciation des noms à valider à l'oreille.

## Vidéo v1
- Prise 2 gardée par l'utilisateur.
- Ouverture : la photo du sac et des cartons, avec la gourde. La Porsche, l'avion et les billets ne sont pas repris : sans rapport avec le sujet.
- Scène signature : trois étiquettes de prix en escalier (0 €, 0 €, 27 $).
- « exemple » affiché sur la gourde et sur les prix des trois vendeurs ; « prix de décembre 2026 » sur chaque prix d'outil ; « source : economie.gouv.fr, hors TVA » sur les taxes.
- Pub de 35,5 à 41,4 s : décor bureau et tenue différente.
- La page se reconstruit avec `scripts/construire-page.py` (dessins dans `scripts/dess8.py`), à partir de la page du projet « dropshipping-pub-formation ».
- v1 validée par l’utilisateur, miniature et légende faites.
