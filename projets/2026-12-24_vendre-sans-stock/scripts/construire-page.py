# Assemble index.html (style rouge, noir et blanc cassé) à partir du dossier page/.
#   python3 scripts/construire-page.py          → index.html
#   python3 scripts/construire-page.py --3d DIR → recompile aussi les objets 3D ; DIR contient node_modules (npm i three@0.188.0 esbuild topojson-client d3-geo world-atlas)
import json, os, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; L = lambda n: (R / "page" / n).read_text(encoding="utf-8")
W = json.loads((R / "Audio/words-final.json").read_text(encoding="utf-8"))
if "--3d" in sys.argv:
    d = pathlib.Path(sys.argv[sys.argv.index("--3d") + 1]).resolve()
    subprocess.run([str(d / "node_modules/.bin/esbuild"), str(R / "page/scene3d.js"), "--bundle", "--minify", "--format=iife", "--global-name=S3D", f"--outfile={R}/assets/lib/scene3d.min.js", "--log-level=error"], check=True, env={**os.environ, "NODE_PATH": str(d / "node_modules")})

# scènes : [nom, fond]  (creme, rouge, noir = noir avec rayons de lumière, nuit = noir avec halo clair)
SCENES = dict(A="creme", B="creme", C="noir", D="rouge", E="creme", N1="rouge", G1="noir", G2="creme", N2="rouge", H1="creme", H2="noir", N3="rouge", P1="noir", P2="creme", P3="nuit", I1="rouge", I2="creme", I3="noir", I4="creme", J="nuit", K1="creme", K3="rouge", K4="creme", K5="noir", L1="creme", L2="rouge", L3="nuit", L4="creme", M="noir", Z="creme")
# passages : [début, durée, type, sort, entre, x, y]
PASSAGES = [[.6, .34, "glisse", "A", "B"], [2.24, .38, "monte", "B", "C"], [4.5, .3, "rond", "C", "D", 540, 1010], [6.5, .32, "glisse", "D", "E"], [9.6, .28, "zoom", "E", "N1"], [10.2, .32, "monte", "N1", "G1"], [12.46, .32, "glisse", "G1", "G2"], [15.06, .28, "zoom", "G2", "N2"], [15.72, .32, "monte", "N2", "H1"], [18.88, .34, "glisse", "H1", "H2"], [22.36, .28, "zoom", "H2", "N3"], [22.98, .32, "monte", "N3", "P1"], [25.26, .32, "glisse", "P1", "P2"], [27.2, .32, "monte", "P2", "P3"], [29.74, .28, "rond", "P3", "I1", 540, 940], [31.12, .32, "glisse", "I1", "I2"], [34.2, .32, "monte", "I2", "I3"], [36.0, .28, "glisse", "I3", "I4"], [37.86, .3, "monte", "I4", "J"], [40.82, .32, "glisse", "J", "K1"], [45.6, .28, "rond", "K1", "K3", 540, 700], [47.94, .3, "glisse", "K3", "K4"], [50.06, .32, "monte", "K4", "K5"], [52.84, .32, "glisse", "K5", "L1"], [55.04, .32, "monte", "L1", "L2"], [56.46, .3, "monte", "L2", "L3"], [57.68, .3, "monte", "L3", "L4"], [59.5, .3, "glisse", "L4", "M"], [62.84, .32, "glisse", "M", "Z"]]

# textes : T(scène, haut, premier mot, "mots", classe, fin, style)   *gras  !gras rouge  |n = compte pour n mots dits  _ = espace collé
TX = {}
def T(s, top, i, mots, cls="", fin=None, style=""):
    out = []
    for m in mots.split():
        n = 1; q = re.match(r"(.*)\|(\d+)$", m)
        if q: m, n = q.group(1), int(q.group(2))
        c = "g r" if m[0] == "!" else "g" if m[0] == "*" else ""; m = m.lstrip("*!").replace("_", "&nbsp;").replace("'", "’")
        out.append(f'<span class="{c}" data-m="{W[i]["start"]}">{m}</span>'); i += n
    TX.setdefault(s, []).append(f'<div class="t {cls}" style="top:{top}px;{style}"' + (f' data-fin="{fin}"' if fin else "") + f'><div class="l">{"".join(out)}</div></div>')
def P(s, x, y, t, txt="exemple", cls="ex"): TX.setdefault(s, []).append(f'<div class="{cls}" data-m="{t}" style="left:{x}px;top:{y}px"><i>{txt}</i></div>')
T("A", 296, 0, "Tu peux"); T("A", 408, 2, "!vendre", "gd")
T("B", 280, 3, "un *produit"); T("B", 396, 5, "avant de !l'acheter.")
T("C", 280, 8, "Et c'est *ton *client"); T("C", 396, 12, "qui paie !en !premier.")
T("D", 262, 16, "Ça s'appelle *vendre"); T("D", 376, 19, "*sans *stock.", "gd")
T("E", 280, 21, "Suis *une !seule !vente"); T("E", 396, 25, "avec moi, du *début"); T("E", 512, 29, "*à *la !fin.")
T("G1", 280, 33, "tu choisis *un *produit"); T("G1", 396, 37, "chez un !fournisseur.")
T("G2", 280, 40, "Par exemple,"); T("G2", 396, 42, "une !corde !à !sauter,")
T("H1", 280, 50, "tu la *présentes"); T("H1", 396, 53, "dans ta !boutique !en !ligne,")
T("H2", 280, 61, "Ton *point *de *départ,"); T("H2", 452, 66, "une *belle", "pt", None, "left:90px;right:600px"); T("H2", 528, 68, "!page", "mo", None, "left:90px;right:600px"); T("H2", 452, 70, "une *bonne", "pt", None, "left:560px;right:130px"); T("H2", 528, 72, "!vidéo.", "mo", None, "left:560px;right:130px")
T("P1", 280, 74, "*Marc, à !Paris,"); T("P1", 396, 77, "voit ta *vidéo.")
T("P2", 280, 80, "En *janvier,"); T("P2", 396, 82, "il se remet au !sport.")
T("P3", 280, 87, "Il *commande,"); T("P3", 396, 89, "et il !paie")
T("I1", 280, 94, "Et voilà"); T("I1", 392, 96, "le *secret.", "gd")
T("I2", 280, 98, "Sur ces *25_€,|2"); T("I2", 396, 102, "!8_€|1 vont au *fournisseur.")
T("I3", 280, 106, "Lui, il *prépare"); T("I3", 396, 109, "le !colis,")
T("I4", 280, 111, "et il *l'envoie"); T("I4", 396, 114, "directement !chez !Marc.")
T("J", 280, 117, "Toi, tu !prends !soin"); T("J", 396, 121, "de *Marc jusqu'à la livraison.")
T("K1", 280, 126, "Il te reste", "", 42.82); T("K1", 392, 129, "!17_€|2", "gd", 42.82); T("K1", 296, 131, "Ils *paient")
for x, i, m in ((60, 133, "ta *publicité,"), (340, 135, "tes *frais"), (620, 138, "tes *taxes.")): T("K1", 1150, i, m, "pp", None, f"left:{x}px;right:{1080 - x - 280}px")
T("K3", 280, 140, "Ce qui reste après,"); T("K3", 396, 144, "c'est ton *bénéfice.")
T("K4", 280, 147, "L'argent de *Marc arrive"); T("K4", 396, 151, "en !quelques !jours")
T("K5", 280, 154, "garde une *petite !réserve,"); T("K5", 396, 158, "pour commander *tout *de *suite.")
T("L1", 272, 163, "Et commence par"); T("L1", 384, 166, "en commander"); T("L1", 500, 168, "*une pour !toi.", "gd")
T("L2", 280, 171, "Tu vérifies"); T("L2", 392, 173, "la *qualité,", "gd")
T("L3", 280, 175, "tu mesures"); T("L3", 392, 177, "le !délai,", "gd")
T("L4", 280, 179, "et tu *filmes"); T("L4", 392, 182, "le !vrai !produit.", "gd")
T("M", 280, 185, "!Enregistre", "gd", 61.06); T("M", 442, 186, "cette vidéo,", "", 61.06); T("M", 280, 188, "et *envoie-la à !un !ami"); T("M", 396, 193, "qui veut *se *lancer.")
T("Z", 280, 197, "Et quand il te demandera", "", 65.1); T("Z", 400, 202, "comment ça marche,", "bulle", 65.1); T("Z", 330, 205, "!réponds-lui…", "gd", 66.02)
P("P3", 540, 1075, 28.9, "exemple", "ex b"); P("I2", 540, 1335, 31.7); P("H1", 540, 1390, 18.05); P("K1", 480, 1300, 41.6)
P("I2", 250, 1128, 33.0, "8 €", "som r"); P("I2", 730, 1128, 33.0, "17 €", "som"); P("I2", 250, 1236, 33.5, "fournisseur", "som pe"); P("I2", 730, 1236, 33.5, "toi", "som pe")
P("J", 400, 590, 38.7, "Où est mon colis ?", "bu"); P("J", 655, 760, 39.6, "Il arrive jeudi !", "bu ro")
P("L2", 800, 640, 56.15, "✓", "ok"); P("L3", 800, 640, 57.4, "✓", "ok"); P("E", 0, 0, 7.0, "", "vide")

rond = lambda i, c, y=740, d=780: f'<div class="rond" id="{i}" style="left:{540 - d // 2}px;top:{y}px;width:{d}px;height:{d}px;background:{c}"></div>'
cadre = lambda i, dec: f'<div id="{i}-dec" style="left:130px;top:610px;width:780px;height:800px;background:{dec}"></div><div id="{i}-cadre" style="left:130px;top:610px;width:780px;height:800px;background:linear-gradient(160deg,#dedad2,#a9a49b)"></div>'
omb = lambda x, y, w: f'<div class="om" style="left:{x - w // 2}px;top:{y}px;width:{w}px"></div>'
gh = lambda i, top, txt, size=430, c="rgba(20,20,20,.055)": f'<div class="gh" id="{i}" style="top:{top}px;color:{c};font-size:{size}px">{txt}</div>'
DEC = dict(
    A=gh("a-gh", 640, "vendre") + rond("a-rond", "var(--rouge)"), Z=gh("z-gh", 640, "vendre") + rond("z-rond", "var(--rouge)"),
    B=cadre("b", "var(--rouge)") + omb(520, 1300, 460), C=rond("c-rond", "var(--rouge)", 630, 760),
    D=gh("d-gh", 1530, "stock", 520, "rgba(0,0,0,.09)"),
    E=gh("e-gh", 1010, "1 vente", 330) + '<svg id="e-svg" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="e-fil" d="M150 1000 C 300 700, 450 690, 560 860 S 800 1050, 890 760" fill="none" stroke="#c9c2b4" stroke-width="16" stroke-linecap="round"/><path id="e-tr" pathLength="1" d="M150 1000 C 300 700, 450 690, 560 860 S 800 1050, 890 760" fill="none" stroke="#E0201C" stroke-width="18" stroke-linecap="round"/><g id="e-n"></g></svg>',
    N1=gh("n1-gh", 1500, "un", 620, "rgba(0,0,0,.09)"), N2=gh("n2-gh", 1500, "deux", 520, "rgba(0,0,0,.09)"), N3=gh("n3-gh", 1500, "trois", 520, "rgba(0,0,0,.09)"),
    G1='<div id="g1-el" style="left:190px;top:1235px;width:700px;height:190px;border-radius:50%;background:var(--rouge)"></div>',
    G2=gh("g2-gh", 1480, "8 €", 520) + cadre("g2", "#141414"),
    H1=gh("h1-gh", 1470, "boutique", 330) + omb(540, 1345, 820), H2=omb(290, 1385, 300) + omb(750, 1385, 300),
    P1="", P2=gh("p2-gh", 1480, "janvier", 360) + omb(540, 1235, 520), P3=rond("p3-rond", "var(--rouge)", 640, 600),
    I1=rond("i1-rond", "var(--creme)"), I2=gh("i2-gh", 1480, "25 €", 480), I3=omb(540, 1262, 560), I4=gh("i4-gh", 1480, "Marc", 520) + omb(600, 1345, 620),
    J=rond("j-rond", "var(--rouge)", 1010, 760), K1=gh("k1-gh", 1480, "17 €", 480), K3=rond("k3-rond", "#B81410", 640, 680),
    K4=gh("k4-gh", 1480, "jours", 480) + omb(540, 1300, 420), K5=omb(540, 1345, 520), L1=rond("l1-rond", "var(--rouge)", 1030, 740),
    L2=cadre("l2", "#141414"), L3=cadre("l3", "var(--rouge)"), L4=gh("l4-gh", 1480, "filme", 480) + omb(330, 1330, 300) + omb(700, 1400, 320), M="")
FOND = dict(creme='<div class="fd" style="background:var(--creme)"></div>', rouge='<div class="fd" style="background:var(--rouge)"></div>',
    noir='<div class="fd" style="background:radial-gradient(ellipse at 50% 56%,#3a3531 0,#171311 46%,#0b0908 100%)"></div><div class="rs r1"></div><div class="rs r2"></div>',
    nuit='<div class="fd" style="background:radial-gradient(ellipse at 50% 62%,#5b544d 0,#2a2522 44%,#0f0c0b 100%)"></div>')
clair = lambda f: "" if f == "creme" else ' style="color:#fff"'
film = ('<div id="stage"><div id="cam">\n' + "\n".join(f'<div class="sc" data-s="{n}">{FOND[f]}{DEC.get(n, "")}</div>' for n, f in SCENES.items())
    + f'\n<div id="persoS"><div id="persoW"><div id="persoFlip"><div id="persoPop">{L("perso.svg.html")}</div></div></div></div>\n<canvas id="gl" width="1080" height="1920"></canvas><canvas id="devant" width="540" height="960"></canvas>\n<div id="textes">\n'
    + "\n".join(f'<div class="sc f-{f}" data-s="{n}"{clair(f)}>{"".join(TX.get(n, []))}{"<div id=compte>0 €</div>" if n == "P3" else ""}</div>' for n, f in SCENES.items())
    + '\n</div></div></div>\n<svg width="0" height="0" style="position:absolute"><filter id="mb" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="0 0"/></filter></svg>'
    + f'\n<script>window.PASSAGES = {json.dumps(PASSAGES)};</script>')
html = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Vendre sans stock</title>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<script src="assets/lib/gsap.min.js"></script><script src="Audio/words-final.js"></script><script src="Audio/env-final.js"></script>
<style>
{L('perso.css')}{L('film.css')}</style></head><body>
{film}
<script src="assets/lib/scene3d.min.js"></script>
<script>
window.__ready = Promise.all(["300 40px Inter", "600 40px Inter", "800 40px Inter"].map((f) => document.fonts.load(f, "€é"))).then(() => {{
{L('perso.js')}
{L('film.js')}
}});</script></body></html>
"""
(R / "index.html").write_text(html, encoding="utf-8"); print("index.html", len(html))
