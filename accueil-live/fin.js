// mouvements continus, tous périodiques sur D : la dernière image rejoint la première
const TAU=Math.PI*2;
window.D=D;window.__seek=t=>{tl.time(Math.min(Math.max(t,.001),D-.0001));
 gsap.set("#fondIn",{x:216*t/D});
 gsap.set("#yeux",{scaleY:[2.2,6.1,9.4,13.3,17.6,21.9,24.4,30.2,34.7,38.6].some(x=>t>x&&t<x+.13)?.12:1,transformOrigin:C});
 gsap.set("#souffle",{scaleY:1+.012*Math.sin(TAU*t/2),svgOrigin:"75 0"});
 gsap.set("#store path",{y:i=>5*Math.sin(TAU*(t/4+i/9))-4});
 gsap.set("#cta",{scale:1+.022*Math.max(0,Math.sin(TAU*t/2)),transformOrigin:C});
 const o=(t/2)%1;gsap.set("#onde",{scale:1+1.1*o,opacity:.55*(1-o),transformOrigin:C});
 if(A){gsap.set(".pancarte",{rotation:5*Math.sin(TAU*t/2.5),svgOrigin:"854 884"});
  const p=Math.max(0,Math.sin(TAU*t*1));gsap.set("#a0i",{scale:1+.09*p,transformOrigin:C});gsap.set("#a1i",{x:7*p})}
 else gsap.set("#attente",{y:8*Math.sin(TAU*t/4)});
 window.__perso(t)};
document.fonts.ready.then(()=>{__seek(0);window.READY=1;if(location.hash=="#play"){const a=performance.now();(function l(){__seek((performance.now()-a)/1000%D);requestAnimationFrame(l)})()}});
