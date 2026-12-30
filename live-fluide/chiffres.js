// node chiffres.js [secondes] : pose les chiffres sur sortie/fond-decompte.mp4 (rendu de 2-decompte.html)
const {chromium}=require("playwright"),{spawnSync}=require("child_process"),fs=require("fs");process.chdir(__dirname);
const T=+(process.argv[2]||300),d="sortie/chiffres";fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});
(async()=>{const b=await chromium.launch();await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto("file://"+__dirname+"/chiffres.html");
await p.evaluate(()=>Promise.all(['800 50px Inter','italic 50px "Instrument Serif"'].map(f=>document.fonts.load(f))));
for(let i=w;i<=T;i+=4){await p.evaluate(([s,T])=>set(s,T),[T-i,T]);await p.screenshot({path:`${d}/${String(i).padStart(4,"0")}.png`,omitBackground:true,clip:{x:0,y:540,width:1080,height:600}})}}));await b.close();
if(process.argv[3]=="images")return;
const r=spawnSync("ffmpeg",["-v","error","-y","-stream_loop","-1","-i","sortie/fond-decompte.mp4","-framerate","1","-i",d+"/%04d.png","-filter_complex","[1]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,fps=30[c];[0][c]overlay=0:540:eof_action=repeat[v]","-map","[v]","-an","-t",T+5,"-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",`2-decompte-${Math.round(T/60)}min.mp4`],{stdio:"inherit"});console.log(r.status?"ÉCHEC":"OK")})();
