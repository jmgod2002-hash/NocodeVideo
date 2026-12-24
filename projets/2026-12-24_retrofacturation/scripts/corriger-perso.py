# Met le présentateur de référence (personnage.svg, dans ce dossier) dans une page : mêmes bras, mêmes tenues partout.
# Usage : python scripts/corriger-perso.py chemin/index.html [autre.html ...]
# Marche sur les vidéos et sur l'ancien studio. Garde l'ancienne page à côté (…-avant-bras.html).
import pathlib, re, shutil, sys

REF = pathlib.Path(__file__).with_name("personnage.svg").read_text(encoding="utf-8").strip()
OUVRE = re.compile(r'<svg id="perso"[^>]*>')

def corriger(p):
    src = p.read_text(encoding="utf-8"); m = OUVRE.search(src)
    if not m or 'class="bras bras-croise"' not in src: return print(f"{p} : pas de présentateur trouvé, rien n'a été modifié.")
    fin = src.index("</svg>", src.index("extra x-question\"", m.end())) + len("</svg>")
    balise = m.group(0)  # on garde les réglages de la page : tenue, couleur, lunettes…
    for a in ("bandeau", "montre"):
        if f"data-{a}=" not in balise: balise = balise[:-1] + f' data-{a}="non">'
    neuf = balise + REF[OUVRE.search(REF).end():]
    if src[m.start():fin] == neuf: return print(f"{p} : déjà à jour.")
    copie = p.with_name(p.stem + "-avant-bras.html")
    if not copie.exists(): shutil.copy(p, copie)
    p.write_text(src[:m.start()] + neuf + src[fin:], encoding="utf-8")
    print(f"{p} : présentateur mis à jour (ancienne page : {copie.name})")

for f in sys.argv[1:]: corriger(pathlib.Path(f))
