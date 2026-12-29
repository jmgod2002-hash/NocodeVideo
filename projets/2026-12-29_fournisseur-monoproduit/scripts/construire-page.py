# page complète, calée sur la prise 2. Part de la page « dropshipping et formation » (personnage, caméra, outils d'animation)
import re,sys,json,os
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ICI); from dess8 import svg,D
P=os.path.join(ICI,'..','..')
h=open(P+'/2026-12-29_dropshipping-pub-formation/index.html',encoding='utf-8').read()
h=h.replace('<title>Dropshipping et formation</title>','<title>Fournisseur et monoproduit</title>').replace('#D59A2E','#3D6FB4')
a=h.index('  /* ===== Dropshipping · scène'); b=h.index('  /* barre de progression (haut) */')
css='''  /* ===== Fournisseur et monoproduit · scène signature : trois étiquettes de prix en escalier ===== */
  .ph { box-sizing:border-box; background:#fff; border:7px solid #141414; border-radius:26px; padding:16px; box-shadow:12px 10px 0 rgba(20,20,20,.2); }
  .ph > i { display:block; width:100%; height:100%; border-radius:12px; background-size:cover; }
  .ph::after { content:""; position:absolute; left:50%; top:-26px; width:150px; height:46px; margin-left:-75px; background:rgba(246,194,28,.88); transform:rotate(-3deg); }
  .pS { background-image:url(photos/shopify.jpg); background-position:50% 52%; }
  #title.bigw { font-size:112px; top:262px; }
  .ecr { box-sizing:border-box; background:#141414; border-radius:52px; } .ecr > div { position:absolute; inset:16px; border-radius:38px; background:#fff; overflow:hidden; } .ecr > div > * { position:absolute; }
  .car { box-sizing:border-box; background:#fff; border:8px solid #141414; border-radius:32px; box-shadow:12px 10px 0 rgba(20,20,20,.18); font-weight:800; letter-spacing:-.05em; color:#141414; } .car > * { position:absolute; }
  .lien { background:#E0402A; color:#fff; border:7px solid #141414; border-radius:22px; font-weight:800; letter-spacing:-.04em; text-align:center; box-sizing:border-box; white-space:nowrap; }
  .mar { box-sizing:border-box; border:8px solid #141414; border-radius:26px 26px 0 0; font-weight:800; letter-spacing:-.05em; text-align:center; color:#141414; transform-origin:50% 100%; white-space:nowrap; }
  .mar b { display:block; font-size:104px; line-height:1; padding-top:26px; } .mar span { display:block; font-size:92px; line-height:1.05; }
  .mod { position:absolute; width:78px; height:78px; box-sizing:border-box; border:6px solid #141414; border-radius:14px; background:#F6C21C; }
  .pt { display:inline-block; width:44px; height:44px; border-radius:50%; background:#E0402A; margin:0 14px; }
  .cl { left:0; right:0; text-align:center; }
'''
h=h[:a]+css+h[b:]
use=lambda i:f'<svg viewBox="0 0 64 64"><use href="#{i}"/></svg>'
ICX=use('i-x'); OK=use('i-check'); RG=lambda t:f'<span class="it">{t}</span>'
def u(i,x,y,w,hh,inner='',c='',s=''): return f'    <div class="u {c}" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;{s}">{inner}</div>\n'
rd=lambda i,cx,top,c,k:f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="rond {c}">{k}</div></div>\n'
d=lambda i,n,cx,top,w,s='':u(i,round(cx-w/2),top,w,w,svg(n,w),'',s)
p=lambda i,cx,top,t,fs=62,c='':f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="bdg {c}" style="font-size:{fs}px">{t}</div></div>\n'
st=lambda i,cx,top,t,fs=62:f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="stamp" style="font-size:{fs}px">{t}</div></div>\n'
tg=lambda i,cx,top,t,col='#141414':f'    <div class="u ctr" id="{i}" style="left:{cx}px;top:{top}px"><div class="tag" style="font-size:30px;color:{col}">// {t}</div></div>\n'
gr=lambda i,cx,top,t,fs,col='#141414':f'    <div class="u ctr gros" id="{i}" style="left:{cx}px;top:{top}px;font-size:{fs}px;color:{col}">{t}</div>\n'
ab=lambda x,y,t,s='':f'<div style="left:{x}px;top:{y}px;{s}">{t}</div>'
TT=[('t1','Où trouver '+RG('le bon ?'),5.2,8.2,0),('t2','Exemple : '+RG('une gourde'),8.28,11.45,0),('t3','Boutique '+RG('monoproduit'),11.5,13.68,0),
('t4','Outil '+RG('n° 1'),13.72,16.45,0),('t5','Envoie '+RG('la photo'),16.5,19.28,0),('t6','Des stocks '+RG('en Europe'),19.34,21.08,0),('t7','Pour '+RG('débuter'),21.12,22.7,0),
('t8','Outil '+RG('n° 2'),22.75,24.88,0),('t9','Compare '+RG('les vendeurs'),24.93,26.42,0),('t10','En quelques '+RG('clics'),26.46,28.32,0),('t11','Mais souvent, '+RG('de Chine'),28.38,30.56,0),
('t12','Et depuis '+RG('novembre'),30.62,33.08,4),('t13','5 € '+RG('par type d’article'),33.12,35.42,4),
('t14','Besoin '+RG('d’aide ?'),35.5,38.82,3),('t15','Ma '+RG('formation'),38.86,39.96,3),('t16','Pour '+RG('commencer'),40.0,41.52,3),
('t17','Outil '+RG('n° 3'),41.6,44.46,0),('t18','Il surveille '+RG('à ta place'),44.5,46.74,0),('t19','Mais pas '+RG('au début'),46.78,49.2,0),
('t20','Rien ne remplace '+RG('le test'),49.26,51.4,0),('t21','Commande-la '+RG('pour toi'),51.45,52.72,0),('t22','Si elle '+RG('fuit…'),52.76,55.16,0),
('t23','Conseil '+RG('monoproduit'),55.22,57.08,0),('t24','Un 2e '+RG('fournisseur'),57.12,58.84,0),('t25','Dès que '+RG('ça se vend'),58.88,61.64,0),
('t26','Enregistre '+RG('la vidéo'),61.7,64.14,0),('t27','Au début, '+RG('ta boutique…'),64.2,66.78,0)]
ui='    <!-- 1 · accroche (= dernière image) -->\n    <div class="u bigw deux" id="title">1 seul produit,<br><span class="it">1 seul fournisseur</span></div>\n'
ui+=''.join(f'    <div class="u bigw{" sombre" if g==4 else ""}" id="{i}">{"<span class=bd>"+t+"</span>" if g==3 else t}</div>\n' for i,t,_,_,g in TT)
ui+=u('ph0',80,570,480,560,'<i class="pS"></i>','ph')+d('g0','gourde',750,590,380)+p('g0t',750,1000,'× 1',84,'j')
ui+=d('f0','entrepot',762,590,330)+p('f0t',762,1000,'× 1',84,'j')+rd('f0x',900,540,'non',ICX)+d('b0','boutique',510,520,580)+st('fer',510,770,'FERMÉ',150)
# 2 · escalier des prix
def esc(pre,top,noms):
    o=''
    for k,(x,hh,pr,c) in enumerate(((85,250,'0 €','#9BD9B0'),(375,250,'0 €','#9BD9B0'),(665,520,'27 $','#F08A5D'))): o+=u(f'{pre}{k}',x,top-hh,270,hh,f'<b>{pr}</b><span>{noms[k]}</span>','mar',f'background:{c};')
    return o+u(pre+'s',60,top,900,14,'','','background:#141414;border-radius:8px;transform-origin:0 50%;')
ui+=esc('e',1120,'???').replace('// ','')+tg('ed',510,1150,'par mois, prix de décembre 2026')
# 3 · l'exemple
ui+=d('go','gourde',290,560,430)+d('ch','chien',735,600,400)+tg('ex1',290,1010,'exemple')+p('rie',510,1060,'et rien d’autre',58)
ui+=u('sho',270,480,480,660,'<div>'+ab(0,0,'Ta boutique','right:0;height:84px;background:#F6C21C;text-align:center;font-weight:800;font-size:46px;line-height:84px;letter-spacing:-.04em')+ab(79,104,svg('gourde',290))+ab(0,410,'1 produit','right:0;text-align:center;font-weight:800;font-size:84px;letter-spacing:-.05em;line-height:1')+'<div class="lien" style="left:54px;top:518px;width:340px;height:96px;font-size:54px;line-height:76px">Acheter</div></div>','ecr')
# 4 · CJ
ui+=gr('z1',510,540,'0 €',300)+p('z1m',510,850,'d’abonnement',58)+p('cj',510,970,'CJ Dropshipping',96,'j')+tg('dt1',510,1150,'prix de décembre 2026')
ui+=u('tel',95,520,320,560,'<div>'+ab(30,60,svg('gourde',228))+ab(112,430,'','width:64px;height:64px;border-radius:50%;background:#fff;border:9px solid #E0402A')+'</div>','ecr')+d('ent','entrepot',715,560,430)+p('entt',715,1010,'CJ cherche',60,'j')+u('env',195,640,150,150,svg('gourde',150),'','background:#fff;border:6px solid #141414;border-radius:20px;')
ui+=d('lou','loupe',650,600,380)+rd('lok',880,520,'',OK)
ui+=d('eur','europe',300,590,400)+d('en2','entrepot',735,570,400)+p('eut',510,1020,'livraison plus courte',62,'v')
ui+=u('ccj',210,500,600,510,ab(0,40,'CJ','right:0;text-align:center;font-size:230px;line-height:1')+ab(0,290,'0 € par mois','right:0;text-align:center;font-size:76px;line-height:1')+ab(0,400,'stocks en Europe','right:0;text-align:center;font-size:58px;line-height:1;color:#2FA36B'),'car')+st('cho',510,1035,'MON CHOIX',110)
# 5 · DSers
ui+=u('m1',90,600,250,300,ab(0,40,'CJ','right:0;text-align:center;font-size:120px;line-height:1')+ab(0,190,'0 €','right:0;text-align:center;font-size:72px;line-height:1'),'car','background:#EDE9E1;')+u('m2',380,520,550,480,ab(0,40,'0 €','right:0;text-align:center;font-size:230px;line-height:1')+'<div id="dsn" class="cl" style="top:310px;font-size:118px;line-height:1;color:#E0402A">DSers</div>','car')+tg('dt2',510,1040,'prix de décembre 2026')
for i,(pr,e) in enumerate((('8 €',3),('6 €',5),('7 €',4))):
    ui+=u(f'v{i}',75+i*295,540,270,470,ab(47,24,svg('gourde',160))+ab(0,205,pr,'right:0;text-align:center;font-size:100px;line-height:1')+ab(0,325,'★'*e+'<span style="color:#D8D3CA">'+'★'*(5-e)+'</span>','right:0;text-align:center;font-size:46px;line-height:1;color:#F0A81C;letter-spacing:-.02em')+ab(0,390,f'vendeur {i+1}','right:0;text-align:center;font-size:42px;line-height:1'),'car')
ui+=rd('vok',640,480,'',OK)+tg('ex2',250,1070,'exemple')
ui+=u('cmd',170,560,680,430,ab(40,36,svg('gourde',190))+ab(236,62,'Commande n° 1','font-size:52px;white-space:nowrap')+ab(236,140,'1 gourde','font-size:52px;color:#6B675F')+'<div class="lien" id="btc" style="left:40px;top:262px;width:584px;height:120px;font-size:66px;line-height:102px">Commander</div>','car')
CUR='<svg viewBox="0 0 100 116" width="150" height="174"><path d="M12 6 L12 88 L34 68 L50 106 L68 98 L52 62 L82 60 Z" fill="#fff" stroke="#141414" stroke-width="8" stroke-linejoin="round"/></svg>'
ui+=u('cu2',640,890,150,174,CUR)+rd('cok',830,500,'',OK)
ui+=d('ucn','usine',235,560,330)+p('ucnt',235,910,'Chine',62,'r')+d('mfr','maison',795,570,310)+p('mfrt',795,910,'ton client',58,'v')+u('rou',330,1040,400,0,'','','border-top:14px dashed #141414;')+d('av','avionc',330,930,220)
# 6 · les taxes
ui+=d('coc','colis',510,540,440)+p('coct',510,1020,'petit colis de Chine',62)
ui+=gr('cinq',510,500,'5 €',340,'#F6C21C')+p('tx3',300,860,'3 € douane',66)+p('tx2',735,860,'2 € traitement',58)+p('txt',510,990,'pour chaque type d’article',60,'r')+tg('src',510,1110,'source : economie.gouv.fr, hors TVA','#fff')
# 7 · la pub
ui+=u('pro',270,480,480,640,'<div>'+ab(149,34,svg('toi',138),'width:150px;height:150px;border-radius:50%;border:7px solid #141414;background:#F6C21C;overflow:hidden;box-sizing:border-box')+ab(0,200,'@claudiomarcelly','right:0;text-align:center;font-weight:800;font-size:40px;letter-spacing:-.04em')+ab(94,262,'','width:260px;height:20px;border-radius:10px;background:#DAD5CB')+'<div class="lien" id="lnk" style="left:34px;top:312px;width:380px;height:92px;font-size:46px;line-height:74px">lien dans ma bio</div>'+''.join(ab(26+i*134,440+j*96,'',f'width:126px;height:88px;border-radius:12px;background:{c}') for j in range(2) for i,c in enumerate(('#DFF1E6','#FBE0D9','#FEF3C7')))+'</div>','ecr')+u('cur',600,870,150,174,CUR)
ui+=u('fo',90,520,840,450,'<div class="cl" style="top:20px;font-size:76px">27 modules</div>'+''.join(f'<div class="mod" style="left:{36+(i%9)*84}px;top:{136+(i//9)*90}px"></div>' for i in range(27)),'car')+p('ct',510,1010,'+ 4 appels avec moi',62,'v')
ui+=d('gui','guide',510,490,470)+st('gra',510,740,'GRATUIT',110)+p('bio',510,1030,'lien dans ma bio',62,'r')
# 8 · AutoDS
ui+=gr('z3',510,540,'0 $',270)+p('z3m',510,830,'par mois environ',58)+p('au',510,960,'AutoDS',120,'j')+tg('dt3',510,1140,'prix de décembre 2026')
ui+=u('sur',100,490,820,620,ab(40,26,'AutoDS','font-size:64px;line-height:1')+'<div id="led" style="right:44px;top:34px;width:44px;height:44px;border-radius:50%;background:#2FA36B;border:6px solid #141414"></div>'+ab(0,112,'','right:0;border-top:7px solid #141414')
 +ab(40,150,'Prix','font-size:62px;line-height:1')+ab(210,136,'<svg width="560" height="190" viewBox="0 0 560 190"><path id="cou" pathLength="1" d="M10 150 L100 120 L180 134 L270 70 L350 92 L450 34 L545 52" fill="none" stroke="#E0402A" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>')
 +ab(40,384,'Stock','font-size:62px;line-height:1')+ab(236,366,'','width:520px;height:92px;border:7px solid #141414;border-radius:18px;box-sizing:border-box')+'<div id="jau" style="left:243px;top:373px;width:506px;height:78px;border-radius:11px;background:#9BD9B0;transform-origin:0 50%"></div>'+'<div class="cl" id="ale" style="top:496px;font-size:58px;line-height:1;color:#2FA36B">tu es prévenu</div>','car')
for i in range(3): ui+=u(f'n{i}',110,520+i*165,560,140,ab(28,24,svg('panier',76))+ab(132,30,f'Vente n° {i+1}','font-size:66px;line-height:1;white-space:nowrap'),'car')
ui+=p('apr',480,1040,'ensuite, AutoDS',66,'j')+rd('nok',800,690,'',OK)
# 9 · le test
for i,(n,x) in enumerate((('CJ',80),('DSers',370),('AutoDS',660))): ui+=u(f'o{i}',x,560,260,200,f'<div class="cl" style="top:56px;font-size:{(100,74,60)[i]}px;line-height:92px">{n}</div>','car')
ui+=st('tes',510,860,'LE TEST D’ABORD',80)
ui+=d('bo','boite',510,660,440)+d('gb','gourde',510,480,300)+p('chz',510,1090,'chez toi',58,'j')
ui+=d('fu','fuite',280,560,420)+p('fut',280,1000,'chez toi',60,'j')+d('jq','julieq',740,560,400)+p('jqt',740,1000,'ta cliente',60,'v')+u('avi',600,480,330,96,'<div class="cl" style="top:12px;font-size:56px;line-height:1;color:#F0A81C;letter-spacing:-.02em">★<span style="color:#D8D3CA">★★★★</span></div>','car')+d('fu2','gourde',510,1000,10)
# 10 · monoproduit
ui+=d('mg','gourde',510,520,440)+p('mgt',510,990,'1 seul produit',72,'j')
ui+=d('s1','entrepot',270,560,360)+p('s1t',270,940,'fournisseur 1',52)+rd('s1x',410,530,'non',ICX)+d('s2','entrepot',745,560,360)+p('s2t',745,940,'fournisseur 2',52,'v')+rd('s2k',885,530,'',OK)
ui+=u('eta',70,930,880,30,'','','background:#C98B5A;border:7px solid #141414;border-radius:10px;box-sizing:border-box;')+d('r1','gourde',215,640,290)+d('r2','gamelle',510,665,280)+d('r3','laisse',805,640,280)+p('r1t',215,990,'gourde',54,'j')+p('r2t',510,990,'gamelle',54)+p('r3t',805,990,'laisse',54)
# 11 · fin
ui+=d('sig','signet',510,500,520)+p('sit',510,1060,'pour le jour J',66,'j')
ui+=d('bf','boutique',510,500,460)+f'    <div class="u ctr" id="dots" style="left:510px;top:1020px;white-space:nowrap"><span class="pt"></span><span class="pt"></span><span class="pt"></span></div>\n'
a=h.index('    <!-- 1 · accroche (= dernière image) -->'); b=h.index('  </div>\n</div>\n\n<script>'); h=h[:a]+ui+h[b:]
a=h.index('  const TITRES = '); b=h.index('  for (let i = 1; i < GK.length; i++) { const d = Math.hypot')
out=h[h.index('  const tImg = DURATION'):h.index('  // ---------- accroche')]
ACTS=[[1.3,'parle','repos'],[2.6,'sceptique','croise'],[3.8,'panique','repos'],[5.3,'malin','pointe'],[6.8,'parle','repos'],[8.4,'parle','pointe'],[10.2,'content','repos'],[11.7,'determine','pointe'],[13.8,'wow','repos'],[15.2,'content','salue'],[16.6,'parle','pointe'],[18.3,'surpris','repos'],[19.5,'content','pointe'],[21.2,'malin','repos'],[22.2,'content','pointe'],[22.9,'wow','repos'],[24.1,'parle','pointe'],[25.1,'sceptique','repos'],[26.6,'content','pointe'],[28.5,'inquiet','croise'],[30.7,'sceptique','repos'],[33.2,'insiste','pointe'],[34.6,'inquiet','repos'],[35.8,'content','salue'],[37.6,'insiste','pointe'],[39.0,'content','repos'],[40.4,'wow','salue'],[41.8,'surpris','repos'],[43.6,'parle','pointe'],[44.7,'content','repos'],[46.9,'malin','pointe'],[47.8,'refus','croise'],[49.4,'determine','pointe'],[51.0,'insiste','repos'],[51.6,'parle','pointe'],[52.9,'inquiet','repos'],[54.0,'panique','repos'],[55.4,'malin','pointe'],[57.2,'determine','repos'],[58.9,'content','pointe'],[60.4,'wow','repos'],[61.8,'insiste','pointe'],[63.1,'content','salue'],[64.4,'sceptique','repos'],[65.6,'malin','croise']]
LK=[[0.6,5],[1.8,5],[2.7,5],[3.8,0],[5.3,-5],[6.9,-3],[7.7,5],[9.8,-5],[10.3,5],[11.7,0],[13.8,0],[16.6,-6],[17.7,5],[19.5,5],[20.1,-5],[21.2,0],[22.9,-4],[23.3,4],[25.1,-6],[25.6,0],[26.0,5],[26.6,0],[28.5,-5],[29.8,5],[30.8,0],[33.2,0],[36.0,0],[37.8,4],[39.0,0],[41.8,0],[44.7,-4],[45.3,4],[46.9,-3],[47.8,5],[49.4,-5],[50.2,5],[51.6,0],[52.9,-5],[53.9,5],[55.4,0],[57.2,-5],[57.7,5],[59.0,-5],[60.5,0],[61.3,5],[61.8,0],[64.4,0]]
js='  const TITRES = '+json.dumps([[i,t,f] for i,_,t,f,_ in TT])+';\n  // SCÈNES (temps en secondes, relevés sur Audio/words-final.json)\n'+out+r'''  // ---------- accroche ----------
  const GRIS = (sel, t, v = 1) => tl.fromTo(sel, { filter: "grayscale(0)", opacity: 1 }, { filter: "grayscale(1)", opacity: v, duration: 0.2, immediateRender: false }, t);
  CAM(0.02, { s: 1.03, y: -8, d: 3.6, e: "sine.inOut" });
  PULSE("#g0", 0.5, 1.1); OFF("#g0", 1.1, { x: 300 }); OFF("#g0t", 1.1, { x: 300 });
  SC(3.7, [["f0", 1.2, "d"], ["f0t", 1.64, "pop", "ding1"], ["f0x", 2.6, "x", "error"]]); GRIS("#f0", 2.65); BOUGE("#f0", 2.65); OFF("#ph0", 3.5); OUT("#title", 4.85, 0.18);
  SC(5.15, [["b0", 3.62, "bas"], ["fer", 4.3, "st"]]); GRIS("#b0", 4.42);
  TITRES.forEach(([id, t, fin]) => TI("#" + id, t, fin));
  // ---------- escalier des prix ----------
  BG(2, 5.1); const MONTE = (id, t, d = 0.35) => { hide(id); tl.set(id, { autoAlpha: 1 }, t); tl.fromTo(id, { scaleY: 0 }, { scaleY: 1, duration: d, ease: "back.out(1.3)", immediateRender: false }, t); SFX("card", t, -18); };
  ON("#es", 5.25, { d: 0.2 }); MONTE("#e0", 5.4); MONTE("#e1", 5.9); MONTE("#e2", 7.3, 0.5); SFX("ding2", 7.6, -18); PULSE("#e0", 6.5, 1.06); ON("#ed", 6.7, FORME.doux); ["#es", "#e0", "#e1", "#e2", "#ed"].forEach((s) => OFF(s, 8.05, { y: 40 }));
  // ---------- l'exemple ----------
  BG(1, 8.15); SC(11.5, [["go", 8.4], ["ex1", 9.2, "doux"], ["ch", 10.05, "d"], ["rie", 10.7]]); PULSE("#go", 9.75, 1.1); PULSE("#ch", 10.45, 1.06);
  SC(13.75, [["sho", 11.55, "bas"]]); PULSE("#sho", 12.9, 1.05); SFX("ding1", 12.9, -18);
  // ---------- CJ ----------
  BG(2, 13.65); SC(16.5, [["z1", 13.8, "pop", "coins"], ["z1m", 14.45], ["cj", 15.1, "bas"], ["dt1", 15.4, "doux"]]); PULSE("#cj", 15.7, 1.06);
  SC(19.35, [["tel", 16.55, "g"], ["ent", 17.0, "d"], ["entt", 18.35], ["lou", 18.2, "pop"], ["lok", 18.85, "x"]]); SFX("shutter", 17.2, -13); hide("#env"); tl.set("#env", { autoAlpha: 1 }, 17.25); tl.fromTo("#env", { x: 0, y: 0, scale: 1 }, { x: 440, y: 70, scale: 0.75, duration: 0.6, ease: "power2.inOut", immediateRender: false }, 17.4); SFX("whoosh-out", 17.4, -18); OFF("#env", 18.95, { x: 440, y: 70, s: 0.75 }); tl.fromTo("#lou", { rotation: 0 }, { keyframes: [{ rotation: -10, duration: 0.2 }, { rotation: 8, duration: 0.25 }, { rotation: 0, duration: 0.15 }], immediateRender: false }, 18.42);
  SC(21.15, [["en2", 19.45, "d"], ["eur", 19.95, "g"], ["eut", 20.55]]); PULSE("#eur", 20.68, 1.08);
  SC(22.8, [["ccj", 21.2, "bas"], ["cho", 22.0, "st"]]);
  // ---------- DSers ----------
  BG(1, 22.65); SC(24.95, [["m1", 22.8, "g"], ["m2", 22.95, "bas"], ["dt2", 24.3, "doux"]]); tl.set("#dsn", { autoAlpha: 0 }, 0); tl.set("#dsn", { autoAlpha: 1 }, 24.05); PULSE("#dsn", 24.05, 1.2); SFX("ding1", 24.05, -16);
  SC(26.45, [["v0", 24.98, "bas"], ["v1", 25.17, "bas"], ["v2", 25.36, "bas"], ["ex2", 25.5, "doux"], ["vok", 25.95, "x"]]); PULSE("#v1", 25.95, 1.05);
  SC(28.35, [["cmd", 26.5], ["cu2", 26.75, "d"], ["cok", 27.75, "x", "kaching"]]); [27.15, 27.55].forEach((t) => { tl.to("#btc", { keyframes: [{ scale: 0.92, duration: 0.07 }, { scale: 1, duration: 0.2, ease: SPRING }] }, t); tl.to("#cu2", { keyframes: [{ scale: 0.85, duration: 0.07 }, { scale: 1, duration: 0.15 }] }, t); SFX("uipop", t, -13); }); tl.set("#btc", { textContent: "Commander", backgroundColor: "#E0402A" }, 0); tl.set("#btc", { textContent: "Commandé", backgroundColor: "#2FA36B" }, 27.72);
  SC(30.6, [["ucn", 28.42, "g"], ["ucnt", 28.6], ["mfr", 28.7, "d"], ["mfrt", 28.85], ["rou", 28.9, "doux"]]); ON("#av", 29.2, FORME.pop); tl.to("#av", { x: 360, duration: 1.0, ease: "power1.inOut" }, 29.4); SFX("whoosh-out", 29.5, -18); OFF("#av", 30.4, { x: 360 }); PULSE("#ucnt", 30.0, 1.12);
  // ---------- taxes ----------
  BG(4, 30.5); SC(33.15, [["coc", 30.7], ["coct", 31.9]]); BOUGE("#coc", 31.7); PULSE("#coct", 32.6, 1.07);
  SC(35.45, [["cinq", 33.18, "x", "kaching"], ["tx3", 33.6, "g"], ["tx2", 33.9, "d"], ["txt", 34.4], ["src", 33.75, "doux"]]); SHK.push(33.2); PULSE("#cinq", 34.75, 1.06);
  // ---------- la pub ----------
  FLIP(35.6, "chemise", "#1F6F78"); BG(3, 35.4); SC(38.88, [["pro", 35.62, "bas"], ["cur", 37.2, "d"]]); PULSE("#lnk", 36.7, 1.1); tl.to("#cur", { x: -30, y: -10, scale: 0.86, duration: 0.12, yoyo: true, repeat: 1 }, 37.85); PULSE("#lnk", 37.93, 1.14); SFX("uipop", 37.93, -13); SFX("ding1", 38.05, -18);
  SC(40.0, [["fo", 38.92, "bas"], ["ct", 39.5]]); tl.set(".mod", { scale: 0 }, 0); tl.fromTo(".mod", { scale: 0 }, { scale: 1, duration: 0.16, ease: SPRING, stagger: 0.014, immediateRender: false }, 39.05); [0, 9, 18, 26].forEach((i) => SFX("tick", 39.05 + i * 0.014, -17));
  SC(41.6, [["gui", 40.05], ["gra", 40.42, "st"], ["bio", 40.85]]); BOUGE("#gui", 40.95);
  // ---------- AutoDS ----------
  FLIP(41.65, "sweat", "#3D6FB4"); BG(2, 41.5); SC(44.5, [["z3", 41.75], ["z3m", 42.8], ["au", 43.5, "bas"], ["dt3", 43.9, "doux"]]); ROLLF("z3", 0, 27, 41.8, 0.8, (v) => "≈ " + Math.round(v) + " $"); SFX("coins", 42.45, -17); PULSE("#au", 43.95, 1.06);
  SC(46.8, [["sur", 44.55, "bas"]]); DRAW("#cou", 45.1, 0.6); SFX("marker", 45.1, -20); tl.set("#jau", { scaleX: 0 }, 0); tl.to("#jau", { scaleX: 0.82, duration: 0.45, ease: "power3.out" }, 45.72); SFX("slice", 45.72, -17); tl.set("#ale", { autoAlpha: 0 }, 0); tl.set("#ale", { autoAlpha: 1 }, 46.15); PULSE("#ale", 46.15, 1.12); [44.9, 45.5, 46.1].forEach((t) => PULSE("#led", t, 1.35));
  SC(49.2, [["n0", 46.9, "g", "ding0"], ["n1", 47.75, "g", "ding1"], ["n2", 48.2, "g", "ding2"], ["nok", 48.5, "x"], ["apr", 48.7]]);
  // ---------- le test ----------
  BG(1, 49.12); SC(51.45, [["o0", 49.3], ["o1", 49.5], ["o2", 49.7], ["tes", 50.75, "st"]]); GRIS("#o0, #o1, #o2", 50.4, 0.55);
  SC(52.8, [["bo", 51.48, "bas"], ["chz", 52.35]]); ON("#gb", 51.85, { y: 240, s: 0.5, e: SPRING, d: 0.45 }); SFX("reveal", 51.85, -18); PULSE("#gb", 52.25, 1.06); OFF("#gb", 52.6);
  SC(55.2, [["fu", 52.85, "g"], ["fut", 53.0], ["jq", 53.95, "d"], ["avi", 54.45, "x", "error"], ["jqt", 54.1]]); BOUGE("#fu", 53.15); SFX("glitch", 53.12, -20); SHK.push(54.1); PULSE("#avi", 54.8, 1.08);
  // ---------- monoproduit ----------
  BG(2, 55.1); SC(57.1, [["mg", 55.3], ["mgt", 56.3]]); PULSE("#mg", 56.0, 1.06);
  SC(58.9, [["s1", 57.15, "g"], ["s1t", 57.3], ["s2", 57.55, "d"], ["s2t", 57.7], ["s1x", 58.05, "x", "error"], ["s2k", 58.4, "x"]]); GRIS("#s1", 58.08, 0.6); PULSE("#s2", 58.4, 1.07);
  SC(61.7, [["eta", 58.92, "doux"], ["r1", 59.0, "haut"], ["r1t", 59.3], ["r2", 60.3, "haut"], ["r2t", 60.55], ["r3", 61.05, "haut"], ["r3t", 61.25]]); PULSE("#r1", 59.75, 1.1); SFX("kaching", 59.75, -17);
  // ---------- fin ----------
  SC(64.2, [["sig", 61.8, "bas"], ["sit", 63.05]]); PULSE("#sig", 62.5, 1.08); SFX("ding1", 62.5, -18); BOUGE("#sig", 63.4);
  BG(1, 64.1); SC(66.8, [["bf", 64.3, "bas"], ["dots", 66.0]]); PULSE("#bf", 65.5, 1.06); tl.fromTo(".pt", { y: 0 }, { y: -18, duration: 0.12, yoyo: true, repeat: 1, stagger: 0.08, immediateRender: false }, 66.3);
  // boucle
  CAM(tImg - 0.3, { s: 1, x: 0, y: 0, d: 0.6 });
  ["#ph0", "#g0", "#g0t"].forEach((s, i) => tl.fromTo(s, { autoAlpha: 0, x: 0, y: 60, scale: 1 }, { autoAlpha: 1, x: 0, y: 0, duration: 0.34, ease: "power3.out", immediateRender: false }, tImg + i * 0.02));
  tl.fromTo("#title", { autoAlpha: 0, x: 0, y: 30, scale: 0.92 }, { autoAlpha: 1, x: 0, y: 0, scale: 1, duration: 0.34, ease: SPRING, immediateRender: false }, tImg + 0.02); NET("#title", tImg + 0.02, 8, 0.25);
  ["#title", "#ph0", "#g0", "#g0t"].forEach(SHOW0);
  [...ACTS__, [DURATION - 0.5, INIT_EXPR, INIT_POSE]].forEach(([t, e, p]) => ACT(t - 0.06, e, p));
  LOOK(0, 0, -9); LOOKS__.forEach(([t, x], i, l) => { LOOK(t, x, -8); const n = l[i + 1] ? l[i + 1][0] : DURATION - 0.5; if (n - t > 1.5) LOOK(t + 0.95, 0, -3); }); LOOK(DURATION - 0.5, 0, -9);

'''.replace('ACTS__',json.dumps(ACTS)).replace('LOOKS__',json.dumps(LK))
h=h[:a]+js+h[b:]
ids=re.findall(r' id="([\w-]+)"',h); dup={i for i in ids if ids.count(i)>1}; print('doublons :',dup)
print('absents :',[s for s in set(re.findall(r'\["(\w+)", [\d.]+',js)) if s not in ids])
h=re.sub(r'const INIT_EXPR = "\w+", INIT_POSE = "\w+";','const INIT_EXPR = "determine", INIT_POSE = "pointe";',h)
open(os.path.join(ICI,'..','index.html'),'w',encoding='utf-8').write(h)
