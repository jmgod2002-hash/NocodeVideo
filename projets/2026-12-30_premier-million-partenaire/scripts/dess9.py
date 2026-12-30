# dessins propres à « bonne année 2027 » (complète dess.py, dess7.py et dess8.py)
import math
from dess8 import *
def feu(c,c2,n=12):
    o=''
    for i in range(n):
        a=2*math.pi*i/n; r1,r2=(34,84) if i%2==0 else (30,62)
        x=lambda r:f'{100+r*math.sin(a):.1f} {100-r*math.cos(a):.1f}'
        o+=L(f'M{x(r1)} L{x(r2)}',K,15)+L(f'M{x(r1)} L{x(r2)}',c if i%2==0 else c2,8)
        px,py=x(r2+12).split(); o+=C(px,py,5).replace('/>',f' fill="{c2 if i%2==0 else c}"/>')
    return o
D['feur']=feu('#E0402A','#F6C21C'); D['feub']=feu('#3D6FB4','#F08A5D'); D['feuv']=feu('#2FA36B','#F6C21C')
D['trophee']=L('M52 44 Q18 44 26 78 Q32 100 62 100 M148 44 Q182 44 174 78 Q168 100 138 100',K,20)+L('M52 44 Q18 44 26 78 Q32 100 62 100 M148 44 Q182 44 174 78 Q168 100 138 100',OR,8)+F(PA('M48 26 H152 V74 Q152 122 100 126 Q48 122 48 74 Z'),OR,7)+F(PA('M88 124 H112 V152 H88 Z'),OR,7)+F(R(58,150,84,28,8),'#C98B5A',7)+st5(100,72,28,'#fff')
D['etoile']=L('M120 104 L18 172 M104 84 L14 128 M136 122 L62 184','#7CC8F2',11)+'<path d="M'+' L'.join(f'{136+(52 if i%2==0 else 23)*math.sin(i*math.pi/5):.1f} {70-(52 if i%2==0 else 23)*math.cos(i*math.pi/5):.1f}' for i in range(10))+' Z" fill="#F6C21C" stroke="#141414" stroke-width="8" stroke-linejoin="round"/>'
D['urne']=F(PA('M24 84 H176 V178 Q176 188 166 188 H34 Q24 188 24 178 Z'),'#3D6FB4',8)+F(R(14,66,172,30,8),'#7CC8F2',7)+F(R(62,75,76,11,5),K,0)+F(PA('M70 14 H130 V78 H70 Z'),'#fff',7)+L('M84 40 L96 52 L118 26','#2FA36B',9)
D['oeil']=F(PA('M12 100 Q100 14 188 100 Q100 186 12 100 Z'),'#fff',9)+F('<circle cx="100" cy="100" r="38"','#4C9BD0',8) if False else '<path d="M12 100 Q100 14 188 100 Q100 186 12 100 Z" fill="#fff" stroke="#141414" stroke-width="9" stroke-linejoin="round"/><circle cx="100" cy="100" r="38" fill="#4C9BD0" stroke="#141414" stroke-width="8"/><circle cx="100" cy="100" r="17" fill="#141414"/><circle cx="112" cy="88" r="8" fill="#fff"/>'
D['papier']='<path d="M10 92 L190 18 L128 180 L92 122 Z" fill="#fff" stroke="#141414" stroke-width="8" stroke-linejoin="round"/><path d="M190 18 L92 122 L86 176 L112 152" fill="#7CC8F2" stroke="#141414" stroke-width="8" stroke-linejoin="round"/>'
D['camb']=F(R(40,8,120,184,22),K,2)+R(50,24,100,150,8,' fill="#DFF1E6"')+'<g transform="translate(56 62) scale(.44)">'+D['boutique']+'</g>'+C(64,38,7).replace('/>',f' fill="{OR}"/>')+TX(96,46,20,'REC')
if __name__=='__main__':
    ks=list(D)
    print('<meta charset="utf-8"><body style="margin:0;background:#DFF1E6;width:1200px;font:800 16px Inter"><div style="display:grid;grid-template-columns:repeat(10,120px)">'+''.join(f'<div style="padding:8px">{svg(k,100)}{k}</div>' for k in ks)+'</div>')
