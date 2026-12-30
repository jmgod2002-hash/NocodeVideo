// Fond fluide (courbes et dégradés) + verre liquide (WebGL). Tout est périodique sur D secondes.
const D=window.DUREE||20,TAU=Math.PI*2,W=1080,H=1920;
const c2=new OffscreenCanvas(W,H),g=c2.getContext("2d");
// courbes dans un repère 736 x 981 ; les points proches bougent ensemble, donc les bords restent collés
const dep=(x,y,t)=>{const a=TAU*t/D;return[x+24*Math.sin(a+y*.0085)+13*Math.sin(2*a+x*.011+y*.004),y+26*Math.sin(a+1.3+x*.0088)+12*Math.cos(2*a+y*.012)]};
const F=[ // [chemin, dégradés [x0,y0,x1,y1,[pos,couleur]...]]
 ["M-90 -90 H830 V1080 H-90 Z",[[0,0,30,430,[0,"#CDF27E"],[.45,"#A9D257"],[1,"#7FB043"]]]],
 ["M88 430 C70 520 60 640 60 740 L650 740 L830 560 L830 130 L560 200 L315 380 L200 420 Z",[[215,640,690,270,[0,"#F6FCEB"],[.42,"#E6F9DF"],[1,"#B4F5CB"]],[92,520,250,600,[0,"rgba(139,186,66,1)"],[1,"rgba(230,249,223,0)"]]]],
 ["M322 -90 C324 0 325 90 215 160 C120 215 92 270 92 335 C92 430 170 558 250 558 C300 558 332 510 332 465 C332 400 273 360 273 270 C273 150 360 110 430 85 C500 60 526 20 530 -90 Z",[[190,470,470,-10,[0,"#4F8236"],[.45,"#649A3E"],[.72,"#95BF47"],[1,"#1E5A3E"]]]],
 ["M530 -90 C526 20 500 60 430 85 C360 110 273 150 273 270 C273 330 300 365 315 398 C400 300 470 290 560 275 C650 265 700 255 740 215 L840 130 L840 -90 Z",[[310,390,640,40,[0,"#01241D"],[.4,"#013F33"],[1,"#0B7560"]],[560,190,740,250,[0,"rgba(120,220,170,0)"],[1,"rgba(150,236,186,.8)"]]]],
 ["M-90 440 C-30 420 0 416 30 416 C80 420 92 460 94 520 C97 610 118 665 160 705 L160 800 L-90 800 Z",[[0,420,40,760,[0,"#B9DD63"],[1,"#95BF47"]]]],
 ["M150 697 C350 690 380 560 430 470 C460 405 500 405 520 408 C580 415 592 480 592 540 C592 575 588 595 584 625 L480 760 C380 790 220 790 150 697 Z",[[520,410,300,720,[0,"#8FE3AE"],[.45,"#4DB583"],[1,"#1F8A5F"]],[500,560,600,600,[0,"rgba(200,250,215,0)"],[1,"rgba(205,250,220,.9)"]]]],
 ["M-90 760 C-30 735 0 730 20 722 C70 700 110 706 160 697 C230 750 300 755 370 690 C440 620 500 590 648 615 L720 640 L700 760 L500 900 L330 1000 L300 1080 L-90 1080 Z",[[0,760,540,700,[0,"#95BF47"],[.32,"#3E8A4B"],[.62,"#024A3D"],[1,"#01241D"]],[120,1000,210,770,[0,"rgba(12,122,98,1)"],[1,"rgba(4,80,66,0)"]]]],
 ["M840 440 L738 540 C650 620 590 650 555 710 C530 758 530 790 480 825 C430 860 300 850 245 985 L225 1080 L840 1080 Z",[[290,960,680,800,[0,"#CDF27E"],[.38,"#8CC152"],[.66,"#1F7F55"],[1,"#005446"]],[700,560,650,790,[0,"rgba(193,251,212,1)"],[.4,"rgba(63,174,122,.85)"],[1,"rgba(0,84,70,0)"]]]],
].map(([p,gr])=>[p.match(/[MLHVCZ]|-?[\d.]+/g),gr]);
const KX=W/736,KY=H/981,P=(x,y,t)=>{const q=dep(x,y,t);return[q[0]*KX,q[1]*KY]};
function fond(t){for(const[k,gr]of F){const p=new Path2D();let i=0,c="",x=0,y=0;const n=()=>+k[i++],L=(a,b)=>{ // segments droits découpés pour suivre la déformation
   const x0=x,y0=y;for(let s=1;s<=12;s++)p.lineTo(...P(x0+(a-x0)*s/12,y0+(b-y0)*s/12,t));x=a;y=b};
  while(i<k.length){if(/[A-Z]/.test(k[i]))c=k[i++];if(c=="Z"){p.closePath();continue}
   if(c=="M"){x=n();y=n();p.moveTo(...P(x,y,t))}else if(c=="L")L(n(),n());else if(c=="H")L(n(),y);else if(c=="V")L(x,n());
   else{const a=[n(),n()],b=[n(),n()];x=n();y=n();p.bezierCurveTo(...P(...a,t),...P(...b,t),...P(x,y,t))}}
  for(const[x0,y0,x1,y1,...st]of gr){const G=g.createLinearGradient(...P(x0,y0,t),...P(x1,y1,t));st.forEach(s=>G.addColorStop(...s));g.fillStyle=G;g.fill(p);}
 }}
const cv=document.getElementById("gl");cv.width=W;cv.height=H;const gl=cv.getContext("webgl2",{preserveDrawingBuffer:true,antialias:false});
const NB=8,fs=`#version 300 es
precision highp float;uniform sampler2D T;uniform vec4 B[${NB}];uniform float R[${NB}];uniform int N;uniform float flou,frost,teinte,colle,seuil,teinte2,mor;uniform vec3 sac;uniform vec4 cache;out vec4 o;
const vec2 S=vec2(1080.,1920.);
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
const vec2 K[14]=vec2[](vec2(0.0685,0.1761),vec2(-0.2935,-0.1448),vec2(0.4057,-0.1181),vec2(-0.2596,0.4273),vec2(-0.1103,-0.5561),vec2(0.5052,0.3710),vec2(-0.6774,0.0736),vec2(0.4831,-0.5498),vec2(0.0161,0.7790),vec2(-0.5689,-0.5958),vec2(0.8641,0.0578),vec2(-0.7077,0.5662),vec2(0.1453,-0.9337),vec2(0.5441,0.8175));
vec3 lire(vec2 p,float r){vec2 u=p/S;if(r<1.)return textureLod(T,u,0.).rgb;vec3 s=vec3(0);float l=max(0.,log2(r/2.2));
 for(int i=0;i<14;i++)s+=textureLod(T,(p+r*K[i])/S,l).rgb;return s/14.;}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float bo(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float sacd(vec2 p){p=(p-sac.xy)/sac.z;float b=bo(p,vec2(120.+.1*p.y,118.),30.);vec2 a=p+vec2(0.,126.);
 float k=a.y<0.?abs(length(a)-68.)-16.:max(abs(abs(a.x)-68.)-16.,a.y-50.);return sm(b,k,16.)*sac.z;}
float sdf(vec2 p){float d=1e4;int z=0;if(mor>=0.){z=2;d=mix(sm(bo(p-B[0].xy,B[0].zw,R[0]),bo(p-B[1].xy,B[1].zw,R[1]),colle),sacd(p),mor);}
 for(int i=z;i<N;i++){vec2 q=abs(p-B[i].xy)-B[i].zw+R[i];float e=length(max(q,0.))+min(max(q.x,q.y),0.)-R[i];d=sm(d,e,colle);}return d;}
void main(){vec2 p=vec2(gl_FragCoord.x,S.y-gl_FragCoord.y);float d=sdf(p);if(cache.z>0.&&all(lessThan(abs(p-cache.xy),cache.zw))){o=vec4(0,0,0,1);return;}vec3 c=d<-1.?vec3(0):lire(p,flou);
 if(d>-1.&&d<230.){float om=sdf(p-vec2(0.,22.));c*=1.-.30*exp(-max(om,0.)/34.)*step(0.,d+1.);}
 if(d<1.){vec2 n=vec2(0.,1.);if(d>-56.)n=normalize(vec2(sdf(p+vec2(1.5,0))-sdf(p-vec2(1.5,0)),sdf(p+vec2(0,1.5))-sdf(p-vec2(0,1.5)))+1e-5);
  float E=54.,h=clamp(1.+d/E,0.,1.),b=1.-sqrt(max(0.,1.-h*h));vec2 v=-n*b*150.;float r=max(frost*(1.-.75*h),flou*.55);
  vec3 q;if(h>.12){q.r=lire(p+v*.9,r).r;q.g=lire(p+v,r).g;q.b=lire(p+v*1.12,r).b;}else q=lire(p+v,r);
  q=mix(q,vec3(1.),mix(teinte,teinte2,smoothstep(seuil-20.,seuil+20.,p.y))*(1.-.7*h*h));
  float lum=dot(n,normalize(vec2(-.55,-.83)));float bord=smoothstep(-7.,-1.5,d);
  q+=bord*(.12+.75*pow(max(lum,0.),2.)+.5*pow(max(-lum,0.),3.));q+=.13*h*h*max(lum,0.);q-=.10*h*h*h*max(-lum,0.);
  c=mix(c,q,smoothstep(1.,-1.,d));}
 c+=(h1(floor(p/1.5))-.5)*.038;o=vec4(c,1);}`;
const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,`#version 300 es
void main(){gl_Position=vec4(vec2(gl_VertexID%2,gl_VertexID/2)*4.-1.,0,1);}`));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
const U=n=>gl.getUniformLocation(pr,n),tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);
for(const[a,b]of[[gl.TEXTURE_WRAP_S,gl.MIRRORED_REPEAT],[gl.TEXTURE_WRAP_T,gl.MIRRORED_REPEAT],[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,a,b);
// verres : [centre x, centre y, demi-largeur, demi-hauteur, rayon]
function dessine(t,verres,o={}){fond(t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c2);gl.generateMipmap(gl.TEXTURE_2D);
 const b=new Float32Array(NB*4),r=new Float32Array(NB);verres.forEach((v,i)=>{b.set(v.slice(0,4),i*4);r[i]=v[4]});
 gl.uniform4fv(U("B"),b);gl.uniform1fv(U("R"),r);gl.uniform1i(U("N"),verres.length);
 gl.uniform3fv(U("sac"),o.sac||[0,0,1]);gl.uniform4fv(U("cache"),o.cache||[0,0,0,0]);delete o.sac;delete o.cache;for(const[k,v]of Object.entries({flou:0,frost:26,teinte:.5,colle:50,seuil:9e3,teinte2:.5,mor:-1,...o}))gl.uniform1f(U(k),v);gl.drawArrays(gl.TRIANGLES,0,3)}
const ACC=[...document.querySelectorAll(".acc")],dou=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
function accroches(t){const n=ACC.length,p=D/n,k=((t+p/2)%D+D)%D;ACC.forEach((e,i)=>{const u=k-i*p,i1=dou(u/.4),o1=dou((p-u)/.3),on=u>=0&&u<p;e.style.opacity=on?i1*o1:0;e.style.transform=`translateY(${on?(1-i1)*26-(1-o1)*22:0}px)`})}
window.D=D;
const pret=()=>document.fonts.ready.then(async()=>{await Promise.all(['800 50px Inter','italic 50px "Instrument Serif"'].map(f=>document.fonts.load(f)));__seek(0);window.READY=1;
 if(location.hash=="#play"){const a=performance.now();(function l(){__seek((performance.now()-a)/1000%D);requestAnimationFrame(l)})()}});
