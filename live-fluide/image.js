// 3-cadre-pc.png : image fixe avec un trou transparent à la place de l'écran (992 x 558 en 44, 462)
const {chromium}=require("playwright"),fs=require("fs");process.chdir(__dirname);
(async()=>{const b=await chromium.launch({args:["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]}),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto("file://"+__dirname+"/3-cadre-pc.html?trou");await p.waitForFunction("window.READY");await p.evaluate(()=>__seek(1));const s=(await p.screenshot()).toString("base64");
const d=await p.evaluate(async s=>{const i=new Image();i.src="data:image/png;base64,"+s;await i.decode();const c=document.createElement("canvas");c.width=1080;c.height=1920;const g=c.getContext("2d");g.drawImage(i,0,0);g.globalCompositeOperation="destination-out";g.beginPath();g.roundRect(44,462,992,558,28);g.fill();return c.toDataURL("image/png")},s);
fs.writeFileSync("3-cadre-pc.png",Buffer.from(d.split(",")[1],"base64"));await b.close();console.log("OK image")})();
