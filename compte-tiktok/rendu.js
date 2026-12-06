// Rendu de la photo de couverture du compte : couverture.html → renders/couverture-niche-1080x1920[-suffixe].png
// Usage (depuis la racine du dépôt) : node compte-tiktok/rendu.js [suffixe]
const path = require("path");
const puppeteer = require(path.join(__dirname, "../video-002-niche/node_modules/puppeteer-core"));
const suf = process.argv[2] ? "-" + process.argv[2] : "";
(async () => {
  const b = await puppeteer.launch({ executablePath: "/opt/pw-browsers/chromium", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: 1200, height: 2000, deviceScaleFactor: 1 });
  await p.goto("file://" + path.join(__dirname, "couverture.html"), { waitUntil: "load" });
  await p.evaluate(() => document.fonts.ready);
  const out = path.join(__dirname, `renders/couverture-niche-1080x1920${suf}.png`);
  await (await p.$("#niche")).screenshot({ path: out });
  console.log("ok", out);
  await b.close();
})();
