# page complète « premier million et partenaires », calée sur la prise 1. Part de la page « dropshipping et formation » (personnage, caméra, outils d'animation)
import re,sys,json,os
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ICI); from dess10 import svg,D
P=os.path.join(ICI,'..','..')
h=open(P+'/2026-12-29_dropshipping-pub-formation/index.html',encoding='utf-8').read()
h=h.replace('<title>Dropshipping et formation</title>','<title>Premier million et partenaires</title>').replace('#D59A2E','#2F7D5B')
a=h.index('  /* ===== Dropshipping · scène'); b=h.index('  /* barre de progression (haut) */')
css='''  /* ===== Premier million · scène signature : trois clés pour ouvrir la boutique ===== */
  #title.bigw { font-size:112px; top:262px; }
  .ecr { box-sizing:border-box; background:#141414; border-radius:52px; } .ecr > div { position:absolute; inset:16px; border-radius:38px; background:#fff; overflow:hidden; } .ecr > div > * { position:absolute; }
  .car { box-sizing:border-box; background:#fff; border:8px solid #141414; border-radius:32px; box-shadow:12px 10px 0 rgba(20,20,20,.18); font-weight:800; letter-spacing:-.05em; color:#141414; } .car > * { position:absolute; }
  .lien { background:#E0402A; color:#fff; border:7px solid #141414; border-radius:22px; font-weight:800; letter-spacing:-.04em; text-align:center; box-sizing:border-box; white-space:nowrap; }
  .mod { position:absolute; width:78px; height:78px; box-sizing:border-box; border:6px solid #141414; border-radius:14px; background:#F6C21C; }
  .pt { display:inline-block; width:44px; height:44px; border-radius:50%; background:#E0402A; margin:0 14px; }
  .bul { box-sizing:border-box; background:#fff; border:8px solid #141414; border-radius:44px 44px 44px 8px; font-weight:800; letter-spacing:-.05em; color:#141414; white-space:nowrap; text-align:center; } .bul > * { position:absolute; }
  .jour { position:absolute; top:150px; width:92px; height:130px; box-sizing:border-box; border:7px solid #141414; border-radius:20px; background:#fff; text-align:center; font-size:64px; line-height:112px; }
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
TT=[('t1','Tu l’entends '+RG('partout'),2.45,4.75,0),('t2','Un plan pour '+RG('démarrer'),4.8,8.3,0),('t3','Testé par '+RG('la science'),8.38,10.35,0),('t4','Où, quand, '+RG('comment'),10.4,13.0,0),('t5','Plus souvent '+RG('au but'),13.05,15.2,0),('t6','Un plan '+RG('simple'),15.26,17.4,0),
('t7','Reste '+RG('jusqu’à la fin'),17.48,18.75,3),('t8','À la fin, '+RG('pour toi'),18.8,22.2,3),('t9','Trois '+RG('clés'),22.26,25.15,0),
('t10','Avance '+RG('pour toi'),25.24,27.05,0),('t11','Ton premier '+RG('essai'),27.1,28.68,0),('t12','Tu apprends, '+RG('tu avances'),28.74,31.68,0),
('t13','Apprends '+RG('en faisant'),31.78,33.75,0),('t14','Une vidéo, '+RG('une action'),33.8,35.5,0),('t15','Regarde, '+RG('teste, corrige'),35.56,37.92,0),('t16','La confiance '+RG('arrive'),37.98,39.7,0),
('t17','Un '+RG('petit pas'),39.8,41.9,0),('t18','Un jour, '+RG('une heure'),41.96,44.1,0),('t19','Par '+RG('exemple'),44.16,47.85,3),('t20','Samedi '+RG('d’après'),47.92,50.2,3),
('t21','En '+RG('dropshipping'),50.28,53.68,0),('t22','Ton '+RG('budget'),53.74,55.08,0),('t23','Ta '+RG('livraison'),55.12,56.38,0),('t24','Tes '+RG('résultats'),56.44,60.12,4),
('t25','Ton premier '+RG('objectif'),60.2,62.55,0),('t26','5 ventes '+RG('à 40 €'),62.6,65.35,0),('t27','Ils te font '+RG('confiance'),65.42,67.3,0),('t28','Et la '+RG('sixième ?'),67.36,69.75,0),
('t29','Tu as '+RG('un projet ?'),69.82,72.25,0),('t30','Avec '+RG('moi'),72.32,73.7,0),('t31','On investit '+RG('ensemble'),73.76,76.1,3),('t32','Je travaille '+RG('avec toi'),76.15,77.55,3),
('t33','Des critères '+RG('précis'),77.62,80.95,0),('t34','Tu es '+RG('sérieux ?'),81.0,83.4,0),('t35','Écris '+RG('« partenaire »'),83.48,86.1,3),('t36','Ou clique '+RG('dans ma bio'),86.15,88.3,3),
('t37','Je lis '+RG('chaque demande'),88.38,89.75,3),('t38','Tout est '+RG('expliqué'),89.8,92.25,3),('t39','Ton '+RG('premier pas'),92.34,94.25,0),('t40','Une longueur '+RG('d’avance'),94.3,95.9,0),('t41','Une vidéo '+RG('te dira…'),95.94,97.2,0)]
PLAY='<svg viewBox="0 0 100 100" width="100%" height="100%"><circle cx="50" cy="50" r="44" fill="#E0402A" stroke="#141414" stroke-width="7"/><path d="M40 30 L72 50 L40 70 Z" fill="#fff"/></svg>'
CUR='<svg viewBox="0 0 100 116" width="150" height="174"><path d="M12 6 L12 88 L34 68 L50 106 L68 98 L52 62 L82 60 Z" fill="#fff" stroke="#141414" stroke-width="8" stroke-linejoin="round"/></svg>'
C_=lambda top,t,fs,s='':f'<div class="cl" style="top:{top}px;font-size:{fs}px;line-height:1;{s}">{t}</div>'
ui='    <!-- 1 · accroche (= dernière image) -->\n    <div class="u bigw deux" id="title">Millionnaire<br>'+RG('en 2027 ?')+'</div>\n'
ui+=''.join(f'    <div class="u bigw{" sombre" if g==4 else ""}" id="{i}">{"<span class=bd>"+t+"</span>" if g==3 else t}</div>\n' for i,t,_,_,g in TT)
ui+=d('sa','sac',510,560,520)+d('pa','piece',165,600,210)+d('pb','piece',855,560,210)+d('pc','piece',185,860,160)+d('pd','piece',850,850,170)
PS=lambda k,w,c='#F6C21C':f'<div style="left:0;top:0;width:{w}px;height:{w}px;border-radius:50%;overflow:hidden;background:{c};border:7px solid #141414;box-sizing:border-box">{svg(k,w-14)}</div>'
carte=lambda i,x,y,w,hh,k,n,c='#F6C21C',fs=58:u(i,x,y,w,hh,f'<div style="left:{(w-16-round(hh*.56))//2}px;top:{round(hh*.07)}px">{svg(k,round(hh*.56))}</div>'+f'<div class="cl" style="bottom:0;height:104px;border-top:8px solid #141414;border-radius:0 0 22px 22px;background:{c};font-size:{fs}px;line-height:92px;white-space:nowrap">{n}</div>','car')
# 2 · partout, puis le plan
for i,(x,y,w,t,fs) in enumerate(((90,500,560,'Deviens riche !',66),(330,700,590,'1 000 000 € !',76),(100,900,600,'Millionnaire !',80))): ui+=u(f'bl{i}',x,y,w,170,C_(round((154-fs)/2)-6,t,fs),'bul')
JO=lambda i:u(i,120,520,780,480,C_(24,'Cette semaine',84)+''.join(f'<div class="jour {i}j" style="left:{26+k*103}px">{t}</div>' for k,t in enumerate('LMMJVSD'))+f'<div class="lien" id="{i}l" style="left:180px;top:326px;width:404px;height:106px;font-size:60px;line-height:86px">je démarre</div>','car')
ui+=JO('se')+d('idee','ampoule',510,520,520)
# 3 · la psychologie
ui+=d('ce','cerveau',310,560,430)+d('fi','fiole',730,570,390)+p('cet',510,1040,'des chercheurs l’ont testé',62,'j')
ui+=carte('o0',60,560,276,400,'maison','où','#9BD9B0',68)+carte('o1',352,560,276,400,'chrono','quand','#7CC8F2',68)+carte('o2',644,560,276,400,'crayon','comment','#F6C21C',50)
ui+=d('ci','cible',490,520,500)+p('cit',500,1070,'objectif',72,'j')
ui+=d('ce2','cerveau',500,540,470)+rd('ce2x',745,540,'',OK)+p('ce2t',500,1050,'facile à suivre',68,'v')
ui+=d('cer','toi',500,560,420)+d('bou','boutique',510,560,460)+gr('qp',510,470,'?',420,'#E0402A')
# 4 · reste
ui+=d('ca','cadeau',510,540,520)
ui+=carte('f0',80,540,410,480,'cible','1er objectif','#F6C21C',58)+carte('f1',525,540,410,480,'toi','avec moi','#9BD9B0',62)
ui+=''.join(d(f'k{i}',f'cle{i+1}',(200,510,820)[i],500,270) for i in range(3))+d('kb','boutique',510,740,440)
# 5 · clé 1
kx=lambda i,n:d(i,n,510,470,360)
ui+=kx('kk1','cle1')+''.join(d(f'e{i}','empr',(200,400,600,800)[i],(900,800,900,800)[i],190) for i in range(4))
ui+=u('es',190,520,640,480,C_(26,'Essai n° 1',88)+f'<div style="left:40px;top:160px">{svg("boutique",270)}</div><div style="left:345px;top:150px">{svg("toi",250)}</div>','car')+st('est',510,960,'IL EST À TOI',88)
ui+=d('p0','pousse',510,540,480)+d('p1','pousse2',510,540,480)+d('p2','pousse3',510,540,480)+p('p0t',510,1050,'essai 1',72,'j')+p('p1t',510,1050,'essai 2',72,'j')+p('p2t',510,1050,'plus facile',72,'v')
# 6 · clé 2
ui+=kx('kk2','cle2')+d('kc','colis',360,840,280)+d('kd','crayon',670,840,280)
ui+=u('vi',70,560,350,400,f'<div style="left:42px;top:26px;width:250px;height:250px">{PLAY}</div>'+C_(296,'une vidéo',58,'white-space:nowrap'),'car')+d('fl','fleche',498,680,130)+u('ac',576,560,350,400,f'<div style="left:42px;top:26px">{svg("eclair",250)}</div>'+C_(296,'une action',58,'white-space:nowrap'),'car')
ui+=carte('g0',60,560,276,400,'oeil','regarde','#7CC8F2',54)+carte('g1',352,560,276,400,'colis','teste','#F6C21C',62)+carte('g2',644,560,276,400,'crayon','corrige','#9BD9B0',58)+p('gt',500,1020,'et tu recommences',62)
ui+=u('co',110,560,800,330,C_(34,'Ta confiance',100)+ab(50,186,'','width:684px;height:96px;border:8px solid #141414;border-radius:28px;box-sizing:border-box;background:#fff')+'<div id="jc" style="left:58px;top:194px;width:668px;height:80px;border-radius:20px;background:#2FA36B;transform-origin:0 50%"></div>','car')+p('cot',510,960,'à chaque essai',72,'v')
# 7 · clé 3
ui+=kx('kk3','cle3')+d('gp','empr',510,810,300)
ui+=carte('j0',60,560,276,400,'cal','1 jour','#9BD9B0',60)+carte('j1',352,560,276,400,'chrono','1 heure','#7CC8F2',60)+carte('j2',644,560,276,400,'eclair','1 action','#F6C21C',56)
ui+=u('ag',90,500,840,170,ab(30,26,'Samedi','font-size:104px;line-height:1')+'<div class="lien" id="agh" style="right:26px;top:22px;width:260px;height:112px;font-size:78px;line-height:92px">10 h</div>','car')
for i,(k,x) in enumerate((('chaussette',90),('gourde',380),('lampeon',670))): ui+=u(f'pr{i}',x,730,260,280,f'<div style="left:22px;top:22px">{svg(k,200)}</div>','car')
ui+=rd('prx',590,920,'',OK)+p('prt',500,1080,'un seul produit',64,'j')
ui+=u('ah',90,500,840,170,ab(30,40,'Samedi d’après','font-size:80px;line-height:1;white-space:nowrap')+f'<div style="right:26px;top:18px">{svg("cal",118)}</div>','car')+d('fo','entrepot',300,720,380)+d('tl','envel',715,730,330)+p('fot',510,1085,'un fournisseur',64,'j')
# 8 · le dropshipping
ui+=u('d1',80,530,840,240,ab(30,42,'1','font-size:140px;line-height:1;color:#E0402A')+ab(150,20,svg('ampoule',180))+ab(366,56,'ton idée','font-size:104px;line-height:1;white-space:nowrap'),'car')+u('d2',80,810,840,240,ab(30,42,'2','font-size:140px;line-height:1;color:#E0402A')+ab(150,20,svg('entrepot',180))+ab(366,56,'le stock','font-size:104px;line-height:1;white-space:nowrap'),'car')
ui+=d('bi','argent',510,500,500)+p('bit',510,1030,'prévu au départ',72,'j')
ui+=d('li','colis',510,520,460)+rd('lix',730,540,'',OK)+p('lit',510,1030,'soignée',84,'v')
ui+=carte('r0',60,560,276,400,'crayon','travail','#9BD9B0',60)+carte('r1',352,560,276,400,'argent','budget','#F6C21C',60)+carte('r2',644,560,276,400,'panier','marché','#7CC8F2',60)
# 9 · cinq ventes
ui+=d('cb','cible',490,480,400)+gr('cinq',270,500,'5',500,'#E0402A')+gr('cinv',670,730,'ventes',150)
for i in range(5): ui+=u(f'v{i}',60+i*176,520,164,220,f'<div style="left:14px;top:8px">{svg("colis",118)}</div>'+C_(140,'40 €',54,'white-space:nowrap'),'car')
ui+=gr('tot',500,755,'200 €',270,'#2FA36B')+p('tov',500,1030,'de ventes',60)+tg('tox',500,1150,'exemple')
PE=('julie','ami','juliew','ami','ouvrier')
for i,k in enumerate(PE): ui+=u(f'h{i}',(90,370,650,230,510)[i],(500,500,500,790,790)[i],250,250,PS(k,250,('#F6C21C','#9BD9B0','#7CC8F2','#F08A5D','#DFF1E6')[i]))
ui+=''.join(f'    <div class="u" id="hc{i}" style="left:{(270,550,830,410,690)[i]}px;top:{(680,680,680,970,970)[i]}px;width:74px;height:74px"><div style="position:absolute;inset:0;border-radius:50%;background:#2FA36B;border:6px solid #141414;box-sizing:border-box"></div><div style="position:absolute;left:15px;top:15px;width:44px;height:44px">{OK}</div></div>\n' for i in range(5))
ui+=u('ch',60,480,900,620,'<svg viewBox="0 0 900 620" width="900" height="620" style="overflow:visible"><path d="M90 560 C 330 600 330 380 200 330 C 60 260 260 150 470 230 C 640 300 520 460 700 470 C 860 470 840 300 780 220" fill="none" stroke="#141414" stroke-width="84" stroke-linecap="round"/><path id="chp" d="M90 560 C 330 600 330 380 200 330 C 60 260 260 150 470 230 C 640 300 520 460 700 470 C 860 470 840 300 780 220" fill="none" stroke="#F6C21C" stroke-width="58" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>')+d('dr','drapeau',850,440,260)
for i,(x,y) in enumerate(((150,1040),(270,860),(290,730),(520,705),(690,900))): ui+=u(f'cv{i}',x-42,y-42,84,84,f'<div style="position:absolute;inset:0;border-radius:50%;background:#fff;border:7px solid #141414;box-sizing:border-box;text-align:center;font-weight:800;font-size:50px;line-height:66px">{i+1}</div>')
# 10 · partenaire
ui+=d('bq','boutique',510,560,470)+u('mo',70,790,250,250,PS('julie',250))+u('mi',700,790,250,250,PS('toi',250,'#9BD9B0'))+p('mot',195,1060,'toi',62,'j')+p('mit',825,1060,'moi',62,'v')
ui+=u('da',150,500,340,340,PS('julie',340))+u('db',530,500,340,340,PS('toi',340,'#9BD9B0'))+st('dc',500,900,'PARTENAIRES',100)
ui+=d('ia','ampoule',210,530,300)+d('ib','chrono',810,530,300)+p('iat',210,850,'toi',66,'j')+p('ibt',810,850,'moi',66,'v')+d('ic','boutique',510,680,400)+p('ict',510,1085,'ton projet',66)
for i,(n,k,c) in enumerate((('toi','julie','#F6C21C'),('moi','toi','#2FA36B'))): ui+=u(f'pi{i}',80,540+i*270,840,220,ab(24,24,svg(k,150),'width:150px;height:150px;border-radius:22px;overflow:hidden;background:#DFF1E6')+ab(204,22,n,'font-size:72px;line-height:1')+ab(204,112,'','width:580px;height:70px;border:7px solid #141414;border-radius:20px;box-sizing:border-box;background:#fff')+f'<div class="jg" style="left:211px;top:119px;width:566px;height:56px;border-radius:13px;background:{c};transform-origin:0 50%"></div>','car')
ui+=u('cr',80,500,720,600,'<div class="cl" style="top:0;height:120px;background:#F6C21C;border-bottom:8px solid #141414;border-radius:22px 22px 0 0;font-size:80px;line-height:112px">Mes critères</div>'+''.join(ab(40,156+i*142,'',f'width:104px;height:104px;border:8px solid #141414;border-radius:22px;box-sizing:border-box;background:#fff')+f'<div class="ck" style="left:56px;top:{172+i*142}px;width:72px;height:72px;filter:invert(1)">{OK}</div>'+ab(184,166+i*142,t,'font-size:80px;line-height:1;white-space:nowrap') for i,t in enumerate(('ton projet','ton sérieux','ton action'))),'car')+d('lo','loupe',835,870,210)
ui+=st('ser',510,560,'SÉRIEUX',170)+d('ecl','eclair',510,780,300)+p('ect',510,1090,'tu passes à l’action',62,'v')
# 11 · comment répondre
ui+=u('com',70,640,860,190,ab(26,26,PS('julie',122))+ab(180,56,'<span id="ecr"></span><span id="bar" style="color:#E0402A">|</span>','font-size:84px;line-height:1;white-space:nowrap'),'car')+p('comt',510,900,'en commentaire',72,'r')
ui+=u('pro',270,490,480,640,'<div>'+ab(149,34,svg('toi',138),'width:150px;height:150px;border-radius:50%;border:7px solid #141414;background:#F6C21C;overflow:hidden;box-sizing:border-box')+ab(0,200,'@claudiomarcelly','right:0;text-align:center;font-weight:800;font-size:40px;letter-spacing:-.04em')+ab(94,262,'','width:260px;height:20px;border-radius:10px;background:#DAD5CB')+'<div class="lien" id="lnk" style="left:34px;top:312px;width:380px;height:92px;font-size:52px;line-height:74px">partenaires</div>'+''.join(ab(26+i*134,440+j*96,'',f'width:126px;height:88px;border-radius:12px;background:{c}') for j in range(2) for i,c in enumerate(('#DFF1E6','#FBE0D9','#FEF3C7')))+'</div>','ecr')+u('cur',600,880,150,174,CUR)
ui+=''.join(d(f'en{i}','envel',(190,500,810)[i],(520,600,520)[i],285) for i in range(3))+d('lo2','loupe',540,800,300)
ui+=u('cd',190,490,640,520,'<div class="cl" style="top:0;height:120px;background:#9BD9B0;border-bottom:8px solid #141414;border-radius:22px 22px 0 0;font-size:80px;line-height:112px">Conditions</div>'+''.join(f'<div class="ln" style="left:40px;top:{156+i*112}px;width:544px;height:80px"><div style="position:absolute;left:0;top:0;width:80px;height:80px;border-radius:50%;background:#2FA36B;border:7px solid #141414;box-sizing:border-box"></div><div style="position:absolute;left:18px;top:18px;width:44px;height:44px">{OK}</div><div style="position:absolute;left:110px;top:26px;width:{w}px;height:28px;border-radius:14px;background:#D0CBC0"></div></div>' for i,w in enumerate((420,350,390))),'car')+p('cdt',510,1050,'avant de commencer',68,'j')
# 12 · fin
ui+=JO('sf')+d('sfp','empr',800,806,180)
ui+=u('pi',60,820,900,26,'','','background:#141414;border-radius:13px;')+u('la',470,540,280,280,PS('julie',280))+p('lat',610,440,'toi',62,'j')+u('lb',110,600,220,220,PS('ami',220,'#D8D3CA'))+d('ld','drapeau',890,560,260)+p('ldt',500,900,'déjà parti',84,'v')
ui+=u('tv',300,480,420,640,f'<div><div class="cl" style="top:0;bottom:0;background:#FEF3C7"></div><div style="left:84px;top:90px;width:220px;height:220px">{PLAY}</div>'+'<div class="cl" style="top:370px"><span class="pt"></span><span class="pt"></span><span class="pt"></span></div></div>','ecr')
a=h.index('    <!-- 1 · accroche (= dernière image) -->'); b=h.index('  </div>\n</div>\n\n<script>'); h=h[:a]+ui+h[b:]
_o='OFF(sel, (out || fin) - 0.2); });'; assert h.count(_o)==1
h=h.replace(_o,'OFF(sel, (out || fin) - 0.2); tl.set(sel, { autoAlpha: 0 }, Math.max((out || fin) + 0.01, t + 0.5)); }); // la sortie gagne toujours')
a=h.index('  const TITRES = '); b=h.index('  for (let i = 1; i < GK.length; i++) { const d = Math.hypot')
out=h[h.index('  const tImg = DURATION'):h.index('  // ---------- accroche')]
ACTS=[[2.5, "sceptique", "repos"], [3.9, "surpris", "repos"], [4.9, "malin", "pointe"], [6.3, "insiste", "pointe"], [7.5, "content", "repos"], [8.5, "parle", "pointe"], [9.6, "wow", "repos"], [10.6, "parle", "repos"], [11.6, "insiste", "pointe"], [13.1, "content", "repos"], [14.5, "wow", "salue"], [15.4, "malin", "repos"], [16.4, "content", "pointe"], [17.6, "insiste", "pointe"], [18.9, "malin", "repos"], [20.6, "content", "salue"], [22.4, "determine", "pointe"], [23.8, "content", "repos"], [25.3, "insiste", "pointe"], [26.3, "content", "repos"], [27.2, "content", "pointe"], [28.9, "parle", "repos"], [30.1, "content", "repos"], [31.0, "wow", "salue"], [31.9, "insiste", "pointe"], [33.0, "malin", "repos"], [33.9, "parle", "pointe"], [34.9, "content", "repos"], [35.7, "parle", "pointe"], [36.6, "malin", "repos"], [37.2, "content", "pointe"], [38.2, "content", "repos"], [39.2, "wow", "salue"], [39.9, "insiste", "pointe"], [41.0, "malin", "repos"], [42.1, "determine", "pointe"], [43.4, "insiste", "repos"], [44.3, "parle", "repos"], [45.4, "insiste", "pointe"], [46.6, "content", "repos"], [48.0, "parle", "pointe"], [49.4, "malin", "repos"], [50.4, "determine", "croise"], [51.5, "parle", "pointe"], [52.7, "malin", "repos"], [53.9, "insiste", "pointe"], [55.2, "content", "repos"], [56.5, "determine", "croise"], [57.8, "parle", "repos"], [59.0, "insiste", "pointe"], [60.4, "question", "repos"], [61.6, "wow", "salue"], [62.8, "parle", "pointe"], [64.3, "wow", "repos"], [65.5, "content", "pointe"], [66.7, "content", "repos"], [67.5, "malin", "pointe"], [68.8, "content", "salue"], [70.0, "parle", "pointe"], [71.2, "malin", "repos"], [72.4, "insiste", "pointe"], [73.2, "content", "salue"], [73.9, "content", "repos"], [75.2, "parle", "pointe"], [76.3, "content", "repos"], [77.7, "determine", "croise"], [79.5, "insiste", "pointe"], [81.1, "determine", "croise"], [82.5, "insiste", "pointe"], [83.6, "question", "repos"], [84.6, "insiste", "pointe"], [86.2, "content", "pointe"], [87.5, "insiste", "pointe"], [88.5, "parle", "repos"], [89.9, "determine", "pointe"], [91.3, "content", "repos"], [92.5, "insiste", "pointe"], [93.6, "content", "repos"], [94.5, "wow", "salue"], [95.4, "malin", "repos"], [96.1, "sceptique", "repos"]]
LK=[[2.5, -5], [3.9, 5], [4.9, 0], [7.5, 4], [9.6, 5], [11.6, -4], [14.5, -5], [15.4, 5], [16.4, 0], [18.9, 4], [22.4, 5], [25.3, -4], [27.2, -5], [28.9, 5], [30.1, 0], [31.9, 4], [33.9, 5], [35.7, -4], [37.2, -5], [38.2, 5], [39.2, 0], [41.0, 4], [43.4, 5], [45.4, -4], [48.0, -5], [49.4, 5], [50.4, 0], [52.7, 4], [55.2, 5], [57.8, -4], [60.4, -5], [61.6, 5], [62.8, 0], [65.5, 4], [67.5, 5], [70.0, -4], [72.4, -5], [73.2, 5], [73.9, 0], [76.3, 4], [79.5, 5], [82.5, -4], [84.6, -5], [86.2, 5], [87.5, 0], [89.9, 4], [92.5, 5], [94.5, -4], [96.1, -5]]
js='  const TITRES = '+json.dumps([[i,t,f] for i,_,t,f,_ in TT])+';\n  // SCÈNES (temps en secondes, relevés sur Audio/words-final.json)\n'+out+r"""  // ---------- accroche ----------
  const GRIS = (sel, t, v = 1) => tl.fromTo(sel, { filter: "grayscale(0)", opacity: 1 }, { filter: "grayscale(1)", opacity: v, duration: 0.2, immediateRender: false }, t);
  const FEU = (sel, t, son = "splash") => { tl.fromTo(sel, { scale: 1, rotation: 0 }, { keyframes: [{ scale: 0.25, duration: 0.09 }, { scale: 1.18, rotation: 45, duration: 0.22, ease: "power3.out" }, { scale: 1, rotation: 60, duration: 0.25 }], immediateRender: false }, t); SFX(son, t + 0.08, -19); };
  CAM(0.02, { s: 1.03, y: -8, d: 2.3, e: "sine.inOut" });
  BOUGE("#pa", 0.3); BOUGE("#pb", 0.42); PULSE("#sa", 0.68, 1.09); SFX("coins", 0.68, -17); BOUGE("#pc", 1.1); BOUGE("#pd", 1.2); PULSE("#title", 1.62, 1.06); SFX("ding1", 1.62, -19);
  OUT("#title", 2.28, 0.18); ["#sa", "#pa", "#pb", "#pc", "#pd"].forEach((s) => OFF(s, 2.3, { y: 40 }));
  TITRES.forEach(([id, t, fin]) => TI("#" + id, t, fin));
  // ---------- partout, puis le plan ----------
  SC(4.78, [["bl0", 2.65, "g", "notif"], ["bl1", 3.24, "d", "notif"], ["bl2", 3.93, "g", "notif"]]); ["#bl0", "#bl1", "#bl2"].forEach((s, i) => BOUGE(s, 4.3 + i * 0.04));
  SC(6.3, [["idee", 4.95, "pop", "shimmer"]]); PULSE("#idee", 5.62, 1.09); SFX("ding1", 5.62, -18);
  SC(8.32, [["se", 6.3, "bas"]]); tl.fromTo(".sej", { scale: 0 }, { scale: 1, duration: 0.24, ease: SPRING, stagger: 0.05, immediateRender: false }, 6.6); tl.set("#sel", { autoAlpha: 0 }, 0); tl.fromTo("#sel", { autoAlpha: 0, scale: 0.5 }, { autoAlpha: 1, scale: 1, duration: 0.3, ease: SPRING, immediateRender: false }, 7.1); SFX("uipop", 7.1, -14); PULSE("#se", 7.64, 1.04);
  // ---------- la psychologie ----------
  BG(2, 8.3); SC(10.4, [["ce", 8.65, "g"], ["fi", 9.13, "d", "glass"], ["cet", 9.53]]); PULSE("#ce", 9.3, 1.06); BOUGE("#fi", 9.85);
  SC(13.02, [["o0", 11.52, "bas", "ding0"], ["o1", 11.87, "bas", "ding1"], ["o2", 12.34, "bas", "ding2"]]); SC(11.5, [["cer", 10.55, "pop"]]);
  SC(15.24, [["ci", 13.1, "bas"], ["cit", 14.48]]); PULSE("#ci", 13.84, 1.07); SFX("thud", 13.84, -16); PULSE("#cit", 14.7, 1.08);
  BG(1, 15.2); SC(17.44, [["ce2", 15.4, "bas"], ["ce2x", 16.14, "x", "ding2"], ["ce2t", 16.55]]); PULSE("#ce2", 15.9, 1.07);
  // ---------- reste ----------
  BG(3, 17.42); SC(18.8, [["ca", 17.6, "bas"]]); BOUGE("#ca", 18.2); SFX("shimmer", 18.2, -18);
  SC(22.2, [["f0", 19.0, "g"], ["f1", 20.7, "d"]]); PULSE("#f0", 19.95, 1.06); SFX("ding1", 19.95, -18); PULSE("#f1", 21.7, 1.06); SFX("ding2", 21.7, -18);
  // ---------- trois clés ----------
  BG(1, 22.18); SC(25.2, [["k0", 22.5, "haut", "ding0"], ["k1", 23.0, "haut", "ding1"], ["k2", 23.35, "haut", "ding2"], ["kb", 23.8, "bas"]]); PULSE("#kb", 24.4, 1.07); ["#k0", "#k1", "#k2"].forEach((s, i) => BOUGE(s, 24.45 + i * 0.05));
  // ---------- clé 1 ----------
  SC(27.1, [["kk1", 25.28, "haut", "ding0"], ["e0", 25.88], ["e1", 26.06], ["e2", 26.24], ["e3", 26.42]]);
  SC(28.74, [["es", 27.2, "bas"], ["est", 27.95, "st"]]);
  SC(30.05, [["p0", 28.85, "bas"], ["p0t", 29.2]]); PULSE("#p0", 29.4, 1.07); SC(31.0, [["p1", 30.05, "doux", "ding1"], ["p1t", 30.15]]); PULSE("#p1", 30.3, 1.06); SC(31.74, [["p2", 30.94, "doux", "ding2"], ["p2t", 31.05]]); PULSE("#p2", 31.2, 1.06);
  // ---------- clé 2 ----------
  FLIP(31.9, "chemise", "#1F6F78"); BG(2, 31.7); SC(33.8, [["kk2", 31.88, "haut", "ding1"], ["kc", 32.55, "g"], ["kd", 33.0, "d"]]); BOUGE("#kd", 33.35);
  SC(35.54, [["vi", 33.9, "g"], ["fl", 34.5, "doux"], ["ac", 34.68, "d"]]); PULSE("#ac", 35.09, 1.07); SFX("ding1", 35.09, -18);
  SC(37.96, [["g0", 35.66, "bas", "ding0"], ["g1", 36.45, "bas", "ding1"], ["g2", 37.17, "bas", "ding2"], ["gt", 36.85]]);
  SC(39.75, [["co", 38.05, "bas"], ["cot", 38.8]]); tl.set("#jc", { scaleX: 0 }, 0); tl.fromTo("#jc", { scaleX: 0.06 }, { scaleX: 0.92, duration: 0.95, ease: "power2.inOut", immediateRender: false }, 38.3); SFX("swell", 38.3, -20); PULSE("#co", 39.2, 1.04);
  // ---------- clé 3 ----------
  FLIP(39.95, "tshirt", "#3D6FB4"); BG(1, 39.72); SC(41.95, [["kk3", 39.88, "haut", "ding2"], ["gp", 40.6, "bas"]]); PULSE("#gp", 41.15, 1.1);
  SC(44.12, [["j0", 42.05, "bas", "ding0"], ["j1", 42.76, "bas", "ding1"], ["j2", 43.42, "bas", "ding2"]]); PULSE("#j2", 43.75, 1.06);
  // ---------- l'exemple ----------
  BG(3, 44.1); SC(47.9, [["ag", 44.35, "haut"], ["pr0", 45.95, "bas"], ["pr1", 46.1, "bas"], ["pr2", 46.25, "bas"], ["prx", 46.95, "x", "ding2"], ["prt", 47.15]]); PULSE("#ag", 44.95, 1.05); PULSE("#agh", 45.6, 1.16); SFX("ding1", 45.6, -17); tl.to("#pr0, #pr2", { opacity: 0.35, duration: 0.2 }, 46.92); PULSE("#pr1", 46.92, 1.09);
  SC(50.22, [["ah", 48.0, "haut"], ["fo", 48.95, "g"], ["tl", 49.2, "d", "notif"], ["fot", 49.58]]); BOUGE("#tl", 49.6);
  // ---------- le dropshipping ----------
  BG(2, 50.2); SC(53.72, [["d1", 50.6, "g"], ["d2", 52.5, "d"]]); PULSE("#d1", 51.95, 1.05); SFX("ding1", 51.95, -18); PULSE("#d2", 53.22, 1.04);
  SC(55.12, [["bi", 53.82, "bas", "coins"], ["bit", 54.4]]); PULSE("#bi", 54.35, 1.06);
  SC(56.42, [["li", 55.2, "g"], ["lix", 55.6, "x", "ding2"], ["lit", 55.8]]);
  BG(4, 56.4); SC(60.16, [["r0", 57.7, "bas", "ding0"], ["r1", 58.6, "bas", "ding1"], ["r2", 59.35, "bas", "ding2"]]); SC(57.65, [["bou", 56.6, "pop"]]); PULSE("#r0", 58.05, 1.05); PULSE("#r1", 58.95, 1.05);
  // ---------- cinq ventes ----------
  BG(1, 60.12); SC(61.55, [["cb", 60.35, "bas"]]); PULSE("#cb", 60.9, 1.08);
  SC(62.6, [["cinq", 61.57, "haut", "boom"], ["cinv", 61.94, "pop", "ding2"]]); SHK.push(61.72);
  SC(65.4, [["v0", 62.7, "bas", "tick"], ["v1", 62.82, "bas", "tick"], ["v2", 62.94, "bas", "tick"], ["v3", 63.06, "bas", "tick"], ["v4", 63.18, "bas", "tick"], ["tot", 63.9], ["tov", 64.55], ["tox", 64.3, "doux"]]); ROLLF("tot", 0, 200, 63.92, 0.5, (v) => Math.round(v) + " €"); PULSE("#tot", 64.5, 1.1); SFX("kaching", 64.45, -15);
  SC(67.34, [["h0", 65.5, "bas"], ["h1", 65.62, "bas"], ["h2", 65.74, "bas"], ["h3", 65.86, "bas"], ["h4", 65.98, "bas"]]); [0, 1, 2, 3, 4].forEach((i) => { XPOP("#hc" + i, 66.4 + i * 0.1); SFX("tick", 66.4 + i * 0.1, -16); OFF("#hc" + i, 67.14); });
  SC(69.8, [["ch", 67.45, "doux"], ["cv0", 67.75], ["cv1", 67.95], ["cv2", 68.15], ["cv3", 68.35], ["cv4", 68.55], ["dr", 69.0, "haut", "ding2"]]); tl.fromTo("#chp", { attr: { "stroke-dashoffset": 100 } }, { attr: { "stroke-dashoffset": 0 }, duration: 1.4, ease: "power1.inOut", immediateRender: false }, 67.6); SFX("river", 67.6, -22);
  // ---------- partenaire ----------
  FLIP(69.95, "veste", "#24477A"); BG(2, 69.75); SC(72.3, [["bq", 70.0, "bas"], ["mo", 70.2, "g"], ["mot", 70.45], ["mi", 71.5, "d"], ["mit", 71.62]]); PULSE("#bq", 70.7, 1.06); PULSE("#mi", 71.9, 1.08);
  SC(73.74, [["da", 72.4, "g"], ["db", 72.55, "d"], ["dc", 73.0, "st"]]);
  BG(3, 73.7); SC(76.12, [["ic", 73.85, "bas"], ["ict", 74.0], ["ia", 74.15, "g"], ["iat", 74.3], ["ib", 74.4, "d"], ["ibt", 74.5]]); tl.to("#ia", { x: 150, y: 90, scale: 0.55, duration: 0.45, ease: "power2.inOut" }, 75.0); tl.to("#ib", { x: -150, y: 90, scale: 0.55, duration: 0.45, ease: "power2.inOut" }, 75.0); SFX("shimmer", 75.35, -16); PULSE("#ic", 75.5, 1.14);
  SC(77.6, [["pi0", 76.2, "g"], ["pi1", 76.34, "d"]]); tl.set(".jg", { scaleX: 0 }, 0); tl.fromTo(".jg", { scaleX: 0 }, { scaleX: 0.86, duration: 0.8, ease: "power1.inOut", immediateRender: false }, 76.5); SFX("swell", 76.5, -20);
  BG(1, 77.55); SC(80.98, [["cr", 77.75, "bas"], ["lo", 78.3, "d"]]); tl.set(".ck", { scale: 0 }, 0); tl.fromTo(".ck", { scale: 0 }, { scale: 1, duration: 0.25, ease: SPRING, stagger: 0.42, immediateRender: false }, 79.46); [79.46, 79.88, 80.3].forEach((t, i) => SFX("ding" + i, t, -17)); tl.to("#lo", { keyframes: [{ y: -230, duration: 0.45 }, { y: -90, duration: 0.45 }, { y: 0, duration: 0.45 }] }, 78.75);
  SC(83.42, [["ser", 81.6, "st"], ["ecl", 82.4, "haut"], ["ect", 82.75]]); PULSE("#ecl", 82.95, 1.1); SC(81.6, [["qp", 80.95]]);
  // ---------- comment répondre ----------
  BG(3, 83.38); SC(86.12, [["com", 83.6, "bas"], ["comt", 85.3]]);
  const PH = "partenaire"; tl.set("#ecr", { textContent: "" }, 0); [...PH].forEach((c, i) => tl.set("#ecr", { textContent: PH.slice(0, i + 1) }, 84.5 + i * 0.075)); SFX("keys", 84.5, -15); [83.95, 84.15, 84.35, 85.45, 85.6].forEach((t, i) => tl.set("#bar", { autoAlpha: i % 2 }, t)); PULSE("#com", 85.35, 1.06); SFX("ding1", 85.35, -17);
  SC(88.34, [["pro", 86.2, "bas"], ["cur", 86.5, "d"]]); PULSE("#lnk", 86.8, 1.1); tl.to("#cur", { x: -30, y: -10, scale: 0.86, duration: 0.12, yoyo: true, repeat: 1 }, 87.2); PULSE("#lnk", 87.3, 1.14); SFX("uipop", 87.3, -13); SFX("ding1", 87.42, -18); PULSE("#pro", 87.94, 1.04);
  SC(89.8, [["en0", 88.45, "haut"], ["en1", 88.6, "haut"], ["en2", 88.75, "haut"], ["lo2", 88.95, "d"]]); tl.to("#lo2", { keyframes: [{ x: -230, y: -120, duration: 0.3 }, { x: 180, y: -120, duration: 0.35 }] }, 89.2);
  SC(92.28, [["cd", 89.85, "bas"], ["cdt", 91.34]]); tl.set(".ln", { autoAlpha: 0 }, 0); tl.fromTo(".ln", { autoAlpha: 0, x: -60 }, { autoAlpha: 1, x: 0, duration: 0.25, stagger: 0.3, immediateRender: false }, 90.35); [90.35, 90.65, 90.95].forEach((t) => SFX("tick", t, -15)); PULSE("#cdt", 91.75, 1.07);
  // ---------- fin ----------
  FLIP(92.45, "sweat", "#2F7D5B"); BG(2, 92.24); SC(94.28, [["sf", 92.4, "bas"], ["sfp", 93.0, "haut"]]); tl.set("#sfl", { textContent: "premier pas" }, 0); PULSE("#sfl", 93.63, 1.1); SFX("ding1", 93.63, -18);
  SC(95.94, [["pi", 94.35, "doux"], ["lb", 94.4, "g"], ["la", 94.5, "g"], ["lat", 94.8], ["ld", 94.65, "haut"], ["ldt", 95.2]]); tl.to("#la, #lat", { x: 40, duration: 0.6, ease: "power2.out" }, 95.0); SFX("whoosh-out", 95.0, -18);
  BG(1, 95.9); SC(97.24, [["tv", 96.0, "bas"]]); tl.fromTo(".pt", { y: 0 }, { y: -18, duration: 0.14, yoyo: true, repeat: 3, stagger: 0.09, immediateRender: false }, 96.4); PULSE("#tv", 96.6, 1.04); SFX("notif", 96.05, -18);
  // boucle
  CAM(tImg - 0.3, { s: 1, x: 0, y: 0, d: 0.6 });
  ["#sa", "#pa", "#pb", "#pc", "#pd"].forEach((s, i) => tl.fromTo(s, { autoAlpha: 0, x: 0, y: 60, scale: 1 }, { autoAlpha: 1, x: 0, y: 0, duration: 0.34, ease: "power3.out", immediateRender: false }, tImg + i * 0.02));
  tl.fromTo("#title", { autoAlpha: 0, x: 0, y: 30, scale: 0.92 }, { autoAlpha: 1, x: 0, y: 0, scale: 1, duration: 0.34, ease: SPRING, immediateRender: false }, tImg + 0.02); NET("#title", tImg + 0.02, 8, 0.25);
  ["#title", "#sa", "#pa", "#pb", "#pc", "#pd"].forEach(SHOW0);
  [...ACTS__, [DURATION - 0.5, INIT_EXPR, INIT_POSE]].forEach(([t, e, p]) => ACT(t - 0.06, e, p));
  LOOK(0, 0, -9); LOOKS__.forEach(([t, x], i, l) => { LOOK(t, x, -8); const n = l[i + 1] ? l[i + 1][0] : DURATION - 0.5; if (n - t > 1.5) LOOK(t + 0.95, 0, -3); }); LOOK(DURATION - 0.5, 0, -9);

""".replace('ACTS__',json.dumps(ACTS)).replace('LOOKS__',json.dumps(LK))
h=h[:a]+js+h[b:]
ids=re.findall(r' id="([\w-]+)"',h); dup={i for i in ids if ids.count(i)>1}; print('doublons :',dup)
print('absents :',[s for s in set(re.findall(r'\["(\w+)", [\d.]+',js)) if s not in ids])
h=re.sub(r'const INIT_EXPR = "\w+", INIT_POSE = "\w+";','const INIT_EXPR = "content", INIT_POSE = "salue";',h)
open(os.path.join(ICI,'..','index.html'),'w',encoding='utf-8').write(h)
