// Rendu de la photo de profil : photo-profil.html + personnage de la vidéo 003 → renders/photo-profil-1080[-suffixe].png
// Usage (depuis la racine du dépôt) : node compte-tiktok/rendu-photo.js [suffixe] [expression] [pose]
const fs = require("fs"), path = require("path");
const puppeteer = require(path.join(__dirname, "../video-002-niche/node_modules/puppeteer-core"));
const [suf0, expr = "content", pose = "croise"] = process.argv.slice(2);
const suf = suf0 && suf0 !== "-" ? "-" + suf0 : "";
const svg = fs.readFileSync(path.join(__dirname, "../video-003-idees-business/assets/perso/personnage-v2.svg.html"), "utf8");
(async () => {
  const b = await puppeteer.launch({ executablePath: "/opt/pw-browsers/chromium", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: 1200, height: 1200, deviceScaleFactor: 1 });
  await p.goto("file://" + path.join(__dirname, "photo-profil.html"), { waitUntil: "load" });
  await p.evaluate((svg, expr, pose) => {
    document.getElementById("slot").innerHTML = svg;
    const s = document.getElementById("perso");
    Object.entries({ "data-expr": expr, "data-pose": pose, "data-parle": "non", "data-lunettes": "oui", "data-tenue": "polo", "data-pin": "oui", "data-casque": "non" })
      .forEach(([k, v]) => s.setAttribute(k, v));
    s.style.setProperty("--sweat", "#22305A");
  }, svg, expr, pose);
  await new Promise((r) => setTimeout(r, 300));
  const out = path.join(__dirname, `renders/photo-profil-1080${suf}.png`);
  await (await p.$("#photo")).screenshot({ path: out });
  console.log("ok", out);
  await b.close();
})();
