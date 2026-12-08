// Rendu du support de la session privée : slides.html → renders/slide-01.png … + renders/session-privee-2027.pdf
// Usage (depuis la racine du dépôt) : node session-privee/rendu.js [suffixe]
const path = require("path");
const fs = require("fs");
const puppeteer = require(path.join(__dirname, "../video-002-niche/node_modules/puppeteer-core"));
const suf = process.argv[2] ? "-" + process.argv[2] : "";
(async () => {
  const out = path.join(__dirname, "renders");
  fs.mkdirSync(out, { recursive: true });
  const b = await puppeteer.launch({ executablePath: "/opt/pw-browsers/chromium", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: 1200, height: 1400, deviceScaleFactor: 1 });
  await p.goto("file://" + path.join(__dirname, "slides.html"), { waitUntil: "load" });
  await p.evaluate(() => document.fonts.ready);
  const slides = await p.$$(".slide");
  for (let i = 0; i < slides.length; i++) {
    const f = path.join(out, `slide-${String(i + 1).padStart(2, "0")}${suf}.png`);
    await slides[i].screenshot({ path: f });
    console.log("ok", f);
  }
  const pdf = path.join(out, `session-privee-2027${suf}.pdf`);
  await p.pdf({ path: pdf, printBackground: true, preferCSSPageSize: true });
  console.log("ok", pdf);
  await b.close();
})();
