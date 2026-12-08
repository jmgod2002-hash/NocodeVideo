# Prépare le personnage v2 (Studio présentateur) pour la vidéo, puis l'insère dans index.html.
# Les animations CSS du studio tournent en temps réel : on les retire, la timeline GSAP pilote tout (rendu image par image).
# Usage (depuis video-XXX/) : python3 scripts/build-perso.py   → lit index.src.html, écrit index.html
import re
svg = open("assets/perso/personnage-v2.svg.html", encoding="utf-8").read()
a = svg.index("/* Pivots des pièces mobiles */"); b = svg.index("</style>", a)
regles = """/* Vidéo : pièces cachées par défaut, la timeline les allume (style inline) */
  #perso .bouche, #perso .bras, #perso .main-pointe, #perso .main-ouverte, #perso .extra, #perso .joues { display: none; }
  #perso[data-casque="non"] .casque, #perso[data-pin="non"] .pin, #perso[data-lunettes="non"] .lunettes,
  #perso[data-tenue="polo"] .tenue-sweat, #perso[data-tenue="sweat"] .tenue-polo,
  #perso[data-barbe="non"] .barbe, #perso[data-barbe="non"] .barbe-fonce, #perso[data-moustache="non"] .moustache { display: none !important; }
  #perso[data-trame="non"] > g { filter: none; }
"""
svg = svg[:a] + regles + svg[b:]
svg = re.sub(r'data-expr="[^"]*" data-pose="[^"]*" data-parle="[^"]*"', 'data-expr="video" data-pose="video" data-parle="video"', svg)
src = open("index.src.html", encoding="utf-8").read()
open("index.html", "w", encoding="utf-8").write(src.replace("<!--PERSO-->", svg))
print("index.html prêt")
