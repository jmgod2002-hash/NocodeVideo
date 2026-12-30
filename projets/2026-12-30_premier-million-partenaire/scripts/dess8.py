# dessins propres à « fournisseur et monoproduit » (complète dess.py et dess7.py)
import math
from dess7 import *
from dess import D,F,R,PA,C,L,TH,TX,K,PEAU,OR,U,svg
patte=lambda x,y,s,c:f'<g transform="translate({x} {y}) scale({s})">'+''.join(C(*q).replace('/>',f' fill="{c}"/>') for q in ((100,128,34),(54,92,18),(84,64,19),(118,64,19),(148,92,18)))+'</g>'
def gourde(): return L('M136 96 Q172 98 166 134 Q160 160 136 156',K,13)+F(R(60,84,80,110,20),'#7CC8F2',7)+L('M74 112 V168','#fff',8)+patte(66,100,.36,'#fff')+F(R(74,66,52,24,5),K,3)+F(PA('M18 20 L182 20 Q176 72 124 72 L76 72 Q24 72 18 20 Z'),'#F08A5D',7)+'<ellipse cx="100" cy="21" rx="81" ry="14" fill="#4C9BD0" stroke="#141414" stroke-width="7"/>'+L('M58 20 q10 -5 20 0 M104 24 q12 -5 24 0','#fff',5)
D['gourde']=gourde()
gt=lambda x,y,s=1:F(PA(f'M{x} {y} q{-11*s:.0f} {16*s:.0f} 0 {24*s:.0f} q{11*s:.0f} {-8*s:.0f} 0 {-24*s:.0f} Z'),'#4C9BD0',4)
D['fuite']=F(PA('M18 186 Q22 168 60 172 Q100 160 146 172 Q184 168 186 186 Q160 200 100 198 Q40 200 18 186 Z'),'#4C9BD0',6)+'<g transform="translate(14 -4) scale(.92)">'+gourde()+L('M112 118 l-10 14 l14 8 l-10 16',K,6)+'</g>'+gt(42,96,1.2)+gt(30,136)+gt(168,100,1.2)+gt(178,142)
D['gamelle']=F(PA('M34 78 L166 78 L188 158 Q188 168 176 168 L24 168 Q12 168 12 158 Z'),OR,7)+'<ellipse cx="100" cy="78" rx="68" ry="18" fill="#fff" stroke="#141414" stroke-width="7"/><ellipse cx="100" cy="80" rx="48" ry="9" fill="#C98B5A" stroke="#141414" stroke-width="4"/>'+patte(68,92,.33,'#fff')
D['laisse']=TH('M58 74 Q20 30 62 20 Q104 14 92 58 Q80 100 120 112 Q170 126 146 160','#2FA36B',12)+F(R(132,152,28,22,6),'#CFC9BE',5)+L('M146 174 q-16 14 0 20 q16 -2 10 -16',K,6)
st5=lambda x,y,r,c:'<path d="M'+' L'.join(f'{x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5):.1f} {y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5):.1f}' for i in range(10))+f' Z" fill="{c}"/>'
D['europe']=F(R(8,34,184,132,12),'#2F5FB3',7)+''.join(st5(100+44*math.sin(i*math.pi/6),100-44*math.cos(i*math.pi/6),11,'#F6C21C') for i in range(12))
D['signet']=F(PA('M52 16 H148 Q160 16 160 28 V184 L100 142 L40 184 V28 Q40 16 52 16 Z'),'#F6C21C',9)
D['avionc']='<g transform="rotate(8 100 100)">'+F(PA('M20 104 Q24 88 60 88 L160 88 Q188 92 190 106 Q186 118 160 118 L52 118 Q24 118 20 104 Z'),'#fff',6)+F(PA('M92 100 L62 156 L84 156 L132 102 Z'),'#7CC8F2',6)+F(PA('M150 90 L176 52 L190 52 L182 92 Z'),OR,6)+''.join(C(x,100,4) for x in (52,68,84,116,132))+'</g>'
D['toi']=D['ami'].replace('#2FA36B','#3D6FB4')
if __name__=='__main__':
    ks=['gourde','fuite','gamelle','laisse','europe','signet','avionc','toi','chien']
    print('<body style="margin:0;background:#DFF1E6;width:1000px;font:800 18px Inter"><div style="display:grid;grid-template-columns:repeat(5,200px)">'+''.join(f'<div style="padding:14px">{svg(k,170)}{k}</div>' for k in ks)+'</div>')
