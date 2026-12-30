# dessins propres à « premier million et partenaires » (complète dess.py à dess9.py)
import math
from dess9 import *
S=lambda d,c,w=8,f='none':f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
E=lambda x,y,r,c,w=7:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#141414" stroke-width="{w}"/>'
T=lambda x,y,s,t,c='#141414':f'<text x="{x}" y="{y}" font-family="Inter" font-weight="800" font-size="{s}" text-anchor="middle" fill="{c}" stroke="none">{t}</text>'
N='#141414'
D['sac']=S('M76 52 Q60 24 76 18 Q88 26 100 18 Q112 26 124 18 Q140 24 124 52 Z',N,8,'#2FA36B')+S('M76 58 Q14 110 24 158 Q32 186 100 186 Q168 186 176 158 Q186 110 124 58 Z',N,8,'#2FA36B')+S('M68 55 H132',N,14)+E(100,126,36,'#F6C21C')+T(100,145,52,'€')
D['piece']=E(100,100,78,'#F6C21C',10)+'<circle cx="100" cy="100" r="58" fill="none" stroke="#D59A2E" stroke-width="7"/>'+T(100,134,96,'€')
D['cerveau']=S('M98 34 Q82 12 60 26 Q36 28 38 54 Q14 66 24 96 Q12 122 36 136 Q38 164 66 162 Q84 182 98 164 Z',N,8,'#F3A6B0')+S('M102 34 Q118 12 140 26 Q164 28 162 54 Q186 66 176 96 Q188 122 164 136 Q162 164 134 162 Q116 182 102 164 Z',N,8,'#F3A6B0')+S('M60 52 Q76 56 72 74 M36 92 Q56 86 64 104 M56 136 Q62 118 80 124 M140 52 Q124 56 128 74 M164 92 Q144 86 136 104 M144 136 Q138 118 120 124',N,6)
D['fiole']=S('M80 20 V76 L30 164 Q22 184 44 184 H156 Q178 184 170 164 L120 76 V20',N,9,'#fff')+S('M56 122 H144 L168 166 Q172 180 156 180 H44 Q28 180 32 166 Z',N,0,'#9BD9B0')+S('M80 20 V76 L30 164 Q22 184 44 184 H156 Q178 184 170 164 L120 76 V20',N,9)+S('M68 20 H132',N,12)+E(82,150,9,'#fff',5)+E(116,142,6,'#fff',5)+E(108,164,6,'#fff',5)
D['cible']=E(94,108,80,'#fff',9)+E(94,108,56,'#E0402A',7)+E(94,108,32,'#fff',7)+E(94,108,11,'#E0402A',6)+S('M94 108 L168 34',N,10)+S('M156 46 L160 16 L182 -2 L184 20 L204 24 L184 44 Z',N,7,'#F6C21C')
D['cadeau']=S('M30 92 H170 V184 H30 Z',N,8,'#E0402A')+S('M18 60 H182 V94 H18 Z',N,8,'#F08A5D')+S('M86 60 H114 V184 H86 Z',N,7,'#F6C21C')+S('M100 58 Q58 8 48 34 Q46 56 100 58 Q142 8 152 34 Q154 56 100 58 Z',N,8,'#F6C21C')
def cle(c,n): return E(58,100,46,c,9)+E(58,100,17,'#fff',7) if n=='' else S('M96 88 H186 V112 H176 V136 H158 V112 H146 V130 H128 V112 H96 Z',N,8,c)+E(58,100,48,c,9)+E(58,100,31,'#fff',7)+T(58,117,48,n)
for n,c in (('1','#F6C21C'),('2','#7CC8F2'),('3','#9BD9B0')): D['cle'+n]=cle(c,n)
def pl(h,k):
    o=S(f'M100 176 V{176-h}',N,16)+S(f'M100 176 V{176-h}','#2FA36B',7)
    for i in range(k):
        y=176-h+i*34; s=1 if i%2==0 else -1
        o+=S(f'M100 {y+8} Q{100+s*18} {y-24} {100+s*62} {y-22} Q{100+s*52} {y+18} 100 {y+8} Z',N,7,'#2FA36B')
        if i==0: o+=S(f'M100 {y+8} Q{100-s*18} {y-24} {100-s*62} {y-22} Q{100-s*52} {y+18} 100 {y+8} Z',N,7,'#9BD9B0')
    return o+S('M40 190 Q46 160 100 160 Q154 160 160 190 Z',N,8,'#C98B5A')
D['pousse']=pl(62,1); D['pousse2']=pl(98,2); D['pousse3']=pl(134,4)
D['eclair']=S('M118 8 L38 112 H92 L78 192 L164 82 H108 Z',N,9,'#F6C21C')
D['crayon']='<g transform="rotate(45 100 100)">'+S('M78 34 H122 V146 L100 186 L78 146 Z',N,8,'#F6C21C')+S('M78 146 H122 L100 186 Z',N,8,'#F1D9B5')+S('M78 34 V20 Q78 8 100 8 Q122 8 122 20 V34 Z',N,8,'#E0402A')+S('M94 172 L106 172 L100 186 Z',N,5,N)+'</g>'
D['cal']=S('M24 40 H176 V180 H24 Z',N,9,'#fff')+S('M24 40 H176 V80 H24 Z',N,9,'#E0402A')+S('M62 20 V54 M138 20 V54',N,12)+''.join(f'<rect x="{42+(i%4)*31}" y="{96+(i//4)*26}" width="22" height="17" rx="4" fill="{"#F6C21C" if i==6 else "#D8D3CA"}" {"stroke=\'#141414\' stroke-width=\'5\'" if i==6 else ""}/>' for i in range(12))
D['ampoule']=S('M66 138 Q66 122 48 104 Q26 78 42 46 Q62 14 100 14 Q138 14 158 46 Q174 78 152 104 Q134 122 134 138 Z',N,9,'#FFE58A')+S('M72 138 H128 V160 H72 Z',N,8,'#CFC9BE')+S('M80 162 H120 L112 182 H88 Z',N,8,'#CFC9BE')+S('M84 136 V96 L74 78 M116 136 V96 L126 78 M84 96 H116',N,6)
D['envel']=S('M18 46 H182 V158 H18 Z',N,9,'#fff')+S('M18 46 L100 112 L182 46',N,9,'#DFF1E6')+E(158,50,24,'#E0402A')+T(158,62,34,'1','#fff')
D['empr']=S('M100 14 Q142 18 142 66 Q142 98 128 122 H74 Q58 96 58 62 Q60 14 100 14 Z',N,8,'#3D6FB4')+S('M76 136 H128 Q132 186 102 188 Q72 186 76 136 Z',N,8,'#3D6FB4')+S('M76 48 H124 M74 70 H126 M80 92 H122','#fff',7)
D['drapeau']=S('M50 14 V190',N,14)+S('M56 22 H168 L146 62 L168 102 H56 Z',N,8,'#E0402A')+st5(98,62,24,'#fff')
_b=lambda x,y,c:S(f'M{x} {y} H{x+150} V{y+84} H{x} Z',N,8,c)+E(x+75,y+42,25,'#fff',6)+T(x+75,y+56,38,'€')+E(x+22,y+42,5,N,0)+E(x+128,y+42,5,N,0)
D['argent']=_b(40,30,'#7CC8F2')+_b(26,58,'#F6C21C')+_b(10,88,'#9BD9B0')
D['fleche']=S('M20 100 H150',N,44)+S('M112 44 L172 100 L112 156',N,44)+S('M20 100 H150','#E0402A',24)+S('M112 44 L172 100 L112 156','#E0402A',24)
if __name__=='__main__':
    ks=list(D)[-25:]
    print('<meta charset="utf-8"><body style="margin:0;background:#DFF1E6;width:1200px;font:800 16px Inter"><div style="display:grid;grid-template-columns:repeat(8,150px)">'+''.join(f'<div style="padding:12px">{svg(k,125)}{k}</div>' for k in ks)+'</div>')
