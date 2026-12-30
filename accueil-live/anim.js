const NS="http://www.w3.org/2000/svg",$=i=>document.getElementById(i),D=40,ST=8,HOLD=7,A=MODE=="accueil";
const put=(id,h)=>{$(id).innerHTML=h};
const card=(x,y,w,h,f="#fff",r=22)=>`<rect x="${x+14}" y="${y+14}" width="${w}" height="${h}" rx="${r}" fill="url(#sh)"/><rect class="k" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}"/>`;
const title=(a,b,it,c="")=>`<text class="t" x="64" y="524">${a}</text><text class="t" x="64" y="616">${b}<tspan class="it">${it}</tspan>${c}</text>`;
const use=(id,x,y,s=1,g="")=>`<g ${g}><use href="#${id}" transform="translate(${x} ${y}) scale(${s})"/></g>`;
const tx=(x,y,s,t,o="")=>`<text x="${x}" y="${y}" style="font-size:${s}px;letter-spacing:${-s*.03}px;${o}">${t}</text>`;
// 1 : la boutique va ouvrir (copiée à la fin pour fermer la boucle)
const s1=u=>title("On ouvre","dans ","un instant.")+
 `<path fill="url(#sh)" d="M504 780 H974 V1100 H504z"/><rect class="k" x="490" y="766" width="460" height="334" fill="#fff"/>`+
 `<rect class="k" x="524" y="862" width="230" height="160" fill="#7CC8F2"/>`+use("p-lampe",534,884,1.1)+use("p-tasse",640,902,.95)+
 `<rect class="k" x="792" y="862" width="124" height="238" fill="#24407A"/><circle cx="812" cy="990" r="7" fill="#F6C21C"/>`+
 Array.from({length:6},(_,i)=>`<path class="k" d="M${470+i*83.4} 766 h83.4 v44 a41.7 34 0 0 1 -83.4 0z" fill="${i%2?"#fff":"#2FA36B"}"/>`).join("")+
 `<rect class="k" x="556" y="684" width="328" height="82" rx="14" fill="#F6C21C"/><text class="mid" x="720" y="740" style="font-size:46px;letter-spacing:-1.4px">Ta boutique</text>`+
 `<g class="pancarte"><path class="k n" d="M806 916 L854 884 L902 916"/><rect class="k" x="780" y="914" width="148" height="66" rx="10" fill="#E0402A"/><text class="mid" x="854" y="959" style="font-size:34px;letter-spacing:-.8px;fill:#fff">J’arrive</text></g>`;
const NO=["Mon idée de produit","Mon prix de vente","Mes questions"];
const s2=title("Installe-toi,","","prends des notes.")+card(330,690,590,390)+
 Array.from({length:7},(_,i)=>`<path class="k n" d="M${384+i*80} 712 V672"/>`).join("")+
 NO.map((n,i)=>`<path d="M372 ${824+i*98} H878" stroke="#7CC8F2" stroke-width="5"/><clipPath id="nc${i}"><rect id="nr${i}" x="366" y="${750+i*98}" width="520" height="72"/></clipPath><g clip-path="url(#nc${i})">${tx(374,808+i*98,47,n)}</g>`).join("")+
 `<g id="stylo"><path class="k" fill="#E0402A" d="M14 -34 L88 -132 L122 -106 L48 -8z"/><path class="k" fill="#F1EEE8" d="M14 -34 L0 0 L48 -8z"/></g>`;
const PG=[["Vendre sans stock","#F6C21C"],["Trouver un fournisseur","#7CC8F2"],["Fixer ton prix","#2FA36B"]];
const s3=title("Au programme :","le ","dropshipping.")+PG.map((p,i)=>`<g id="pg${i}">${card(300,672+i*138,690,106)}<circle class="k" cx="366" cy="${725+i*138}" r="33" fill="${p[1]}"/><text class="mid" x="366" y="${742+i*138}" style="font-size:44px">${i+1}</text>${tx(424,742+i*138,48,p[0])}</g>`).join("");
const bub=(id,x,y,w,t,f)=>`<g id="${id}"><rect class="k" x="${x}" y="${y}" width="${w}" height="104" rx="34" fill="${f}"/>${tx(x+38,y+68,46,t)}</g>`;
const s4=title("Prépare","","tes questions.")+bub("m0",300,680,625,"Je commence par quoi ?","#fff")+bub("m1",420,812,575,"Quel produit choisir ?","#F6C21C")+bub("m2",300,944,540,"Il faut quel budget ?","#7CC8F2");
const act=(id,x,t,ic)=>`<g id="${id}">${card(x,690,310,330)}<g id="${id}i">${ic}</g><text class="mid" x="${x+155}" y="978" style="font-size:52px;letter-spacing:-1.6px">${t}</text></g>`;
const s5=title("En attendant,","","tapote et partage.")+
 act("a0",300,"Tapote",`<path class="k" fill="#E0402A" d="M455 896 C340 820 372 726 420 728 C444 730 455 752 455 760 C455 752 466 730 490 728 C538 726 570 820 455 896z"/>`)+
 act("a1",660,"Partage",`<path class="k" fill="#F6C21C" d="M824 724 L918 806 L824 888 V842 C770 838 740 856 716 892 C716 816 756 772 824 768z"/>`);
if(A){put("world",[s1(""),s2,s3,s4,s5,s1("_")].map((s,i)=>`<g transform="translate(${i*1080} 0)">${s}</g>`).join(""))}
else put("world",use("p-lampe",742,1052,1.2)+use("p-tasse",890,1060,1.15));
put("belt",Array.from({length:24},(_,i)=>`<path d="M${i*60-60} ${SOL+37} l18 -30" stroke="#141414" stroke-width="6"/>`).join(""));
put("store",Array.from({length:9},(_,i)=>`<path d="M${i*120} 325 h120 v52 a60 46 0 0 1 -120 0z" fill="${i%2?"#F1EEE8":"#E0402A"}" stroke="#141414" stroke-width="7"/>`).join(""));
let f="";for(let r=0;r<4;r++)for(let c=-1;c<7;c++)f+=`<g transform="translate(${c*216+(r%2)*108} ${(A?1400:1490)+r*140})"><path d="M0 0h84v80h-84z M30 0v24h24v-24" fill="none" stroke="#F1EEE8" stroke-width="6" stroke-linejoin="round"/></g>`;put("fond",`<g id="fondIn">${f}</g>`);

const tl=gsap.timeline({paused:true}),C="50% 50%",N={immediateRender:false},HIDE=s=>gsap.set(s,{opacity:0});
const IN=(s,t,o={})=>{HIDE(s);tl.fromTo(s,{opacity:0,y:o.y??36,x:o.x??0,scale:.86,transformOrigin:C},{opacity:1,y:0,x:0,scale:1,duration:.55,ease:"back.out(1.7)",...N},t)};
gsap.set("#colis",{x:A?70:60,y:SOL});
const HOP=(t,h=70,d=.6)=>{tl.to("#colis",{y:SOL-h,duration:d/2,ease:"power2.out"},t);tl.to("#colis",{y:SOL,duration:d/2,ease:"power2.in"},t+d/2);
 tl.to("#colisIn",{scaleY:.86,scaleX:1.08,svgOrigin:"75 0",duration:.09},t+d);tl.to("#colisIn",{scaleY:1,scaleX:1,svgOrigin:"75 0",duration:.3,ease:"back.out(3)"},t+d+.09)};
if(A){
 for(let i=0;i<5;i++){const t=i*ST+HOLD,e={duration:1,ease:"power3.inOut"};
  tl.to("#world",{x:-(i+1)*1080,...e},t);tl.to("#grid",{x:-(i+1)*900,...e},t);tl.to("#belt",{x:-(i+1)*1080,...e,modifiers:{x:v=>(parseFloat(v)%60)+"px"}},t);HOP(t+(i<4?.12:0),60)}
 HOP(2.6,50);
 // notes : le stylo suit l'écriture
 const W=[470,410,320];gsap.set("#stylo",{x:374,y:812});
 W.forEach((w,i)=>{const t=8.3+i*1.75;gsap.set("#nr"+i,{attr:{width:0}});tl.to("#nr"+i,{attr:{width:w+8},duration:1.2,ease:"none"},t);
  tl.to("#stylo",{x:374+w,duration:1.2,ease:"none"},t);if(i<2)tl.to("#stylo",{x:374,y:812+(i+1)*98,duration:.45,ease:"power2.inOut"},t+1.25)});HOP(13.4,60);
 [0,1,2].forEach(i=>IN("#pg"+i,16.3+i*1.1,{x:80,y:0}));HOP(20,60);
 [0,1,2].forEach(i=>IN("#m"+i,24.3+i*1.2));HOP(28.2,60);
 IN("#a0",32.2);IN("#a1",32.8);
}else for(const t of [4,12,21,30,36])HOP(t,24);
tl.set({}, {}, D);
// présentateur : [seconde, expression, pose] puis [seconde, regard x, y]
window.ACTS=A?[[2.6,"content","repos"],[7.6,"parle","pointe"],[11.5,"malin","repos"],[15.6,"determine","pointe"],[20.6,"malin","croise"],[23.6,"question","pointe"],[28,"content","repos"],[31.6,"wow","salue"],[34.5,"content","salue"]]
 :[[3,"parle","pointe"],[8,"malin","croise"],[16,"content","repos"],[21,"question","pointe"],[26,"parle","repos"],[31,"determine","croise"],[36,"content","repos"]];
window.LOOKS=A?[[0,0,-3],[2.6,0,-8],[4.6,0,-3],[8,-2,-9],[12,0,-3],[15.8,-3,-9],[19,0,-3],[24,-4,-8],[27,0,-3],[32,-3,-9],[34.5,0,-3],[39.4,0,-3]]
 :[[0,0,-3],[3,-2,-9],[7,0,-3],[9,-2,-9],[14,0,-9],[16,0,-3],[21,-3,-9],[25,0,-3],[31,-2,-9],[35,0,-3],[39.4,0,-3]];
