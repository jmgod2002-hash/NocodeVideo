# Assemble index.html (style rouge, noir et blanc cassé) à partir du dossier page/.
#   python3 scripts/construire-page.py          → index.html
#   python3 scripts/construire-page.py --3d DIR → recompile aussi les objets 3D ; DIR contient node_modules (npm i three@0.188.0 esbuild)
import os, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; L = lambda n: (R / "page" / n).read_text(encoding="utf-8")
if "--3d" in sys.argv:
    d = pathlib.Path(sys.argv[sys.argv.index("--3d") + 1]).resolve()
    subprocess.run([str(d / "node_modules/.bin/esbuild"), str(R / "page/scene3d.js"), "--bundle", "--minify", "--format=iife", "--global-name=S3D", f"--outfile={R}/assets/lib/scene3d.min.js", "--log-level=error"], check=True, env={**os.environ, "NODE_PATH": str(d / "node_modules")})
html = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Vendre sans stock</title>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<script src="assets/lib/gsap.min.js"></script><script src="Audio/words-final.js"></script><script src="Audio/env-final.js"></script>
<style>
{L('perso.css')}{L('film.css')}</style></head><body>
{L('film.html').replace('<!--PERSO-->', L('perso.svg.html'))}
<script src="assets/lib/scene3d.min.js"></script>
<script>
document.fonts.load("800 40px Inter").then(() => document.fonts.ready).then(() => {{}});
(function () {{
{L('perso.js')}
{L('film.js')}</script></body></html>
"""
(R / "index.html").write_text(html, encoding="utf-8"); print("index.html", len(html))
