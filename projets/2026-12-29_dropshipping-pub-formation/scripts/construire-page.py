# ouverture « photos » (essai) : quatre photos de l'utilisateur en accroche, puis barrées sur « Non »
import re,sys,json
P='/home/user/NocodeVideo/projets/'
h=open(P+'2026-12-27_cinq-niches-2027/index.html',encoding='utf-8').read()
h=h.replace('<title>Cinq niches 2027</title>','<title>Dropshipping et formation</title>')
a=h.index('  #cab { left:80px'); b=h.index('  /* barre de progression (haut) */')
css='''  /* ===== Dropshipping · scène signature : quatre photos collées sur le papier ===== */
  .ph { box-sizing:border-box; background:#fff; border:7px solid #141414; border-radius:26px; padding:16px; box-shadow:12px 10px 0 rgba(20,20,20,.2); }
  .ph > i { display:block; width:100%; height:100%; border-radius:12px; background-size:cover; }
  .ph::after { content:""; position:absolute; left:50%; top:-26px; width:150px; height:46px; margin-left:-75px; background:rgba(246,194,28,.88); transform:rotate(-3deg); }
  .pv { background-image:url(photos/voiture.jpg); background-position:50% 88%; } .pa { background-image:url(photos/avion.jpg); background-position:50% 42%; }
  .pS { background-image:url(photos/shopify.jpg); background-position:50% 52%; } .pb { background-image:url(photos/billets.jpg); background-position:50% 40%; }
  #fan { left:0; top:0; width:1080px; height:1200px; } #fan .ph { position:absolute; width:450px; height:320px; } #title.bigw { font-size:112px; top:262px; } #fan .ph::after { width:110px; height:38px; margin-left:-55px; top:-22px; }
  .big { left:150px; top:545px; width:720px; height:600px; }
'''
h=h[:a]+css+h[b:]
use=lambda i:f'<svg viewBox="0 0 64 64"><use href="#{i}"/></svg>'
rd=lambda i,cx,top,c,k:f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="rond {c}">{k}</div></div>\n'
K='#141414'
trade='<svg viewBox="0 0 200 200" width="430" height="430" style="display:block"><rect x="8" y="22" width="184" height="156" rx="16" fill="#fff" stroke="#141414" stroke-width="7"/>'+''.join(f'<path d="M{x} {y-14} V{y+hh+14}" stroke="#141414" stroke-width="5"/><rect x="{x-10}" y="{y}" width="20" height="{hh}" rx="4" fill="{c}" stroke="#141414" stroke-width="5"/>' for x,y,hh,c in ((38,108,34,'#2FA36B'),(69,82,38,'#2FA36B'),(100,92,30,'#E0402A'),(131,64,40,'#2FA36B'),(162,86,46,'#E0402A')))+'</svg>'
coin='<svg viewBox="0 0 200 200" width="430" height="430" style="display:block"><circle cx="100" cy="100" r="84" fill="#F6C21C" stroke="#141414" stroke-width="8"/><circle cx="100" cy="100" r="66" fill="none" stroke="#141414" stroke-width="4" stroke-dasharray="7 8"/><path d="M78 62 H108 Q128 62 128 80 Q128 98 108 98 H78 M108 98 Q134 98 134 118 Q134 138 108 138 H78 M84 62 V138 M96 50 V62 M112 50 V62 M96 138 V150 M112 138 V150" fill="none" stroke="#141414" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FAN=[('pa',95,540,-9),('pv',545,560,8),('pb',150,640,-3),('pS',470,630,4)]
FAN=[('pa',72,540,-4),('pb',500,528,4),('pS',84,836,3),('pv',478,822,-3)]
ui='    <!-- 1 · accroche (= dernière image) -->\n    <div class="u bigw deux" id="title">Ton 1<sup style="font-size:.5em">er</sup> argent<br><span class="it">en ligne en 2027</span></div>\n'
ui+='    <div class="u" id="fan">'+''.join(f'<div class="ph" style="left:{x}px;top:{y}px;transform:rotate({r}deg)'+''+f'"><i class="{c}"></i></div>' for c,x,y,r in FAN)+'</div>\n'
ui+=''.join(f'    <div class="u ph big" id="b{c}"><i class="{c}"></i></div>\n' for c in ('pS','pa','pv','pb'))
ui+='    <div class="u bigw" id="t1">Ce n’est <span class="it">pas ça</span></div>\n    <div class="u bigw" id="t2">Devenir <span class="it">riche ?</span></div>\n'
ui+=f'    <div class="u" id="tra" style="left:60px;top:570px;width:430px;height:430px">{trade}</div>\n    <div class="u" id="cry" style="left:510px;top:570px;width:430px;height:430px">{coin}</div>\n'+rd('x1',470,500,'non',use('i-x'))+rd('x2',900,500,'non',use('i-x'))
ui+='    <div class="u ph" id="s1" style="left:90px;top:540px;width:420px;height:480px"><i class="pv"></i></div>\n    <div class="u ph" id="s2" style="left:510px;top:560px;width:420px;height:480px"><i class="pb"></i></div>\n    <div class="u ctr" id="st" style="left:510px;top:740px"><div class="stamp" style="font-size:76px">PAS EN 1 SEMAINE</div></div>\n'
a=h.index('    <!-- 1 · accroche (= dernière image) -->'); b=h.index('  </div>\n</div>\n\n<script>'); h=h[:a]+ui+h[b:]
a=h.index('  const TITRES = '); b=h.index('  // SC(fin, [[élément')
pre=h[h.index('  const tImg = 180.5;'):b].replace('const tImg = 180.5','const tImg = DURATION - 0.45')
c=h.index('  const SC = (fin, l)'); d=h.index('  const BOUGE ='); sc=h[c:d]
js='  // SCÈNES (temps en secondes, relevés sur Audio/words-final.json)\n'+pre+sc+r'''
  const GLISSE = (id, t, fin, x, r) => { const s = "#" + id; hide(s); tl.fromTo(s, { autoAlpha: 0, x, y: 60, scale: 0.7, rotation: r * 4 }, { autoAlpha: 1, x: 0, y: 0, scale: 1, rotation: r, duration: 0.32, ease: "back.out(1.5)", immediateRender: false }, t); tl.to(s, { scale: 1.05, duration: Math.max(0.2, fin - t - 0.32), ease: "none" }, t + 0.32); tl.to(s, { autoAlpha: 0, duration: 0.1 }, fin + 0.18); SFX("shutter", t, -17); SFX("card", t + 0.05, -19); };
  // ---------- accroche : les quatre photos, une par une ----------
  CAM(0.02, { s: 1.03, y: -8, d: 4, e: "sine.inOut" });
  tl.to("#fan", { scale: 1.03, duration: 0.6, ease: "none" }, 0.02); tl.to("#fan", { autoAlpha: 0, duration: 0.12 }, 0.95);
  GLISSE("bpS", 0.62, 1.62, 320, -2); GLISSE("bpa", 1.62, 2.72, -320, 2); GLISSE("bpv", 2.72, 3.82, 320, -2); GLISSE("bpb", 3.82, 4.85, -320, 2);
  OUT("#title", 4.8, 0.18);
  // ---------- non ----------
  TI("#t1", 5.2, 8.25); SC(8.25, [["tra", 5.42, "g"], ["x1", 6.35, "x", "error"], ["cry", 7.05, "d"], ["x2", 7.6, "x", "error"]]); SHK.push(5.25);
  TI("#t2", 8.3, 10.2); SC(10.2, [["s1", 8.35, "g"], ["s2", 8.6, "d"], ["st", 9.2, "st"]]);
  tl.fromTo("#s1 i, #s2 i", { filter: "grayscale(0)" }, { filter: "grayscale(1)", duration: 0.25, immediateRender: false }, 9.2);
  // boucle
  tl.fromTo("#fan", { autoAlpha: 0, x: 0, y: 60, scale: 1 }, { autoAlpha: 1, y: 0, duration: 0.36, ease: "power3.out", immediateRender: false }, tImg);
  tl.fromTo("#title", { autoAlpha: 0, x: 0, y: 30, scale: 0.92 }, { autoAlpha: 1, x: 0, y: 0, scale: 1, duration: 0.36, ease: SPRING, immediateRender: false }, tImg + 0.02); NET("#title", tImg + 0.02, 8, 0.25);
  SHOW0("#title"); SHOW0("#fan");
  [[1.6, "wow", "repos"], [2.75, "content", "pointe"], [3.85, "malin", "repos"], [5.25, "refus", "croise"], [7.1, "refus", "repos"], [8.4, "sceptique", "pointe"], [9.3, "refus", "croise"], [10.4, "parle", "repos"], [DURATION - 0.5, INIT_EXPR, INIT_POSE]].forEach(([t, e, p]) => ACT(t - 0.06, e, p));
  LOOK(0, 0, -9); LOOK(1.7, -4, -9); LOOK(2.8, 4, -9); LOOK(3.9, 0, -9); LOOK(5.2, 0, -2); LOOK(5.9, -6, -8); LOOK(7.1, 6, -8); LOOK(8.4, 0, -8); LOOK(10.3, 0, -2); LOOK(DURATION - 0.5, 0, -9);

'''
b=h.index('  for (let i = 1; i < GK.length; i++) { const d = Math.hypot'); h=h[:a]+js+h[b:]
h=re.sub(r'const INIT_EXPR = "\w+", INIT_POSE = "\w+";','const INIT_EXPR = "content", INIT_POSE = "pointe";',h)
h=h.replace('TI("#t1"','TI("#t1"')
open(P+'2026-12-29_dropshipping-pub-formation/index.html','w',encoding='utf-8').write(h)
