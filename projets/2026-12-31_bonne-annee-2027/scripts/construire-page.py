# page complète « bonne année 2027 », calée sur la prise 2. Part de la page « dropshipping et formation » (personnage, caméra, outils d'animation)
import re,sys,json,os
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ICI); from dess9 import svg,D
P=os.path.join(ICI,'..','..')
h=open(P+'/2026-12-29_dropshipping-pub-formation/index.html',encoding='utf-8').read()
h=h.replace('<title>Dropshipping et formation</title>','<title>Bonne année 2027</title>').replace('#D59A2E','#24477A').replace('"data-tenue": "sweat" } }, 0)','"data-tenue": "veste" } }, 0)')
a=h.index('  /* ===== Dropshipping · scène'); b=h.index('  /* barre de progression (haut) */')
css='''  /* ===== Bonne année 2027 · scène signature : trois compteurs à zéro ===== */
  #title.bigw { font-size:112px; top:262px; }
  .ecr { box-sizing:border-box; background:#141414; border-radius:52px; } .ecr > div { position:absolute; inset:16px; border-radius:38px; background:#fff; overflow:hidden; } .ecr > div > * { position:absolute; }
  .car { box-sizing:border-box; background:#fff; border:8px solid #141414; border-radius:32px; box-shadow:12px 10px 0 rgba(20,20,20,.18); font-weight:800; letter-spacing:-.05em; color:#141414; } .car > * { position:absolute; }
  .lien { background:#E0402A; color:#fff; border:7px solid #141414; border-radius:22px; font-weight:800; letter-spacing:-.04em; text-align:center; box-sizing:border-box; white-space:nowrap; }
  .mod { position:absolute; width:78px; height:78px; box-sizing:border-box; border:6px solid #141414; border-radius:14px; background:#F6C21C; }
  .pt { display:inline-block; width:44px; height:44px; border-radius:50%; background:#E0402A; margin:0 14px; }
  .bul { box-sizing:border-box; background:#fff; border:8px solid #141414; border-radius:44px 44px 44px 8px; font-weight:800; letter-spacing:-.05em; color:#141414; white-space:nowrap; text-align:center; } .bul > * { position:absolute; }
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
TT=[('t1','On est '+RG('plus de'),1.85,4.5,0),('t2','Pas de simple '+RG('souhait'),4.58,6.98,0),('t3','Un souhait '+RG('ne crée rien'),7.02,9.05,4),
('t4','Moins de '+RG('blabla'),9.12,11.82,0),('t5','Je vais '+RG('te montrer'),11.88,13.02,0),
('t6','Mon projet '+RG('2027'),13.08,15.95,0),('t7','En partant '+RG('de zéro'),16.0,20.1,0),('t8','Chaque '+RG('semaine'),20.16,22.0,0),('t9','Le '+RG('programme'),22.05,27.42,0),
('t10','Je te montre '+RG('tout'),27.5,31.0,3),('t11','Même '+RG('un zéro'),31.05,33.05,3),('t12','Sur '+RG('internet'),33.12,36.05,4),('t13','Et '+RG('les erreurs ?'),36.1,37.28,4),
('t14','C’est toi '+RG('qui choisis'),37.36,39.36,0),('t15','Vote '+RG('en commentaire'),39.42,42.86,0),('t16','Le plus '+RG('demandé'),42.92,45.05,0),
('t17','Avance '+RG('avec moi'),45.14,46.88,3),('t18','Clique '+RG('sur le lien'),46.92,48.26,3),('t19','Pour '+RG('commencer'),48.3,49.46,3),('t20','Et ma '+RG('formation'),49.5,50.48,3),
('t21','L’épisode 1 '+RG('arrive'),50.56,52.78,0),('t22','Envoie-la '+RG('à l’ami'),52.84,54.9,0),('t23','Il dit ça '+RG('chaque année'),54.95,56.48,0),('t24','Elle est '+RG('déjà là'),56.54,58.5,0),
('t25','À lui… '+RG('et à toi'),58.58,60.3,0)]
PLAY='<svg viewBox="0 0 100 100" width="100%" height="100%"><circle cx="50" cy="50" r="44" fill="#E0402A" stroke="#141414" stroke-width="7"/><path d="M40 30 L72 50 L40 70 Z" fill="#fff"/></svg>'
CUR='<svg viewBox="0 0 100 116" width="150" height="174"><path d="M12 6 L12 88 L34 68 L50 106 L68 98 L52 62 L82 60 Z" fill="#fff" stroke="#141414" stroke-width="8" stroke-linejoin="round"/></svg>'
C_=lambda top,t,fs,s='':f'<div class="cl" style="top:{top}px;font-size:{fs}px;line-height:1;{s}">{t}</div>'
ui='    <!-- 1 · accroche (= dernière image) -->\n    <div class="u bigw deux" id="title">Bonne année '+RG('2027')+'<br>je pars '+RG('de zéro')+'</div>\n'
ui+=''.join(f'    <div class="u bigw{" sombre" if g==4 else ""}" id="{i}">{"<span class=bd>"+t+"</span>" if g==3 else t}</div>\n' for i,t,_,_,g in TT)
ui+=d('fa','feur',185,580,290)+d('fb','feuv',795,545,270)+d('bz','boutique',500,560,430)+p('bzt',500,1010,'0 vente',92,'j')
# 2 · la communauté
ui+=gr('sept',510,520,'7 000',330)+d('m0','julie',200,870,230)+d('m1','ami',405,870,230)+d('m2','juliew',610,870,230)+d('m3','toi',815,870,230)+st('mer',510,960,'MERCI',150)
# 3 · le souhait
ui+=u('cv',180,520,660,470,f'<div style="left:30px;top:30px">{svg("feub",120)}</div><div style="right:30px;top:30px">{svg("feur",120)}</div>'+C_(170,'Réussite !',128)+C_(330,'pour toi en 2027',62,'color:#6B675F'),'car')+rd('cvx',840,925,'non',ICX)
ui+=d('eto','etoile',640,480,380)+d('bg','boutique',420,640,420)+rd('bgx',640,640,'non',ICX)+p('bgt',420,1080,'0 boutique',66,'r')
# 4 · montrer
for i,(x,y,w,fs) in enumerate(((90,520,470,120),(400,730,500,130),(120,950,440,110))): ui+=u(f'bl{i}',x,y,w,170,C_(round((154-fs)/2)-6,'bla bla',fs),'bul')
ui+=rd('blx',800,560,'non',ICX)+d('cax','camb',510,480,560)+p('camt',510,1060,'étape par étape',70,'j')
# 5 · le projet
ui+=u('tel',110,490,420,640,'<div><div id="k0" class="cl" style="top:0;height:92px;background:#F6C21C;text-align:center;font-weight:800;font-size:50px;line-height:92px;letter-spacing:-.04em">Ma boutique</div><div id="k1" style="left:44px;top:128px;width:300px;height:250px;border:7px dashed #141414;border-radius:24px;box-sizing:border-box;text-align:center;font-weight:800;font-size:190px;line-height:226px;color:#B9B3A8">?</div><div id="k2" class="lien" style="left:44px;top:430px;width:300px;height:110px;font-size:60px;line-height:92px">Acheter</div></div>','ecr')
ui+=d('oe','oeil',735,590,340)+p('oet',735,930,'devant toi',66,'j')
ui+=gr('zz',510,490,'0',620,'#E0402A')
for i,(n,c) in enumerate((('produit','#9BD9B0'),('client','#7CC8F2'),('vente','#F6C21C'))): ui+=u(f'c{i}',65+i*290,560,270,430,C_(40,'0',260)+f'<div class="cl" style="bottom:0;height:104px;border-top:8px solid #141414;border-radius:0 0 22px 22px;background:{c};font-size:62px;line-height:92px">{n}</div>','car')
ui+=p('czt',500,1060,'le vrai départ',66)
for i in range(4): ui+=u(f'w{i}',55+i*220,560,206,330,f'<div class="cl" style="top:0;height:84px;background:#E0402A;color:#fff;border-bottom:7px solid #141414;border-radius:22px 22px 0 0;font-size:42px;line-height:80px">sem. {i+1}</div><div class="pl" style="left:38px;top:108px;width:114px;height:114px">{PLAY}</div>'+C_(244,f'ép. {i+1}',50),'car')
ui+=p('wt',500,980,'1 épisode par semaine',70,'j')
for i,(n,k) in enumerate((('produit','colis'),('fournisseur','entrepot'),('page de vente','panier'),('vidéos','camb'))):
    x,y=80+(i%2)*425,480+(i//2)*335
    ui+=u(f'q{i}',x,y,405,315,f'<div class="cl" style="top:20px;font-size:230px;line-height:1.1;color:#E3DED4" id="qn{i}">{i+1}</div>','car')+u(f'r{i}',x,y,405,315,f'<div style="left:102px;top:18px">{svg(k,186)}</div><div style="left:16px;top:14px;width:70px;height:70px;border-radius:50%;background:#F6C21C;border:6px solid #141414;box-sizing:border-box;text-align:center;font-size:46px;line-height:56px">{i+1}</div>'+C_(226,n,52,'white-space:nowrap'),'car')
# 6 · tout montrer
ui+=u('car',130,520,760,580,'<div class="cl" style="top:0;height:112px;background:#7CC8F2;border-bottom:8px solid #141414;border-radius:22px 22px 0 0;font-size:62px;line-height:106px">Carnet de la boutique</div>'+ab(46,176,'Dépensé','font-size:86px;line-height:1')+'<div id="dep" style="right:40px;top:160px;width:250px;height:120px;border:7px solid #141414;border-radius:20px;box-sizing:border-box;background:#FBE0D9;text-align:center;font-size:76px;line-height:102px">… €</div>'+ab(46,366,'Vendu','font-size:86px;line-height:1')+'<div id="ven" style="right:40px;top:350px;width:250px;height:120px;border:7px solid #141414;border-radius:20px;box-sizing:border-box;background:#DFF1E6;text-align:center;font-size:76px;line-height:102px">… €</div>'+C_(504,'chaque semaine, en vrai',44,'color:#6B675F'),'car')
ui+=u('zv',130,500,760,480,C_(28,'0 €',300,'color:#E0402A')+C_(366,'vendu cette semaine',62),'car')+tg('zvx',510,1010,'exemple')+st('pub',510,960,'JE LE MONTRE',110)
# 7 · internet
for i in range(6): ui+=d(f'tr{i}','trophee',215+(i%3)*285,490+(i//3)*310,270)
ui+=u('er',330,600,350,350,C_(36,'×',210,'color:#E0402A')+C_(248,'erreur',78),'car')+p('ert',510,1040,'on en parle peu',62,'r')
# 8 · le vote
ui+=d('ur','urne',510,500,520)+p('urt',510,1060,'le produit de 2027',66,'j')
for i,(n,k) in enumerate((('gourde','gourde'),('lampe','lampeon'),('oreiller','oreiller'))): ui+=u(f'g{i}',60+i*292,500,276,400,f'<div style="left:26px;top:80px">{svg(k,208)}</div><div style="left:14px;top:12px;width:78px;height:78px;border-radius:50%;background:#F6C21C;border:6px solid #141414;box-sizing:border-box;text-align:center;font-size:50px;line-height:64px">{i+1}</div>'+C_(308,n,58),'car')
ui+=u('com',70,960,850,150,ab(24,18,svg('julie',98),'width:98px;height:98px;border-radius:50%;overflow:hidden;background:#F6C21C')+ab(148,40,'<span id="ecr"></span><span id="bar" style="color:#E0402A">|</span>','font-size:60px;line-height:1;white-space:nowrap'),'car')
for i,(hh,c) in enumerate(((220,'#9BD9B0'),(430,'#F6C21C'),(300,'#7CC8F2'))): ui+=u(f'v{i}',130+i*265,1010-hh,220,hh,'<div class="cl" style="top:24px;font-size:130px;line-height:1">?</div>','',f'box-sizing:border-box;background:{c};border:8px solid #141414;border-radius:24px 24px 0 0;transform-origin:50% 100%;font-weight:800;text-align:center;')
ui+=u('vs',90,1010,840,14,'','','background:#141414;border-radius:8px;')+tg('vx',510,1050,'exemple de vote')
ui+=d('bo','boite',510,600,500)+gr('boq',510,470,'?',230,'#E0402A')+st('tes',510,900,'JE LE TESTE',110)
# 9 · la pub
for i,(n,k,c) in enumerate((('moi','toi','#3D6FB4'),('toi','julie','#9BD9B0'))): ui+=u(f'pi{i}',80,520+i*280,840,220,ab(24,24,svg(k,150),'width:150px;height:150px;border-radius:22px;overflow:hidden;background:#F6C21C')+ab(204,22,n,'font-size:72px;line-height:1')+ab(204,112,'','width:580px;height:70px;border:7px solid #141414;border-radius:20px;box-sizing:border-box;background:#fff')+f'<div class="jg" style="left:211px;top:119px;width:566px;height:56px;border-radius:13px;background:{c};transform-origin:0 50%"></div>','car')
ui+=u('pro',270,490,480,640,'<div>'+ab(149,34,svg('toi',138),'width:150px;height:150px;border-radius:50%;border:7px solid #141414;background:#F6C21C;overflow:hidden;box-sizing:border-box')+ab(0,200,'@claudiomarcelly','right:0;text-align:center;font-weight:800;font-size:40px;letter-spacing:-.04em')+ab(94,262,'','width:260px;height:20px;border-radius:10px;background:#DAD5CB')+'<div class="lien" id="lnk" style="left:34px;top:312px;width:380px;height:92px;font-size:46px;line-height:74px">lien dans ma bio</div>'+''.join(ab(26+i*134,440+j*96,'',f'width:126px;height:88px;border-radius:12px;background:{c}') for j in range(2) for i,c in enumerate(('#DFF1E6','#FBE0D9','#FEF3C7')))+'</div>','ecr')+u('cur',600,880,150,174,CUR)
ui+=d('gui','guide',510,500,480)+st('gra',510,750,'GRATUIT',110)+p('bio',510,1040,'lien dans ma bio',62,'r')
ui+=u('fo',90,520,840,450,'<div class="cl" style="top:20px;font-size:76px">27 modules</div>'+''.join(f'<div class="mod" style="left:{36+(i%9)*84}px;top:{136+(i//9)*90}px"></div>' for i in range(27)),'car')+p('ct',510,1010,'+ 4 appels avec moi',62,'v')
# 10 · abonnement et partage
ui+=u('ep',140,500,740,430,f'<div class="cl" style="top:0;bottom:0;background:#FEF3C7;border-radius:22px"></div><div style="left:36px;top:60px">{svg("boutique",280)}</div>'+ab(344,62,'Épisode 1','font-size:78px;line-height:1;white-space:nowrap')+f'<div style="left:440px;top:170px;width:170px;height:170px">{PLAY}</div>','car')
ui+=u('sab',190,975,640,140,'S’abonner','lien','font-size:82px;line-height:118px;border-radius:32px;')
ui+=u('msg',80,500,330,560,'<div>'+f'<div style="left:26px;top:50px;width:246px;height:300px;border-radius:24px;background:#DFF1E6;border:6px solid #141414;box-sizing:border-box"></div><div style="left:64px;top:110px;width:170px;height:170px">{PLAY}</div><div class="lien" id="env" style="left:26px;top:390px;width:246px;height:96px;font-size:50px;line-height:78px">Envoyer</div></div>','ecr')+d('pap','papier',560,480,190)+d('am','ami',730,560,400)+p('amt',730,960,'ton ami',62,'v')
ui+=d('am2','ami',215,640,340)
for i,y in enumerate((2024,2025,2026)): ui+=u(f'y{i}',370,490+i*200,550,170,C_(20,'l’année prochaine',58)+C_(88,str(y),56,'color:#E0402A'),'bul')
ui+=d('jan','un',510,480,470)+gr('an',510,960,'2027',230,'#E0402A')+d('fc','feuv',180,520,250)+d('fd','feub',815,520,230)
# 11 · fin
ui+=d('lui','ami',290,560,430)+p('luit',290,1000,'lui',84,'v')+d('to','julie',735,560,430)+p('tot',735,1000,'toi',84,'j')
a=h.index('    <!-- 1 · accroche (= dernière image) -->'); b=h.index('  </div>\n</div>\n\n<script>'); h=h[:a]+ui+h[b:]
a=h.index('  const TITRES = '); b=h.index('  for (let i = 1; i < GK.length; i++) { const d = Math.hypot')
out=h[h.index('  const tImg = DURATION'):h.index('  // ---------- accroche')]
ACTS=[[1.6,'content','repos'],[3.7,'wow','salue'],[4.7,'sceptique','croise'],[5.5,'refus','croise'],[7.1,'malin','repos'],[8.3,'refus','croise'],[9.3,'determine','repos'],[10.2,'refus','croise'],[11.9,'insiste','pointe'],[13.2,'content','pointe'],[14.6,'wow','repos'],[16.1,'determine','pointe'],[17.2,'sceptique','repos'],[18.3,'inquiet','repos'],[19.2,'surpris','repos'],[20.3,'content','pointe'],[21.4,'insiste','repos'],[22.2,'parle','pointe'],[24.2,'malin','repos'],[25.4,'parle','pointe'],[26.7,'content','repos'],[27.6,'determine','pointe'],[29.0,'parle','repos'],[30.2,'insiste','pointe'],[31.2,'inquiet','repos'],[32.2,'malin','croise'],[33.3,'sceptique','repos'],[34.8,'wow','repos'],[36.2,'surpris','repos'],[37.5,'content','pointe'],[38.5,'insiste','pointe'],[39.5,'parle','pointe'],[41.0,'question','repos'],[41.9,'insiste','pointe'],[43.0,'content','repos'],[44.3,'determine','pointe'],[45.3,'content','repos'],[47.0,'insiste','pointe'],[48.4,'wow','salue'],[49.6,'content','repos'],[50.7,'insiste','pointe'],[51.8,'content','repos'],[52.9,'malin','pointe'],[54.0,'content','repos'],[55.0,'sceptique','croise'],[56.6,'wow','salue'],[57.8,'content','repos'],[58.7,'malin','repos'],[59.6,'insiste','pointe']]
LK=[[0.6,-5],[1.2,5],[1.95,0],[3.0,-5],[4.7,0],[5.6,5],[7.1,5],[8.1,-3],[9.4,-5],[10.2,5],[11.9,0],[13.2,-5],[15.3,5],[16.2,0],[17.2,-6],[18.2,0],[19.2,6],[20.3,-6],[21.0,5],[22.2,-5],[24.2,5],[25.5,-5],[26.7,5],[27.6,0],[29.0,4],[31.2,0],[33.3,-5],[34.2,5],[36.2,0],[37.5,0],[39.5,-6],[40.7,0],[41.2,6],[42.0,-3],[43.0,0],[44.3,0],[45.3,-4],[47.0,3],[48.4,0],[50.7,0],[52.9,-5],[53.7,5],[55.0,4],[56.6,0],[58.7,-5],[59.6,5]]
js='  const TITRES = '+json.dumps([[i,t,f] for i,_,t,f,_ in TT])+';\n  // SCÈNES (temps en secondes, relevés sur Audio/words-final.json)\n'+out+r"""  // ---------- accroche ----------
  const GRIS = (sel, t, v = 1) => tl.fromTo(sel, { filter: "grayscale(0)", opacity: 1 }, { filter: "grayscale(1)", opacity: v, duration: 0.2, immediateRender: false }, t);
  const FEU = (sel, t, son = "splash") => { tl.fromTo(sel, { scale: 1, rotation: 0 }, { keyframes: [{ scale: 0.25, duration: 0.09 }, { scale: 1.18, rotation: 45, duration: 0.22, ease: "power3.out" }, { scale: 1, rotation: 60, duration: 0.25 }], immediateRender: false }, t); SFX(son, t + 0.08, -19); };
  CAM(0.02, { s: 1.03, y: -8, d: 1.7, e: "sine.inOut" });
  FEU("#fa", 0.25, "shimmer"); FEU("#fb", 0.75); PULSE("#bzt", 1.15, 1.12); SFX("ding1", 1.15, -19);
  OUT("#title", 1.62, 0.18); ["#fa", "#fb", "#bz", "#bzt"].forEach((s) => OFF(s, 1.66, { y: 40 }));
  TITRES.forEach(([id, t, fin]) => TI("#" + id, t, fin));
  // ---------- la communauté ----------
  SC(4.55, [["sept", 1.95], ["m0", 2.4, "bas"], ["m1", 2.58, "bas"], ["m2", 2.76, "bas"], ["m3", 2.94, "bas"], ["mer", 3.87, "st"]]); ROLLF("sept", 0, 7000, 1.98, 0.95, (v) => (v < 1000 ? String(Math.round(v)) : Math.floor(v / 1000) + " " + String(Math.floor(v % 1000)).padStart(3, "0"))); SFX("river", 1.98, -22); PULSE("#sept", 3.0, 1.06);
  // ---------- le souhait ----------
  SC(7.0, [["cv", 4.7, "bas"], ["cvx", 5.55, "x", "error"]]); PULSE("#cv", 6.21, 1.04); GRIS("#cv", 6.5, 0.6);
  BG(4, 6.98); ON("#eto", 7.15, { x: -520, y: 300, d: 0.6 }); SFX("shimmer", 7.15, -17); PULSE("#eto", 7.8, 1.08); OFF("#eto", 8.02, { x: 260, y: -140 });
  SC(9.1, [["bg", 8.05, "bas"], ["bgx", 8.42, "x", "error"], ["bgt", 8.58]]); GRIS("#bg", 8.45);
  // ---------- montrer ----------
  BG(1, 9.08); SC(11.88, [["bl0", 9.25, "g"], ["bl1", 9.62, "d"], ["bl2", 10.0, "g"], ["blx", 10.45, "x", "error"]]); GRIS("#bl0, #bl1, #bl2", 10.5, 0.55); ["#bl0", "#bl1", "#bl2"].forEach((s, i) => BOUGE(s, 11.02 + i * 0.05));
  SC(13.05, [["cax", 11.92, "bas"], ["camt", 12.4]]); SFX("shutter", 12.42, -15); PULSE("#cax", 12.45, 1.05);
  // ---------- le projet ----------
  FLIP(13.15, "tshirt", "#3D6FB4"); BG(2, 13.0); SC(15.98, [["tel", 13.2, "bas"], ["oe", 15.05, "d"], ["oet", 15.35]]); PULSE("#oe", 15.6, 1.07);
  tl.set("#k0, #k1, #k2", { autoAlpha: 0 }, 0); [["#k0", 14.16], ["#k1", 14.5], ["#k2", 14.86]].forEach(([s, t]) => { tl.fromTo(s, { autoAlpha: 0, scale: 0.5 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: SPRING, immediateRender: false }, t); SFX("card", t, -16); });
  SC(17.2, [["zz", 16.62, "haut", "boom"]]); SHK.push(16.75);
  SC(20.12, [["c0", 17.23, "bas", "ding0"], ["c1", 18.21, "bas", "ding1"], ["c2", 19.16, "bas", "ding2"], ["czt", 19.5]]); PULSE("#c0", 17.65, 1.05); PULSE("#c1", 18.62, 1.05);
  SC(22.02, [["w0", 20.24, "haut"], ["w1", 20.44, "haut"], ["w2", 20.64, "haut"], ["w3", 20.84, "haut"], ["wt", 21.2]]); tl.fromTo(".pl", { scale: 1 }, { keyframes: [{ scale: 1.25, duration: 0.12 }, { scale: 1, duration: 0.18 }], stagger: 0.09, immediateRender: false }, 21.4); SFX("ding1", 21.4, -20);
  SC(27.45, [["q0", 22.07, "doux"], ["q1", 22.14, "doux"], ["q2", 22.21, "doux"], ["q3", 22.28, "doux"]]); SC(27.45, [["r0", 22.75, "pop", "ding0"], ["r1", 24.3, "pop", "ding1"], ["r2", 25.6, "pop", "ding2"], ["r3", 26.75, "pop", "ding2"]]); PULSE("#r0", 23.55, 1.05); PULSE("#r1", 24.95, 1.05); PULSE("#r2", 26.05, 1.05);
  // ---------- tout montrer ----------
  BG(3, 27.42); SC(31.0, [["car", 27.6, "bas"]]); BOUGE("#car", 28.32); [["#dep", 29.34], ["#ven", 30.43]].forEach(([s, t]) => { PULSE(s, t, 1.08); SFX("marker", t, -14); SFX("ding1", t + 0.05, -20); });
  SC(33.08, [["zv", 31.12, "haut"], ["zvx", 31.6, "doux", null, 32.3], ["pub", 32.33, "st"]]); PULSE("#zv", 31.84, 1.06);
  // ---------- internet ----------
  BG(4, 33.0); SC(37.3, [["tr0", 33.3], ["tr1", 33.66], ["tr2", 33.95], ["tr3", 34.4], ["tr4", 34.75], ["tr5", 35.15]]); SFX("coins", 35.33, -18); [0, 1, 2, 3, 4, 5].forEach((i) => PULSE("#tr" + i, 35.38 + i * 0.03, 1.1)); GRIS("#tr0, #tr1, #tr2, #tr3, #tr4, #tr5", 36.1, 0.22);
  SC(37.3, [["er", 36.18, "x", "error"], ["ert", 36.66]]);
  // ---------- le vote ----------
  BG(1, 37.25); SC(39.4, [["ur", 37.45, "bas"], ["urt", 38.42]]); BOUGE("#ur", 38.1); PULSE("#urt", 38.78, 1.08);
  SC(42.9, [["g0", 39.45, "bas", "ding0"], ["g1", 40.41, "bas", "ding1"], ["g2", 41.0, "bas", "ding2"], ["com", 41.72, "bas"]]);
  const PH = "Écris 1, 2 ou 3 ici"; tl.set("#ecr", { textContent: "" }, 0); [...PH].forEach((c, i) => tl.set("#ecr", { textContent: PH.slice(0, i + 1) }, 41.98 + i * 0.032)); SFX("keys", 42.0, -15); [42.62, 42.74].forEach((t, i) => tl.set("#bar", { autoAlpha: i }, t));
  ON("#vs", 42.95, { d: 0.15 }); [[0, 43.05], [2, 43.25], [1, 43.45]].forEach(([i, t]) => { const s = "#v" + i; hide(s); tl.set(s, { autoAlpha: 1 }, t); tl.fromTo(s, { scaleY: 0 }, { scaleY: 1, duration: 0.4, ease: "back.out(1.3)", immediateRender: false }, t); SFX("card", t, -18); }); ON("#vx", 43.3, FORME.doux); PULSE("#v1", 43.86, 1.05); SFX("ding2", 43.86, -17); ["#vs", "#v0", "#v1", "#v2", "#vx"].forEach((s) => OFF(s, 44.05, { y: 40 }));
  SC(45.08, [["bo", 44.22, "bas"], ["boq", 44.36, "haut"], ["tes", 44.62, "st"]]);
  // ---------- la pub ----------
  FLIP(45.2, "chemise", "#1F6F78"); BG(3, 45.05); SC(46.92, [["pi0", 45.2, "g"], ["pi1", 45.34, "d"]]); tl.set(".jg", { scaleX: 0 }, 0); tl.fromTo(".jg", { scaleX: 0 }, { scaleX: 0.86, duration: 1.05, ease: "power1.inOut", immediateRender: false }, 45.62); SFX("swell", 45.62, -20);
  SC(48.28, [["pro", 46.92, "bas"], ["cur", 47.2, "d"]]); tl.to("#cur", { x: -30, y: -10, scale: 0.86, duration: 0.12, yoyo: true, repeat: 1 }, 47.62); PULSE("#lnk", 47.7, 1.14); SFX("uipop", 47.7, -13); SFX("ding1", 47.82, -18);
  SC(49.48, [["gui", 48.32], ["gra", 49.0, "st"], ["bio", 48.6]]);
  SC(50.52, [["fo", 49.5, "bas"], ["ct", 49.95]]); tl.set(".mod", { scale: 0 }, 0); tl.fromTo(".mod", { scale: 0 }, { scale: 1, duration: 0.16, ease: SPRING, stagger: 0.012, immediateRender: false }, 49.62); [0, 9, 18, 26].forEach((i) => SFX("tick", 49.62 + i * 0.012, -17));
  // ---------- abonnement et partage ----------
  FLIP(50.65, "tshirt", "#3D6FB4"); BG(2, 50.45); SC(52.8, [["sab", 50.6, "bas"], ["ep", 50.78, "haut"]]); tl.set("#sab", { textContent: "S’abonner", backgroundColor: "#E0402A" }, 0); PULSE("#sab", 51.05, 1.1); SFX("uipop", 51.05, -13); tl.set("#sab", { textContent: "Abonné", backgroundColor: "#2FA36B" }, 51.12); PULSE("#ep", 51.8, 1.07); SFX("ding1", 51.8, -19); BOUGE("#ep", 52.3);
  SC(54.95, [["msg", 52.86, "g"], ["am", 53.35, "d"], ["amt", 54.0]]); PULSE("#env", 53.2, 1.12); SFX("uipop", 53.2, -13); hide("#pap"); tl.set("#pap", { autoAlpha: 1 }, 53.4); tl.fromTo("#pap", { x: -330, y: 420, scale: 0.6, rotation: 0 }, { x: 60, y: -10, scale: 1, rotation: 8, duration: 0.65, ease: "power2.out", immediateRender: false }, 53.4); SFX("whoosh-out", 53.4, -16); OFF("#pap", 54.7); PULSE("#am", 54.05, 1.05);
  SC(56.5, [["am2", 54.98, "g"], ["y0", 55.05, "d"], ["y1", 55.45, "d"], ["y2", 55.85, "d"]]); [0, 1, 2].forEach((i) => SFX("notif", 55.05 + i * 0.4, -20));
  FLIP(56.7, "veste", "#24477A"); SC(58.52, [["jan", 56.6, "haut"], ["an", 57.6, "bas"], ["fc", 57.72], ["fd", 57.9]]); FEU("#fc", 58.0, "shimmer"); FEU("#fd", 58.12); SHK.push(56.8);
  // ---------- fin ----------
  BG(1, 58.48); SC(60.35, [["lui", 58.65, "g"], ["luit", 59.22], ["to", 59.5, "d"], ["tot", 59.85]]);
  // boucle
  CAM(tImg - 0.3, { s: 1, x: 0, y: 0, d: 0.6 });
  ["#bz", "#bzt", "#fa", "#fb"].forEach((s, i) => tl.fromTo(s, { autoAlpha: 0, x: 0, y: 60, scale: 1 }, { autoAlpha: 1, x: 0, y: 0, duration: 0.34, ease: "power3.out", immediateRender: false }, tImg + i * 0.02));
  tl.fromTo("#title", { autoAlpha: 0, x: 0, y: 30, scale: 0.92 }, { autoAlpha: 1, x: 0, y: 0, scale: 1, duration: 0.34, ease: SPRING, immediateRender: false }, tImg + 0.02); NET("#title", tImg + 0.02, 8, 0.25);
  ["#title", "#bz", "#bzt", "#fa", "#fb"].forEach(SHOW0);
  [...ACTS__, [DURATION - 0.5, INIT_EXPR, INIT_POSE]].forEach(([t, e, p]) => ACT(t - 0.06, e, p));
  LOOK(0, 0, -9); LOOKS__.forEach(([t, x], i, l) => { LOOK(t, x, -8); const n = l[i + 1] ? l[i + 1][0] : DURATION - 0.5; if (n - t > 1.5) LOOK(t + 0.95, 0, -3); }); LOOK(DURATION - 0.5, 0, -9);

""".replace('ACTS__',json.dumps(ACTS)).replace('LOOKS__',json.dumps(LK))
h=h[:a]+js+h[b:]
ids=re.findall(r' id="([\w-]+)"',h); dup={i for i in ids if ids.count(i)>1}; print('doublons :',dup)
print('absents :',[s for s in set(re.findall(r'\["(\w+)", [\d.]+',js)) if s not in ids])
h=re.sub(r'const INIT_EXPR = "\w+", INIT_POSE = "\w+";','const INIT_EXPR = "content", INIT_POSE = "salue";',h)
open(os.path.join(ICI,'..','index.html'),'w',encoding='utf-8').write(h)
