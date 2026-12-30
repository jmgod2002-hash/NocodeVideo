K='#141414'
def U(shapes,fill,w=6):  # contour commun : tout en noir épais, puis tout en couleur
    a=''.join(s.replace('/>',f' fill="{K}" stroke="{K}" stroke-width="{w*2}" stroke-linejoin="round"/>') for s in shapes)
    return a+''.join(s.replace('/>',f' fill="{fill}"/>') for s in shapes)
R=lambda x,y,w,h,r=0,t='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"{t}/>'
def F(s,fill,w=6): return s.replace('/>',f' fill="{fill}" stroke="{K}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
PA=lambda d:f'<path d="{d}"/>'
C=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}"/>'
L=lambda d,c=K,w=6:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def TH(d,c,w): return L(d,K,w+11)+L(d,c,w)
TX=lambda x,y,s,t,c=K,a='middle':f'<text x="{x}" y="{y}" font-size="{s}" font-weight="800" text-anchor="{a}" fill="{c}" letter-spacing="-1.5" font-family="Inter">{t}</text>'
OR='#E0402A'; PEAU='#B97A4F'; VAG=lambda x,y,h=34:L(f'M{x} {y} q-10 {h/4:.0f} 0 {h/2:.0f} q10 {h/4:.0f} 0 {h/2:.0f}',OR,7)
D={}
gs=[R(56,44,25,96,12),R(81,28,25,110,12),R(106,34,25,100,12),R(131,52,24,86,12),R(56,92,99,66,16),R(150,96,26,62,13,' transform="rotate(38 163 150)"')]
D['gant']=U(gs,'#5A8DB8')+L('M81 66 L81 94 M106 60 L106 94 M131 72 L131 96')+F(R(52,150,106,32,10),'#2F4A66')+VAG(84,104)+VAG(106,104)+VAG(128,104)
D['chaussette']='<g transform="translate(-34 -8) scale(1.72)">'+'<path d="M40 12 L82 12 L82 56 Q82 66 90 72 L104 82 Q116 92 109 104 Q102 115 88 113 L56 108 Q40 105 40 90 Z" fill="#6FA98A" stroke="#141414" stroke-width="4" stroke-linejoin="round"/><path d="M40 12 L82 12 L82 30 L40 30 Z" fill="#fff" stroke="#141414" stroke-width="4" stroke-linejoin="round"/><path d="M90 113 Q86 96 104 83" fill="none" stroke="#141414" stroke-width="4"/></g>'+VAG(56,68)+VAG(74,68)+VAG(92,68)
D['gilet']=F(PA('M58 22 L84 22 Q100 50 116 22 L142 22 L164 52 L152 82 L154 180 L46 180 L48 82 L36 52 Z'),'#F08A5D')+L('M100 40 L100 180')+L('M49 100 L152 100 M48 134 L152 134',K,4)+VAG(72,58,30)+VAG(128,58,30)
D['ouvrier']=F(PA('M30 200 L30 168 Q32 134 70 130 L130 130 Q168 134 170 168 L170 200 Z'),'#F08A5D')+L('M62 132 L62 200 M138 132 L138 200','#FFE58A',12)+F(R(84,108,32,30,8),PEAU)+F(R(64,58,72,66,30),PEAU)+F(PA('M54 72 Q54 22 100 22 Q146 22 146 72 Z'),'#F6C21C')+F(R(44,66,112,14,7),'#F6C21C')+L('M88 24 L88 64 M112 24 L112 64',K,4)+C(86,94,5)+C(114,94,5)+L('M90 111 L110 111',K,5)
def chien(coat=False,cid=''):
    b=[R(44,88,98,46,22),R(52,122,15,54,7),R(74,122,15,54,7),R(108,122,15,54,7),R(127,122,15,54,7),R(116,46,52,56,20),R(150,68,38,24,11)]
    s=TH('M48 98 Q26 88 28 62','#C98B5A',9)+U(b,'#C98B5A')+F(R(114,46,19,42,9),'#7A4E2C')+C(156,64,5)+F(R(178,66,13,11,5),K,2)+L('M168 86 L182 86',K,4)
    m=F(PA('M58 84 L128 84 Q134 84 134 92 L132 134 Q96 144 56 134 L54 92 Q54 84 58 84 Z'),'#E0402A')+F(R(118,78,18,60,8),'#fff',5)+L('M78 84 Q90 66 102 84',K,6)+L('M56 118 L118 118','#fff',5)
    return s+(f'<g id="{cid}">{m}</g>' if cid else (m if coat else ''))
D['chien']=chien(); D['chienm']=chien(True)
D['pluie']='<g transform="translate(18 64) scale(.72)">'+chien()+'</g>'+L('M92 40 L92 106',K,7)+F(PA('M22 78 Q26 18 92 16 Q158 18 162 78 Q146 62 127 78 Q110 62 92 78 Q74 62 57 78 Q38 62 22 78 Z'),'#7CC8F2')+L('M176 30 l-6 16 M186 74 l-6 16 M12 100 l-6 16 M180 112 l-6 16 M20 146 l-6 16','#4C9BD0',6)
D['batterie']=F(R(24,64,140,76,16),'#fff',8)+F(R(166,86,16,32,6),K)+R(38,78,34,48,6,' fill="#2FA36B"')+R(78,78,34,48,6,' fill="#2FA36B"')+R(118,78,34,48,6,' fill="#2FA36B"')
D['colis']=F(R(24,54,152,122,8),'#D7A56B',7)+F(R(24,54,152,34,8),'#C98B5A',7)+R(86,56,28,60,0,' fill="#F1E3C4"')+L('M86 58 L86 116 L100 108 L114 116 L114 58',K,5)+F(R(120,134,44,28,4),'#fff',4)+L('M128 144 L156 144 M128 153 L148 153',K,4)
D['boite']=F(PA('M24 84 L4 58 L74 52 L100 84 Z'),'#C98B5A')+F(PA('M176 84 L196 58 L126 52 L100 84 Z'),'#C98B5A')+F(R(24,84,152,96,6),'#D7A56B',7)
D['planche']=L('M44 134 Q36 90 42 52 M156 134 Q164 90 158 52',K,13)+L('M44 134 Q36 90 42 52 M156 134 Q164 90 158 52','#F08A5D',6)+F(R(20,40,160,15,7),'#CFC9BE')+F(R(20,38,34,19,8),K)+F(R(146,38,34,19,8),K)+F(R(8,132,184,34,16),'#8E6CC0',7)+L('M66 149 L134 149','#fff',5)+F(R(60,112,16,22,6),'#CFC9BE',5)+F(R(124,112,16,22,6),'#CFC9BE',5)
D['tapis']=F(R(6,112,188,38,18),'#3A3835',7)+F(R(24,112,152,18,4),'#6F6B64',4)+C(24,131,8).replace('/>',' fill="#CFC9BE"/>')+C(176,131,8).replace('/>',' fill="#CFC9BE"/>')+L('M52 121 l12 0 M88 121 l12 0 M124 121 l12 0','#fff',5)
D['poids']=L('M70 70 Q70 26 100 26 Q130 26 130 70',K,26)+L('M70 70 Q70 26 100 26 Q130 26 130 70','#6F6B64',13)+F(PA('M54 66 L146 66 L178 176 L22 176 Z'),'#6F6B64',8)+TX(100,142,50,'KG','#fff')
D['bandes']=''.join(f'<ellipse cx="100" cy="{y}" rx="74" ry="25" fill="none" stroke="{K}" stroke-width="25"/><ellipse cx="100" cy="{y}" rx="74" ry="25" fill="none" stroke="{c}" stroke-width="14"/>' for y,c in ((144,'#2FA36B'),(102,'#F6C21C'),(60,'#E0402A')))
D['barre']=TH('M32 72 Q22 130 48 146 Q74 130 62 72','#E0402A',6)+TH('M138 72 Q126 130 152 146 Q178 130 168 72','#E0402A',6)+F(R(6,54,188,22,11),'#CFC9BE',7)+F(R(66,52,68,26,10),K)
D['pilules']=F(R(48,20,104,34,10),'#fff',7)+F(R(40,54,120,126,18),'#F08A5D',7)+F(R(40,86,120,62,0),'#fff',6)+L('M100 100 L100 136 M82 118 L118 118','#2FA36B',12)
D['regles']=F(R(58,14,116,148,8),'#E8E3D8')+F(R(42,26,116,148,8),'#F4F0E7')+F(R(26,38,116,148,8),'#fff')+TX(84,104,64,'§',OR)+L('M46 126 L122 126 M46 144 L122 144 M46 162 L96 162',K,6)
D['ponceuse']=F(R(78,12,44,34,8),'#CFC9BE')+L('M88 18 L88 40 M100 18 L100 40 M112 18 L112 40',K,4)+F(PA('M66 46 L134 46 Q148 110 134 176 Q132 188 120 188 L80 188 Q68 188 66 176 Q52 110 66 46 Z'),'#fff',7)+F(C(100,88,16),'#2FA36B')+L('M100 80 L100 90','#fff',5)+L('M84 132 L116 132 M84 146 L116 146 M84 160 L116 160',K,4)
def pers(torso,head,leg,arm,c='#7CC8F2'):
    return TH(leg,'#3B4A5E',20)+TH(torso,c,30)+F(R(head[0]-21,head[1]-23,42,46,19),PEAU)+F(PA(f'M{head[0]-22} {head[1]-4} Q{head[0]-26} {head[1]-32} {head[0]} {head[1]-32} Q{head[0]+24} {head[1]-32} {head[0]+20} {head[1]-10} Z'),K,3)+C(head[0]+10,head[1]+2,3.5)+TH(arm,c,13)
D['dos']=F(R(26,64,11,66,4),'#C98B5A')+F(R(28,122,64,12,4),'#C98B5A')+L('M34 134 L34 190 M86 134 L86 190',K,9)+pers('M62 112 Q46 84 82 64',(104,48),'M64 118 L108 120 L108 180','M78 74 L108 98 L134 96')+F(R(126,104,70,12,4),'#C98B5A')+L('M184 116 L184 190',K,9)+F(PA('M138 102 L176 102 L186 70 L150 70 Z'),'#CFC9BE',5)+L('M36 76 L20 66 M32 94 L14 94 M36 112 L20 122',OR,8)
D['debout']=f'<g id="plat">'+F(R(104,82,92,13,5),'#C98B5A')+F(PA('M126 80 L168 80 L178 48 L138 48 Z'),'#CFC9BE',5)+F(R(140,95,17,46,3),'#6F6B64',5)+'</g>'+F(R(136,118,25,62,4),'#3A3835',5)+F(R(116,178,66,12,5),'#3A3835',5)+TH('M58 124 L58 184','#3B4A5E',20)+TH('M58 112 L58 70','#7CC8F2',30)+F(R(39,14,42,46,19),PEAU)+F(PA('M38 33 Q34 5 60 5 Q84 5 80 27 Z'),K,3)+C(70,39,3.5)+TH('M62 80 L84 92 L108 76','#7CC8F2',13)
D['tee']=F(PA('M66 22 L84 22 Q100 40 116 22 L134 22 L184 56 L164 92 L146 82 L146 180 L54 180 L54 82 L36 92 L16 56 Z'),'#5A8DB8',7)+L('M72 48 L128 112 M128 48 L72 112','#fff',9)+L('M100 42 L100 168','#F6C21C',9)
PIL='M26 58 Q100 40 174 58 Q192 48 188 70 Q176 104 188 138 Q192 158 174 150 Q100 166 26 150 Q8 158 12 138 Q24 104 12 70 Q8 48 26 58 Z'
D['oreiller']=F(PA(PIL),'#fff',7)+L('M34 68 Q100 54 166 68 M34 140 Q100 154 166 140','#9AB9E8',7)+L('M30 62 Q42 78 40 92 M170 62 Q158 78 160 92',K,4)
D['ergo']=F(PA('M12 142 L12 92 Q18 54 54 60 Q80 66 100 84 Q122 98 146 80 Q178 62 188 98 L188 142 Q188 154 176 154 L24 154 Q12 154 12 142 Z'),'#C9B6F2',7)+L('M26 128 L174 128','#fff',7)
def lit(dort):
    e=(L('M76 77 q5 5 10 0 M94 77 q5 5 10 0',K,4) if dort else F(C(82,76,7),'#fff',3)+F(C(100,76,7),'#fff',3)+C(83,76,3)+C(101,76,3)+L('M74 62 L88 66 M94 66 L108 62',K,5))
    m=L('M84 91 q7 6 14 0',K,4) if dort else L('M84 94 q7 -6 14 0',K,4)
    z=(TX(140,58,30,'z')+TX(160,36,38,'Z')) if dort else F(PA('M176 18 A24 24 0 1 0 190 58 A30 30 0 0 1 176 18 Z'),'#F6C21C',5)
    return F(R(6,52,16,128,6),'#8A5A34')+F(R(178,104,14,76,6),'#8A5A34')+F(R(18,132,162,30,8),'#fff')+F(R(30,92,56,40,16),'#fff')+F(R(68,50,46,56,21),PEAU)+F(PA('M67 72 Q62 40 92 40 Q118 40 115 68 Q92 56 67 72 Z'),K,3)+e+m+F(PA('M58 132 L58 118 Q62 98 92 102 L160 104 Q182 106 182 132 L182 146 L58 146 Z'),'#7CC8F2' if dort else '#6F86B5')
D['eveil']=lit(False); D['dort']=lit(True)
D['cote']='<g transform="translate(0 30)">'+F(PA('M20 78 Q60 62 110 78 Q122 104 110 130 Q60 146 20 130 Q8 104 20 78 Z'),'#fff',6)+F(R(42,72,64,56,24),PEAU)+F(PA('M40 96 Q36 66 74 64 Q104 66 104 78 Q66 78 58 112 Q42 112 40 96 Z'),K,3)+L('M84 98 q0 6 0 10 M84 90 l0 4',K,4)+TH('M124 104 Q170 104 192 128','#7CC8F2',36)+'</g>'+TX(150,52,30,'z')+TX(172,32,38,'Z')
D['nuque']='<g transform="rotate(14 100 120)">'+F(R(84,96,32,44,8),PEAU)+F(R(62,30,76,78,32),PEAU)+F(PA('M60 62 Q56 16 100 16 Q144 16 140 58 Q100 42 60 62 Z'),K,3)+L('M78 70 l12 6 M122 70 l-12 6 M90 92 q10 -9 20 0',K,5)+'</g>'+F(PA('M28 200 L28 172 Q34 136 76 134 L118 134 Q164 136 172 172 L172 200 Z'),'#7CC8F2')+F(PA('M150 82 L132 112 L146 112 L134 142 L172 104 L156 104 L168 82 Z'),OR,5)
D['thermo']=F(PA('M84 28 Q84 14 100 14 Q116 14 116 28 L116 122 Q134 134 134 154 Q134 188 100 188 Q66 188 66 154 Q66 134 84 122 Z'),'#fff',7)+C(100,154,21).replace('/>',' fill="#4C9BD0"/>')+L('M100 150 L100 112','#4C9BD0',13)+L('M126 38 L140 38 M126 60 L140 60 M126 82 L140 82',K,5)
D['vigne']=F(R(14,14,172,172,18),'#fff',8)+F(R(32,32,136,84,8),'#FFE58A',5)+F(PA('M84 52 L84 96 L122 74 Z'),OR,5)+TX(100,163,46,'PUB')
D['boutique']=F(R(26,78,148,106,6),'#fff',7)+F(R(42,112,42,72,4),'#7CC8F2',5)+F(R(100,112,58,42,4),'#FFE58A',5)+''.join(F(PA(f'M{16+i*33.6:.1f} 30 L{16+(i+1)*33.6:.1f} 30 L{16+(i+1)*33.6:.1f} 78 Q{16+(i+.5)*33.6:.1f} 98 {16+i*33.6:.1f} 78 Z'),OR if i%2==0 else '#fff',5) for i in range(5))
D['loupe']=L('M124 124 L180 180',K,30)+L('M126 126 L178 178','#C98B5A',16)+f'<circle cx="80" cy="80" r="58" fill="rgba(124,200,242,.28)" stroke="{K}" stroke-width="16"/>'
def cal(m,n=''): return F(R(20,30,160,156,18),'#fff',8)+F(PA('M20 48 Q20 30 38 30 L162 30 Q180 30 180 48 L180 82 L20 82 Z'),OR,8)+L('M62 16 L62 44 M138 16 L138 44',K,11)+TX(100,71,33,m,'#fff')+(TX(100,163,82,n) if n else ''.join(R(38+i*33,98+j*27,22,17,4,' fill="#D8D3CA"') for i in range(4) for j in range(3)))
D['janv']=cal('JANV.'); D['fevr']=cal('FÉVR.'); D['mars']=cal('MARS'); D['un']=cal('JANV.','1')
D['ami']=F(R(84,96,32,44,8),PEAU)+F(R(62,30,76,78,32),PEAU)+F(PA('M60 62 Q56 16 100 16 Q144 16 140 58 Q100 42 60 62 Z'),K,3)+C(84,74,5)+C(116,74,5)+L('M88 90 q12 9 24 0',K,5)+F(PA('M28 200 L28 172 Q34 136 76 134 L124 134 Q166 136 172 172 L172 200 Z'),'#2FA36B')
D['patte']=C(100,128,34)+C(54,92,18)+C(84,64,19)+C(118,64,19)+C(148,92,18)
svg=lambda n,w,x='':f'<svg viewBox="0 0 200 200" width="{w}" height="{w}" style="display:block;overflow:visible"{x}>{D[n]}</svg>'
if __name__=='__main__':
    h='<body style="margin:0;background:#F1EEE8;width:1400px;font:800 18px Inter"><div style="display:grid;grid-template-columns:repeat(7,200px)">'+''.join(f'<div style="padding:12px">{svg(k,160)}{k}</div>' for k in D)+'</div>'
    open('/tmp/claude-0/s/425543874899/scratchpad/dess.html','w').write(h)
