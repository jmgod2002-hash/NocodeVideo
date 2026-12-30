# page complète, calée sur la prise 1. Ouverture : quatre photos de l'utilisateur en accroche, puis barrées sur « Non »
import re,sys,json
sys.path.insert(0,'/tmp/claude-0/s/425543874899/scratchpad'); import dess7; from dess import svg,D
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
  .ecr { box-sizing:border-box; background:#141414; border-radius:52px; } .ecr > div { position:absolute; inset:16px; border-radius:38px; background:#fff; overflow:hidden; } .ecr > div > * { position:absolute; }
  .car { box-sizing:border-box; background:#fff; border:8px solid #141414; border-radius:32px; box-shadow:12px 10px 0 rgba(20,20,20,.18); } .car > * { position:absolute; }
  .lien { background:#E0402A; color:#fff; border:7px solid #141414; border-radius:22px; font-weight:800; letter-spacing:-.04em; text-align:center; box-sizing:border-box; white-space:nowrap; }
  .barre { border:8px solid #141414; border-radius:26px; background:#fff; box-sizing:border-box; overflow:hidden; font-weight:800; letter-spacing:-.04em; color:#141414; } .barre > * { position:absolute; }
  .bigw .bd { position:relative; top:-18px; }
  .mod { position:absolute; width:78px; height:78px; box-sizing:border-box; border:6px solid #141414; border-radius:14px; background:#F6C21C; }
  .bul { box-sizing:border-box; border:7px solid #141414; border-radius:40px; padding:24px 36px 30px; font-weight:800; font-size:72px; line-height:1.08; letter-spacing:-.045em; color:#141414; white-space:nowrap; }
  .pt { display:inline-block; width:34px; height:34px; border-radius:50%; background:#141414; margin:0 9px; }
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

d=lambda i,n,cx,top,w:f'    <div class="u" id="{i}" style="left:{cx-w/2:.0f}px;top:{top}px;width:{w}px;height:{w}px">{svg(n,w)}</div>\n'
p=lambda i,cx,top,t,fs=62,c='':f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="bdg {c}" style="font-size:{fs}px">{t}</div></div>\n'
st=lambda i,cx,top,t,fs=62:f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="stamp" style="font-size:{fs}px">{t}</div></div>\n'
tg=lambda i,cx,top,t:f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="tag" style="font-size:30px;color:#141414">// {t}</div></div>\n'
ICX=use('i-x'); OK=use('i-check'); RG=lambda t:f'<span class="it">{t}</span>'
TT=[('t3','Commandes '+RG('en ligne'),10.38,13.75,0),('t4','Pendant '+RG('ma phrase'),13.8,16.15,0),('t5','Ils n’ont '+RG('rien fabriqué'),16.2,18.3,0),('t6','Juste '+RG('au milieu'),18.36,20.4,0),
('t7','En Chine, '+RG('une usine'),20.5,24.5,0),('t8','À Lyon, '+RG('Julie'),24.6,27.65,4),('t9','Elle ne sait '+RG('pas'),27.7,29.45,4),('t10','Et '+RG('entre les deux ?'),29.55,31.55,0),
('t11','Apprendre '+RG('avec moi'),31.7,35.1,3),('t12','Ma '+RG('formation'),35.2,38.75,3),('t13','Pour '+RG('commencer'),38.85,41.0,3),
('t14','Ce que '+RG('tu fais'),41.1,44.65,0),('t15','Julie '+RG('voit ta vidéo'),44.75,46.3,0),('t16','Elle '+RG('achète'),46.4,48.65,0),('t17','Ton fournisseur '+RG('envoie'),48.75,51.5,0),
('t18','Il reste '+RG('20 €'),51.62,52.92,0),('t19','Mais '+RG('il y a les frais'),52.98,54.8,4),('t20','Pas de stock, '+RG('mais…'),54.9,58.1,0),('t21','Envoie '+RG('la vidéo'),58.2,60.7,0),('t22','Et s’il '+RG('te répond…'),60.8,63.5,0)]
ui+=''.join(f'    <div class="u bigw{" sombre" if g==4 else ""}" id="{i}">{"<span class=bd>"+t+"</span>" if g==3 else t}</div>\n' for i,t,_,_,g in TT)
# 1 · le marché
ui+=d('pan','panier',510,480,300)+'    <div class="u ctr gros" id="n1" style="left:510px;top:790px;font-size:200px">0</div>\n'+p('sec',510,1010,'chaque seconde, en France',50,'j')+d('k1','tee',150,560,190)+d('k2','billet',870,560,200)+tg('src',510,455,'source : Fevad 2025, voyages compris')
ui+='    <div class="u" id="chr" style="left:70px;top:550px;width:400px;height:400px">'+svg('chrono',400)+'<div id="aig" style="position:absolute;left:193px;top:96px;width:14px;height:122px;background:#E0402A;border-radius:8px;transform-origin:50% 120px"></div></div>\n    <div class="u ctr gros" id="n2" style="left:705px;top:600px;font-size:210px">100</div>\n'+p('n2t',705,830,'commandes',66,'j')
ui+=d('us','usine',285,520,410)+rd('usx',430,500,'non',ICX)+d('bou','boutique',745,530,390)+p('ust',285,960,'fabriquer',58)+p('bot',745,960,'vendre ✓',58,'v')
ui+='    <div class="u" id="fil" style="left:150px;top:716px;width:720px;height:14px;background:#141414;border-radius:8px;transform-origin:0 50%"></div>\n'+d('m1','usine',180,600,230)+d('m2','boutique',510,560,300)+d('m3','julie',845,600,230)+p('m1t',180,890,'l’usine',46)+p('m2t',510,900,'le vendeur',60,'j')+p('m3t',845,890,'le client',46)
# 2 · l'histoire
ui+=d('u2','usine',290,540,440)+d('lam','lampe',740,560,360)+p('u2t',290,1010,'Chine',56,'r')+p('p5',740,960,'5 €',110,'j')+tg('ex1',740,1130,'exemple')
ui+=d('lit','lit2',510,480,600).replace('style="','style="background:#34406B;border:8px solid #fff;border-radius:44px;overflow:hidden;')+p('chu',510,1110,'ne pas le réveiller',50)
ui+=d('jq','julieq',290,620,470)+'    <div class="u car" id="pen" style="left:530px;top:500px;width:390px;height:390px;border-radius:50%"><div style="left:62px;top:50px">'+svg('lampe',260)+'</div></div>\n'+rd('qq',850,850,'q','?')
ui+='    <div class="u" id="fil2" style="left:200px;top:740px;width:620px;height:0;border-top:14px dashed #141414"></div>\n'+d('e1','usine',185,600,270)+d('e3','julie',850,600,260)+p('e1t',185,900,'Chine',50,'r')+p('e3t',850,900,'Lyon',50,'r')+'    <div class="u ctr gros" id="eq" style="left:510px;top:640px;font-size:210px;color:#E0402A">?</div>\n'+d('e2','toi',510,540,370).replace('style="','style="background:#F6C21C;border:8px solid #141414;border-radius:40px;overflow:hidden;')+p('e2t',510,930,'TOI',96,'j')
# 3 · la pub : profil avec le lien en bio
ui+='''    <div class="u ecr" id="pro" style="left:270px;top:480px;width:480px;height:640px"><div><div style="left:149px;top:34px;width:150px;height:150px;border-radius:50%;border:7px solid #141414;background:#F6C21C;overflow:hidden;box-sizing:border-box">'''+svg('toi',138)+'''</div><div style="left:0;right:0;top:200px;text-align:center;font-weight:800;font-size:40px;letter-spacing:-.04em">@claudiomarcelly</div><div style="left:94px;top:262px;width:260px;height:20px;border-radius:10px;background:#DAD5CB"></div><div class="lien" id="lnk" style="left:34px;top:312px;width:380px;height:92px;font-size:46px;line-height:74px">lien dans ma bio</div>'''+''.join(f'<div style="left:{26+i*134}px;top:{440+j*96}px;width:126px;height:88px;border-radius:12px;background:{c}"></div>' for j in range(2) for i,c in enumerate(('#DFF1E6','#FBE0D9','#FEF3C7')))+'''</div></div>
    <div class="u" id="cur" style="left:600px;top:870px;width:130px;height:150px"><svg viewBox="0 0 100 116" width="130" height="150"><path d="M12 6 L12 88 L34 68 L50 106 L68 98 L52 62 L82 60 Z" fill="#fff" stroke="#141414" stroke-width="8" stroke-linejoin="round"/></svg></div>\n'''
ui+='    <div class="u car" id="fo" style="left:90px;top:480px;width:840px;height:450px"><div style="left:0;right:0;top:20px;text-align:center;font-weight:800;font-size:76px;letter-spacing:-.05em;color:#141414" id="nm">27 modules</div>'+''.join(f'<div class="mod" style="left:{36+(i%9)*84}px;top:{136+(i//9)*90}px"></div>' for i in range(27))+'</div>\n'
ui+=''.join(d(f'c{i}','appel',165+i*230,945,170) for i in range(4))+'    <div class="u" style="left:0;top:0"></div>\n'+p('ct',510,1120,'4 appels en tête-à-tête',50,'v')
ui+=d('gui','guide',510,480,470)+st('gra',510,740,'GRATUIT',110)+p('bio',510,1030,'lien dans ma bio',62,'r')
# 4 · la vente
for i,(im,t) in enumerate((('colis','commandes'),('lampeon','testes'),('camera','filmes'))):
    ui+=f'    <div class="u car" id="a{i}" style="left:{70+i*298}px;top:520px;width:282px;height:480px"><div style="left:{(266-216)//2}px;top:90px">{svg(im,216)}</div><div style="left:16px;top:10px;font-weight:800;font-size:64px;color:#E0402A">{i+1}</div><div style="left:0;right:0;top:350px;text-align:center;font-weight:800;font-size:{41 if i==0 else 54}px;letter-spacing:-.05em;color:#141414">{t}</div></div>\n'
ui+=d('jv','juliew',270,600,430)+d('phn','video',720,480,600)
ui+='''    <div class="u ecr" id="sho" style="left:280px;top:470px;width:460px;height:660px"><div><div style="left:0;right:0;top:0;height:78px;background:#F6C21C;text-align:center;font-weight:800;font-size:42px;line-height:78px;letter-spacing:-.04em">Ta boutique</div><div style="left:74px;top:90px">'''+svg('lampeon',280)+'''</div><div style="left:0;right:0;top:388px;text-align:center;font-weight:800;font-size:84px;letter-spacing:-.05em;line-height:1" id="p25">25 €</div><div class="lien" id="ach" style="left:44px;top:496px;width:340px;height:100px;font-size:56px;line-height:80px">Acheter</div></div></div>\n'''+tg('ex2',880,1010,'exemple')+rd('okk',800,560,'',OK)
ui+=d('bx','boite',280,640,400)+d('lb','lampe',280,480,240)+d('col','colis',280,640,360)+d('mai','maison',740,600,400)+p('mat',740,1010,'chez Julie',56,'v')+p('fot',280,1040,'ton fournisseur',50,'j')
# 5 · les frais
ui+='    <div class="u car" id="tic" style="left:210px;top:500px;width:600px;height:590px;font-weight:800;font-size:72px;letter-spacing:-.05em;color:#141414"><div style="left:40px;top:40px">Vente</div><div style="right:40px;top:40px">25 €</div><div style="left:40px;top:160px">Lampe</div><div style="right:40px;top:160px;color:#E0402A">− 5 €</div><div style="left:40px;right:40px;top:280px;border-top:9px dashed #141414"></div><div style="left:40px;top:350px;font-size:76px">Reste</div><div id="r20" style="right:40px;top:336px;font-size:112px;line-height:1;color:#2FA36B">20 €</div><div class="tag" style="left:40px;top:510px;font-size:30px;letter-spacing:0">// exemple</div></div>\n'
ui+='    <div class="u barre" id="bar" style="left:80px;top:560px;width:860px;height:210px"><div style="left:0;top:0;width:844px;height:194px;background:#9BD9B0"></div><div id="bp" style="right:0;top:0;width:430px;height:194px;background:#E0402A;transform-origin:100% 50%"></div><div id="bf" style="right:430px;top:0;width:230px;height:194px;background:#F08A5D;transform-origin:100% 50%"></div><div id="b20" style="left:32px;top:62px;font-size:66px;line-height:1">20 €</div><div class="u" id="bpt" style="right:130px;top:62px;font-size:66px;line-height:1;color:#fff">la pub</div><div class="u" id="bft" style="right:460px;top:70px;font-size:52px;line-height:1">les frais</div></div>\n'+p('res',250,840,'ce qui reste, c’est à toi',54,'v').replace('left:250px','left:510px')
ui+=tg('ex3',510,960,'exemple').replace('#141414','#fff')+d('pil','pile',285,520,390)+rd('pix',430,490,'non',ICX)+d('ent','entrepot',745,520,390)+rd('enx',885,490,'non',ICX)+p('pit',285,940,'stock',58)+p('ett',745,940,'entrepôt',58)+st('tra2',510,690,'DU VRAI TRAVAIL',92)
# 6 · fin
ui+='    <div class="u car" id="vid" style="z-index:5;left:90px;top:530px;width:330px;height:500px;overflow:hidden"><i class="pv" style="display:block;left:0;top:0;width:314px;height:360px;background-size:cover"></i><div style="left:0;right:0;bottom:0;background:#fff;padding:14px 0 18px;text-align:center;font-weight:800;font-size:46px;line-height:1.05;letter-spacing:-.05em;color:#141414">Ton 1er argent<br>en 2027</div></div>\n'+d('ami','ami',735,540,390)+p('amt',735,960,'ton ami',58,'v')
ui+='    <div class="u" id="am2" style="left:75px;top:560px;width:170px;height:170px;border:7px solid #141414;border-radius:50%;overflow:hidden;background:#DFF1E6;box-sizing:border-box">'+svg('ami',156)+'</div>\n    <div class="u bul" id="b1" style="left:265px;top:530px;background:#fff">Le dropshipping<br>est mort.</div>\n    <div class="u bul" id="b2" style="left:600px;top:850px;background:#F6C21C;padding:34px 50px 38px"><span class="pt"></span><span class="pt"></span><span class="pt"></span></div>\n'
a=h.index('    <!-- 1 · accroche (= dernière image) -->'); b=h.index('  </div>\n</div>\n\n<script>'); h=h[:a]+ui+h[b:]
a=h.index('  const TITRES = '); b=h.index('  // SC(fin, [[élément')
pre=h[h.index('  const tImg = 180.5;'):b].replace('const tImg = 180.5','const tImg = DURATION - 0.45')
c=h.index('  const SC = (fin, l)'); d=h.index('  const OUVRE ='); sc=h[c:d]
js='  const TITRES = '+json.dumps([[i,t,f] for i,_,t,f,_ in TT])+';\n  // SCÈNES (temps en secondes, relevés sur Audio/words-final.json)\n'+pre+sc+r'''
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
  TITRES.forEach(([id, t, fin]) => TI("#" + id, t, fin));
  // ---------- 1 · le marché ----------
  BG(2, 10.2); SC(13.8, [["pan", 10.45], ["src", 11.3, "doux"], ["n1", 11.5, "pop", "coins"], ["k1", 12.05, "g"], ["k2", 12.35, "d"], ["sec", 12.8]]);
  ROLLF("n1", 0, 100, 11.5, 0.6, (v) => "+ de " + Math.round(v)); PULSE("#pan", 11.1, 1.07);
  SC(16.2, [["chr", 13.85], ["n2", 13.95], ["n2t", 14.6]]); ROLLF("n2", 0, 300, 13.95, 1.7, (v) => Math.round(v), "none"); tl.fromTo("#aig", { rotation: 0 }, { rotation: 360, duration: 1.7, ease: "none", immediateRender: false }, 13.95); [14, 14.55, 15.1].forEach((t) => SFX("tick", t, -15)); PULSE("#n2", 15.68, 1.15); SFX("ding1", 15.68, -17);
  BG(1, 16.1); SC(18.35, [["us", 16.3, "g"], ["ust", 16.7], ["usx", 17.3, "x", "error"], ["bou", 17.5, "d"], ["bot", 17.8]]); tl.fromTo("#us", { filter: "grayscale(0)" }, { filter: "grayscale(1)", duration: 0.2, immediateRender: false }, 17.35);
  SC(20.45, [["m1", 18.4, "pop", "", 20.45], ["m3", 18.5], ["m1t", 18.6], ["m3t", 18.65], ["m2", 18.9, "haut"], ["m2t", 19.1]]); ON("#fil", 18.45, { d: 0.2 }); OFF("#fil", 20.25); PULSE("#m2", 19.8, 1.1);
  // ---------- 2 · la lampe et Julie ----------
  SC(24.55, [["u2", 20.6, "g"], ["u2t", 20.95], ["lam", 22.5, "pop", "shimmer"], ["p5", 23.6, "x", "coins"], ["ex1", 23.75, "doux"]]); BOUGE("#u2", 21.8); SFX("scratch", 21.8, -22); PULSE("#lam", 23.0, 1.07);
  BG(4, 24.5); SC(27.7, [["lit", 24.65, "bas"], ["chu", 26.4]]); PULSE("#lit", 25.6, 1.04); PULSE("#chu", 27.0, 1.06);
  SC(29.5, [["jq", 27.75, "g"], ["pen", 28.4, "pop"], ["qq", 28.95, "x", "boing"]]);
  BG(1, 29.4); SC(31.65, [["e1", 29.6, "g"], ["e1t", 29.75], ["e3", 29.95, "d"], ["e3t", 30.1], ["eq", 30.25, "pop", "", 31.05], ["e2", 31.02, "bas", "kaching"], ["e2t", 31.15, "pop", "ding2"]]); ON("#fil2", 30.1, { d: 0.2 }); OFF("#fil2", 31.45);
  // ---------- 3 · la pub ----------
  FLIP(31.75, "chemise", "#1F6F78"); BG(3, 31.55); SC(35.15, [["pro", 31.85, "bas"], ["cur", 33.4, "d"]]); PULSE("#lnk", 32.8, 1.1); tl.to("#cur", { x: -30, y: -10, scale: 0.86, duration: 0.12, yoyo: true, repeat: 1 }, 34.2); PULSE("#lnk", 34.28, 1.14); SFX("uipop", 34.28, -13); SFX("ding1", 34.4, -18);
  SC(38.8, [["fo", 35.25, "bas"], ["c0", 37.55, "pop", "tick"], ["c1", 37.7, "pop", "tick"], ["c2", 37.85, "pop", "tick"], ["c3", 38.0, "pop", "tick"], ["ct", 38.1]]);
  tl.set(".mod", { scale: 0 }, 0); tl.fromTo(".mod", { scale: 0 }, { scale: 1, duration: 0.2, ease: SPRING, stagger: 0.04, immediateRender: false }, 35.7); [0, 5, 10, 15, 20, 25].forEach((i) => SFX("tick", 35.7 + i * 0.04, -17)); ROLLF("nm", 0, 27, 35.7, 1.1, (v) => Math.round(v) + " modules", "none"); PULSE("#nm", 36.85, 1.1);
  SC(41.05, [["gui", 38.95], ["gra", 40.4, "st"], ["bio", 39.6]]); BOUGE("#gui", 39.8);
  // ---------- 4 · la vente ----------
  FLIP(41.15, "sweat", "#D59A2E"); BG(2, 41.0); SC(44.7, [["a0", 41.85, "g"], ["a1", 42.95], ["a2", 43.8, "d", "shutter"]]); PULSE("#a0", 42.4, 1.05); PULSE("#a1", 43.3, 1.05); PULSE("#a2", 44.2, 1.05);
  SC(46.35, [["phn", 44.85, "d"], ["jv", 45.05, "g"]]); BOUGE("#phn", 45.7); SFX("notif", 45.7, -18);
  SC(48.7, [["sho", 46.45, "bas"], ["okk", 47.35, "x"], ["ex2", 47.7, "doux"]]); tl.to("#ach", { keyframes: [{ scale: 0.88, duration: 0.08 }, { scale: 1, duration: 0.25, ease: SPRING }] }, 47.05); SFX("uipop", 47.05, -13); PULSE("#p25", 47.8, 1.25); SFX("kaching", 47.8, -15);
  SC(51.6, [["bx", 48.85, "g", "", 49.75], ["lb", 49.0, "haut", "", 49.7], ["fot", 49.1, "pop"], ["mai", 50.1, "d"], ["mat", 50.75]]); tl.to("#lb", { y: 190, scale: 0.55, duration: 0.3, ease: "power2.in" }, 49.4);
  ON("#col", 49.62, FORME.pop); SFX("stamp", 49.65, -18); tl.to("#col", { x: 330, y: 40, scale: 0.5, duration: 0.6, ease: "power2.inOut" }, 50.35); SFX("whoosh-out", 50.35, -18); PULSE("#mai", 50.95, 1.06); SFX("ding2", 50.95, -17); OFF("#col", 51.4, { x: 330, y: 40, s: 0.5 });
  // ---------- 5 · les frais ----------
  BG(1, 51.5); SC(52.95, [["tic", 51.6, "bas"]]); PULSE("#r20", 52.15, 1.2); SFX("coins", 52.15, -18);
  BG(4, 52.9); SC(54.85, [["bar", 52.95], ["res", 54.3], ["ex3", 53.5, "doux"]]); tl.set("#bp, #bf", { scaleX: 0 }, 0); hide("#bpt"); hide("#bft"); tl.set("#b20", { textContent: "20 €" }, 0); tl.set("#b20", { textContent: "?" }, 53.75); tl.to("#bp", { scaleX: 1, duration: 0.35, ease: "power3.out" }, 53.4); tl.to("#bpt", { autoAlpha: 1, duration: 0.12 }, 53.5); SFX("slice", 53.4, -14); tl.to("#bf", { scaleX: 1, duration: 0.3, ease: "power3.out" }, 53.75); tl.to("#bft", { autoAlpha: 1, duration: 0.12 }, 53.85); SFX("slice", 53.75, -14); tl.to("#bpt, #bft", { autoAlpha: 0, duration: 0.15 }, 54.65);
  BG(1, 54.8); SC(58.15, [["pil", 54.95, "g"], ["pit", 55.1], ["pix", 55.45, "x", "error"], ["ent", 55.8, "d"], ["ett", 55.95], ["enx", 56.35, "x", "error"], ["tra2", 57.3, "st"]]); tl.to("#pil, #ent", { opacity: 0.45, duration: 0.2 }, 57.2); tl.set("#pil, #ent", { opacity: 1 }, 0);
  // ---------- 6 · l'ami ----------
  BG(2, 58.1); SC(60.75, [["vid", 58.3, "g"], ["ami", 59.1, "d"], ["amt", 59.4]]); tl.to("#vid", { x: 480, y: 45, scale: 0.3, rotation: 8, duration: 0.5, ease: "power2.inOut" }, 59.8); SFX("whoosh-out", 59.8, -18); SFX("notif", 60.25, -17); PULSE("#ami", 60.25, 1.08);
  BG(1, 60.7); SC(63.55, [["am2", 60.95], ["b1", 61.9, "g", "notif"], ["b2", 63.0, "d", "pop"]]); BOUGE("#b1", 62.55); tl.fromTo(".pt", { y: 0 }, { y: -16, duration: 0.13, yoyo: true, repeat: 1, stagger: 0.08, immediateRender: false }, 63.2);
  // boucle
  CAM(tImg - 0.3, { s: 1, x: 0, y: 0, d: 0.6 });
  tl.fromTo("#fan", { autoAlpha: 0, x: 0, y: 60, scale: 1 }, { autoAlpha: 1, y: 0, duration: 0.36, ease: "power3.out", immediateRender: false }, tImg);
  tl.fromTo("#title", { autoAlpha: 0, x: 0, y: 30, scale: 0.92 }, { autoAlpha: 1, x: 0, y: 0, scale: 1, duration: 0.36, ease: SPRING, immediateRender: false }, tImg + 0.02); NET("#title", tImg + 0.02, 8, 0.25);
  SHOW0("#title"); SHOW0("#fan");
  [[1.6, "wow", "repos"], [2.75, "content", "pointe"], [3.85, "malin", "repos"], [5.25, "refus", "croise"], [7.1, "refus", "repos"], [8.4, "sceptique", "pointe"], [9.3, "refus", "croise"], [10.4, "parle", "pointe"], [12.0, "wow", "repos"], [13.8, "parle", "pointe"], [15.3, "surpris", "repos"], [16.3, "malin", "croise"], [18.4, "determine", "pointe"], [19.8, "content", "salue"], [20.6, "parle", "repos"], [22.4, "content", "pointe"], [23.6, "wow", "repos"], [24.7, "inquiet", "repos"], [26.4, "sceptique", "croise"], [27.8, "question", "repos"], [29.6, "parle", "pointe"], [31.05, "content", "salue"], [32.3, "content", "repos"], [33.7, "insiste", "pointe"], [35.3, "content", "repos"], [37.3, "parle", "pointe"], [38.9, "malin", "repos"], [40.0, "wow", "salue"], [41.3, "determine", "pointe"], [43.0, "parle", "repos"], [43.9, "content", "pointe"], [44.9, "surpris", "repos"], [46.5, "content", "salue"], [47.8, "wow", "repos"], [48.9, "parle", "pointe"], [50.2, "content", "repos"], [51.7, "malin", "pointe"], [53.0, "inquiet", "repos"], [54.95, "refus", "croise"], [56.9, "determine", "pointe"], [58.3, "content", "salue"], [59.6, "parle", "repos"], [60.9, "sceptique", "croise"], [62.4, "refus", "repos"], [63.15, "malin", "repos"], [DURATION - 0.5, INIT_EXPR, INIT_POSE]].forEach(([t, e, p]) => ACT(t - 0.06, e, p));
  LOOK(0, 0, -9); [[1.7, -4], [2.8, 4], [3.9, 0], [5.9, -6], [7.1, 6], [8.4, 0], [10.5, 0], [12.1, -6], [12.5, 6], [13.9, -5], [15.6, 5], [16.4, -5], [17.6, 5], [18.95, 0], [20.7, -5], [22.6, 5], [24.7, 0], [27.8, -5], [28.5, 6], [29.7, -6], [30.0, 6], [31.05, 0], [31.95, 0], [33.5, 4], [35.4, 0], [37.6, -4], [39.0, 0], [41.9, -6], [43.0, 0], [43.9, 6], [44.9, 5], [46.5, 0], [48.9, -5], [50.4, 5], [51.7, 3], [53.4, 5], [55.0, -5], [55.9, 5], [57.3, 0], [58.4, -5], [59.2, 5], [61.0, -5], [63.05, 5]].forEach(([t, x], i, l) => { LOOK(t, x, -8); const n = l[i + 1] ? l[i + 1][0] : DURATION - 0.5; if (n - t > 1.5) LOOK(t + 0.95, 0, -3); }); LOOK(DURATION - 0.5, 0, -9);

'''
b=h.index('  for (let i = 1; i < GK.length; i++) { const d = Math.hypot'); h=h[:a]+js.replace('scaleX: 0, duration: 0.4, ease: "power2.inOut" }, tImg + 0.06','scaleX: 0, duration: 0.3, ease: "power2.inOut" }, tImg + 0.06')+h[b:]
h=re.sub(r'const INIT_EXPR = "\w+", INIT_POSE = "\w+";','const INIT_EXPR = "content", INIT_POSE = "pointe";',h)
h=h.replace('TI("#t1"','TI("#t1"')
open(P+'2026-12-29_dropshipping-pub-formation/index.html','w',encoding='utf-8').write(h)
