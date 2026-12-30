// node render.js : PAGE=1-accueil.html [SON=sortie/fond.wav] node render.js x.mp4 ; PAGE=... node render.js --stills 0,5
// node render.js --stills 0,2,5   |   node render.js sortie/x.mp4
const {chromium}=require("playwright"),{spawn,spawnSync}=require("child_process"),fs=require("fs"),path=require("path");
const FPS=30,W=4,url="file://"+path.join(__dirname,process.env.PAGE||"index.html"),out=path.join(__dirname,"sortie",(process.env.PAGE||"").replace(".html",""));
(async()=>{fs.mkdirSync(out,{recursive:true});const nav=[];
const open=async()=>{const b=await chromium.launch({args:["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]});nav.push(b);const p=await b.newPage({viewport:{width:1080,height:1920}});p.on("pageerror",e=>{console.error("ÉCHEC",e.message);process.exit(1)});await p.goto(url);await p.evaluate(async()=>{await Promise.all(['800 50px Inter','italic 50px "Instrument Serif"'].map(f=>document.fonts.load(f)))});await p.waitForFunction("window.READY");return p};
if(process.argv[2]=="--stills"){const p=await open();for(const t of process.argv[3].split(",")){await p.evaluate(t=>__seek(t),+t);await p.screenshot({path:`${out}/s-${(+t).toFixed(2).padStart(5,"0")}.png`})}await Promise.all(nav.map(b=>b.close()));return}
const p0=await open(),N=Math.round(await p0.evaluate("D")*FPS);await p0.close();const parts=[];
await Promise.all([...Array(W)].map(async(_,w)=>{const p=await open(),a=Math.floor(N*w/W),z=Math.floor(N*(w+1)/W),f=`${out}/part${w}.mp4`;parts[w]=f;
const ff=spawn("ffmpeg",["-v","error","-y","-f","image2pipe","-framerate",FPS,"-c:v","mjpeg","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","medium","-crf","17","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f],{stdio:["pipe","inherit","inherit"]});
for(let i=a;i<z;i++){await p.evaluate(t=>__seek(t),i/FPS);const s=await p.screenshot({type:"jpeg",quality:96});if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once("drain",r))}
ff.stdin.end();await new Promise((r,j)=>ff.on("close",c=>c?j(Error("ffmpeg "+c)):r()))}));
await Promise.all(nav.map(b=>b.close()));fs.writeFileSync(out+"/l.txt",parts.map(f=>`file '${f}'`).join("\n"));
const r=spawnSync("ffmpeg",["-v","error","-y","-f","concat","-safe","0","-i",out+"/l.txt",...(process.env.SON?["-i",process.env.SON,"-af","volume="+(process.env.GAIN||"-3")+"dB,alimiter=limit=0.82:level=false:latency=1","-c:v","copy","-c:a","aac","-b:a","192k"]:["-c","copy"]),"-movflags","+faststart",process.argv[2]],{stdio:"inherit"});console.log(r.status?"ÉCHEC":"OK",N,"images")})();
