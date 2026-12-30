# Fabrique accueil.html et cadre-ecran.html à partir du décor et du présentateur de ../live-dropshipping.
# python3 construire.py
import re, pathlib
S=pathlib.Path("../live-dropshipping"); L=(S/"formation-prix.html").read_text().split("\n")
css="\n".join(L[2:31]).replace('.n{fill:none}','.n{fill:none}'); defs="\n".join(L[33:43])
svg="\n".join(L); perso=svg[svg.index('<div id="rondP">'):]; perso=perso[:perso.index("<script")]
colis="\n".join(L[55:63])
js=(S/"assets/perso.js").read_text()
js=js.replace('DURATION = 80','DURATION = 40').replace('INIT_EXPR = "parle", INIT_POSE = "pointe"','INIT_EXPR = "content", INIT_POSE = "salue"')
i=js.index('[[2.5, "insiste"'); j=js.index("for (let i = BLINK.length")
js=js[:i]+"window.ACTS.forEach((a) => ACT(...a)); ACT(39.4, INIT_EXPR, INIT_POSE);\n  window.LOOKS.forEach((a) => LOOK(...a));\n  "+js[j:]
pathlib.Path("perso.js").write_text(js)
SERIF="font-family:Instrument Serif;font-style:italic;font-weight:400"
def page(name,titre,haut,sol,centre,bas,mode):
    pathlib.Path(name).write_text(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<link rel="stylesheet" href="../live-dropshipping/assets/fonts/fonts.css"><script src="../live-dropshipping/assets/lib/gsap.min.js"></script>
{css}
</style></head><body><svg id="stage" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="zone"><rect x="0" y="325" width="1080" height="{sol-321}"/></clipPath></defs>
<rect width="1080" height="1920" fill="#141414"/>
<g clip-path="url(#zone)"><rect y="325" width="1080" height="{sol-321}" fill="#F1EEE8"/><g id="grid"><rect y="325" width="9000" height="{sol-321}" fill="url(#dots)"/></g><g id="world"></g></g>
{centre}
<rect y="{sol}" width="1080" height="44" fill="#6B675F"/><rect y="{sol}" width="1080" height="7" fill="#141414"/><g id="belt"></g><rect y="{sol+37}" width="1080" height="7" fill="#141414"/>
{colis}
<rect width="1080" height="326" fill="#141414"/>
<g id="titre"><circle id="onde" cx="{haut[2]}" cy="280" r="17" fill="#E0402A"/><circle cx="{haut[2]}" cy="280" r="17" fill="#E0402A"/><text x="566" y="298" class="mid" style="fill:#F1EEE8;font-size:54px;letter-spacing:-1.8px">{haut[0]} <tspan style="{SERIF};font-size:70px;fill:#F6C21C">{haut[1]}</tspan></text></g>
<g id="store"></g><g id="fond" opacity=".09"></g>
{bas}
<g transform="translate(770 1626)"><circle r="284" fill="#F1EEE8"/><circle r="272" fill="#F6C21C" stroke="#141414" stroke-width="7"/><circle r="269" fill="url(#dots)"/></g>
</svg>
{perso}
<script>const MODE="{mode}",SOL={sol};window.WORDS=[];window.ENV=[];</script><script src="anim.js"></script><script src="perso.js"></script><script src="fin.js"></script></body></html>''')
def bas(y,a,b,pill,w): return f'''<text x="64" y="{y}" style="font-size:72px;letter-spacing:-2.6px;fill:#F1EEE8">{a} <tspan style="{SERIF};font-size:96px;fill:#F6C21C">{b}</tspan></text>
<g id="cta"><rect x="64" y="{y+32}" width="{w}" height="84" rx="18" fill="#F6C21C"/><text x="92" y="{y+90}" style="font-size:45px;letter-spacing:-1.5px">{pill}</text></g>'''
page("accueil.html","Accueil du live",("Le live commence","bientôt",222),1096,"",bas(1226,"Reste là,","j’arrive.","Écris « présent » dans le chat",668),"accueil")
# écran : trou de 992 x 558 (16:9) en x=44, y=462
ecran='''<path fill="url(#sh)" d="M436 1040 H672 V1200 H436z" /><path class="k" fill="#B9B4AA" d="M470 1040 H610 L628 1196 H452z"/><rect class="k" x="386" y="1176" width="308" height="26" rx="13" fill="#6B675F"/>
<rect x="36" y="456" width="1036" height="604" rx="30" fill="url(#sh)"/><rect class="k" x="22" y="440" width="1036" height="602" rx="30" fill="#24211d"/><rect x="44" y="462" width="992" height="558" fill="#7CC8F2"/><rect x="44" y="462" width="992" height="558" fill="url(#dots)"/>
<g id="attente"><text class="mid" x="540" y="725" style="font-size:78px;letter-spacing:-3.4px">Je partage mon écran</text><text class="mid" x="540" y="820" style="'''+SERIF+''';font-size:100px;letter-spacing:-2px">dans un instant</text></g>'''
page("cadre-ecran.html","Cadre pour écran d'ordinateur",("En direct : regarde","mon écran",160),1196,ecran,bas(1322,"Une question ?","Pose-la.","Écris dans le chat",438),"cadre")
