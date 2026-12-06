// Capture des calques de la vidéo (personnage seul, décor seul, objet seul) en PNG transparents.
// Usage (depuis video-XXX/) : node scripts/capture-calque.js <temps> <sélecteur à garder> <sortie.png> [polo]
const puppeteer = require(require("path").join(__dirname, "../node_modules/puppeteer-core"));
const [t, keep, out, tenue] = process.argv.slice(2);
(async () => {
  const b = await puppeteer.launch({ executablePath: "/opt/pw-browsers/chromium", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
  await p.goto("file://" + require("path").join(__dirname, "../index.html"), { waitUntil: "load" });
  await p.evaluate(() => window.__ready);
  await p.evaluate((tt) => window.__seek(tt), +t);
  await p.evaluate(({ keep, tenue }) => {
    const s = document.createElement("style");
    s.textContent = `html,body,#stage{background:transparent!important}
      #stage *{visibility:hidden!important} ${keep}, ${keep} *{visibility:visible!important}
      #pw, #bgs{transform:none!important; filter:none!important}`;
    document.head.appendChild(s);
    if (tenue === "polo") { const P = document.getElementById("perso"); P.setAttribute("data-tenue", "polo"); P.setAttribute("data-pin", "oui"); P.style.setProperty("--sweat", "#22305A"); }
  }, { keep, tenue });
  await new Promise((r) => setTimeout(r, 150));
  await p.screenshot({ path: out, omitBackground: true });
  await b.close();
  console.log("ok", out);
})();
