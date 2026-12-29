from dess import *
from dess import D,F,R,PA,C,L,TH,TX,K,PEAU,OR,U
def fillc(x,y,r,c,w=6): return F(C(x,y,r),c,w)
def lampe(on):
    g='<path d="M118 78 L36 196 L196 196 L160 84 Z" fill="#FFE58A" opacity=".85"/>' if on else ''
    return g+TH('M56 150 Q30 96 66 62 Q92 40 122 54','#CFC9BE',9)+F(R(30,146,56,26,8),'#E0402A',6)+F(R(38,168,40,16,5),'#141414',4)+F(PA('M112 40 L160 62 Q170 74 160 88 L104 74 Q96 52 112 40 Z'),'#E0402A',6)+(F(PA('M106 74 L160 88 Q146 104 124 98 Q108 92 106 74 Z'),'#FFF7D0',5) if on else L('M106 74 L160 88',K,6))
D['lampe']=lampe(False); D['lampeon']=lampe(True)
D['usine']=F(R(136,30,26,80,3),'#CFC9BE')+F(PA('M16 180 L16 96 L56 70 L56 96 L96 70 L96 96 L136 70 L136 96 L184 96 L184 180 Z'),'#E98B6A',7)+''.join(F(R(x,116,24,22,3),'#FFE58A',4) for x in (32,70,108,146))+F(R(84,148,32,32,3),'#6F6B64',5)+fillc(158,20,10,'#fff',4)+fillc(176,10,8,'#fff',4)
def julie(expr='n'):
    y={'n':L('M88 92 q12 7 24 0',K,5),'w':F(PA('M86 90 Q100 112 114 90 Z'),'#fff',4),'q':L('M90 96 q10 -7 20 0',K,5)}[expr]
    s=L('M76 60 q8 -6 16 -1 M108 59 q8 -5 16 1',K,4)
    return F(PA('M54 140 Q42 58 70 30 Q100 8 130 30 Q158 58 146 140 Q126 152 100 150 Q74 152 54 140 Z'),'#7A4324',6)+F(R(86,98,28,44,8),'#E9B48C',5)+F(R(66,34,68,74,30),'#E9B48C',5)+F(PA('M64 66 Q62 30 100 28 Q138 30 136 66 Q124 44 92 42 Q74 46 64 66 Z'),'#7A4324',4)+C(84,74,5)+C(116,74,5)+s+y+F(PA('M30 200 L30 172 Q36 142 78 138 Q100 152 122 138 Q164 142 170 172 L170 200 Z'),'#8E6CC0',6)
D['julie']=julie(); D['juliew']=julie('w'); D['julieq']=julie('q')
D['mari']=F(R(66,40,68,74,30),'#D9A27A',5)+F(PA('M62 68 Q58 26 100 26 Q142 26 138 66 Q100 50 62 68 Z'),K,3)+L('M78 80 q7 6 14 0 M108 80 q7 6 14 0 M92 98 q8 5 16 0',K,5)
D['lit2']=(F(R(4,36,192,70,14),'#8A5A34',6)+F(R(16,72,78,40,14),'#fff',5)+F(R(106,72,78,40,14),'#fff',5)
 +'<g transform="translate(6 4) scale(.5)">'+D['mari'].replace('stroke-width="5"','stroke-width="8"')+'</g>'
 +'<g transform="translate(92 -2) scale(.54)">'+julie('q').split('<path d="M30 200')[0]+'</g>'
 +F(PA('M4 106 Q50 92 100 104 Q150 92 196 106 L196 186 L4 186 Z'),'#6F86B5',6)+L('M100 106 L100 184','#5A6E98',4)
 +F(PA('M118 104 L146 112 L174 104 L174 140 L146 148 L118 140 Z'),'#fff',5)+L('M146 112 L146 148',K,4)+L('M126 116 l12 4 M126 126 l12 4 M154 120 l12 -4 M154 130 l12 -4','#8C867B',3)
 +TX(20,50,22,'z','#fff')+TX(36,32,28,'Z','#fff'))
D['maison']=F(PA('M14 98 L100 24 L186 98 Z'),OR,7)+F(R(34,96,132,88,4),'#fff',7)+F(R(84,126,34,58,3),'#C98B5A',5)+F(R(48,112,26,26,3),'#7CC8F2',5)+F(R(128,112,26,26,3),'#7CC8F2',5)
D['chrono']=F(R(88,8,24,22,4),'#CFC9BE',5)+L('M158 44 L170 32',K,12)+fillc(100,108,76,'#fff',9)+L('M100 48 V58 M100 158 V168 M40 108 H50 M150 108 H160',K,7)
D['billet']=F(R(12,56,176,92,14),'#7CC8F2',7)+L('M136 60 V144',K,4).replace('/>',' stroke-dasharray="8 9"/>')+F(PA('M36 108 L104 84 Q118 80 118 90 Q116 96 104 100 L88 106 L66 132 L58 132 L68 112 L50 118 L42 126 L36 124 Z'),'#fff',5)+TX(161,108,19,'VOL')
D['panier']=L('M14 40 L42 40 L62 128 L158 128',K,12)+F(PA('M46 58 L180 58 L162 112 L58 112 Z'),'#F6C21C',7)+L('M84 60 L88 110 M114 60 L114 110 M146 60 L140 110',K,5)+fillc(76,156,14,'#fff')+fillc(144,156,14,'#fff')
D['entrepot']=F(PA('M10 82 L100 28 L190 82 L190 182 L10 182 Z'),'#CFC9BE',7)+F(R(42,96,116,86,3),'#6F6B64',6)+''.join(F(R(x,y,34,30,3),'#D7A56B',4) for x,y in ((48,150),(83,150),(118,150),(65,119),(100,119)))
D['pile']=''.join(F(R(x,y,54,46,4),'#D7A56B',5)+R(x+21,y+3,12,40,0,' fill="#F1E3C4"') for x,y in ((16,134),(73,134),(130,134),(44,86),(101,86),(73,38)))
D['toi']=D['ami'].replace('#2FA36B','#D59A2E')
D['guide']=F(PA('M36 22 L150 22 Q162 22 162 34 L162 178 L48 178 Q36 178 36 166 Z'),'#F6C21C',7)+L('M52 24 V176',K,5)+TX(108,74,30,'GUIDE')+''.join(L(f'M72 {y} l8 8 l14 -16 M104 {y} H144',K,5) for y in (100,126,152))
D['appel']=F(R(14,36,128,112,20),'#fff',7)+F(PA('M142 80 L186 54 L186 130 L142 104 Z'),'#2FA36B',7)+fillc(78,78,20,PEAU,5)+F(PA('M44 142 Q46 108 78 108 Q110 108 112 142 Z'),'#D59A2E',5)
D['camera']=F(R(40,8,120,184,22),K,2)+R(50,24,100,150,8,' fill="#DFF1E6"')+'<g transform="translate(52 50) scale(.48)">'+lampe(True)+'</g>'+C(64,38,7).replace('/>',f' fill="{OR}"/>')+TX(96,46,20,'REC')
if __name__=='__main__':
    ks=['lampe','lampeon','usine','julie','juliew','julieq','lit2','maison','chrono','billet','panier','entrepot','pile','toi','guide','appel','camera']
    h='<body style="margin:0;background:#8b93a5;width:1400px;font:800 18px Inter"><div style="display:grid;grid-template-columns:repeat(6,230px)">'+''.join(f'<div style="padding:12px">{svg(k,200)}{k}</div>' for k in ks)+'</div>'
    open('/tmp/claude-0/s/425543874899/scratchpad/d7.html','w').write(h)
D['video']=F(R(40,8,120,184,22),K,2)+R(50,24,100,150,8,' fill="#DFF1E6"')+'<g transform="translate(46 40) scale(.5)">'+lampe(True)+'</g>'+F(PA('M136 92 q-9 -11 -13 -1 q0 7 13 15 q13 -8 13 -15 q-4 -10 -13 1 Z'),OR,3)+F(R(56,150,66,14,7),'#fff',3)
