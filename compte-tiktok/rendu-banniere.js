// Rendu des bannières de profil : banniere.html → renders/banniere-profil[-claire]-1920x1080[-suffixe].png (+ simulations du profil)
// Usage (depuis la racine du dépôt) : node compte-tiktok/rendu-banniere.js [suffixe]
const path = require("path");
const puppeteer = require(path.join(__dirname, "../video-002-niche/node_modules/puppeteer-core"));
const suf = process.argv[2] ? "-" + process.argv[2] : "";
(async () => {
  const b = await puppeteer.launch({ executablePath: "/opt/pw-browsers/chromium", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: 2000, height: 4800, deviceScaleFactor: 1 });
  await p.goto("file://" + path.join(__dirname, "banniere.html"), { waitUntil: "load" });
  await p.evaluate(() => document.fonts.ready);
  const ban = path.join(__dirname, `renders/banniere-profil-1920x1080${suf}.png`);
  await (await p.$("#ban")).screenshot({ path: ban });
  console.log("ok", ban);
  await p.evaluate((src) => new Promise((r) => { const i = document.getElementById("imgban"); i.onload = r; i.src = src; }), "renders/banniere-profil-1920x1080" + suf + ".png");
  const ap = path.join(__dirname, `renders/banniere-apercu-profil${suf}.png`);
  await (await p.$("#apercu")).screenshot({ path: ap });
  console.log("ok", ap);
  // version claire
  const ban2 = path.join(__dirname, `renders/banniere-profil-claire-1920x1080${suf}.png`);
  await (await p.$("#ban2")).screenshot({ path: ban2 });
  console.log("ok", ban2);
  await p.evaluate((src) => new Promise((r) => { const i = document.getElementById("imgban2"); i.onload = r; i.src = src; }), "renders/banniere-profil-claire-1920x1080" + suf + ".png");
  const ap2 = path.join(__dirname, `renders/banniere-apercu-profil-claire${suf}.png`);
  await (await p.$("#apercu2")).screenshot({ path: ap2 });
  console.log("ok", ap2);
  await b.close();
})();
